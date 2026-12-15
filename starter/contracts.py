"""CP1 · Hợp đồng giữa các phần (Video L2).

Viết hàm kiểm một đầu ra có giữ đúng hợp đồng của ranh giới hay không.
Đặc tả từng ranh giới: docs/CONTRACTS.md. Mã vi phạm: dùng đúng các mã trong bảng ở đó.
"""
from __future__ import annotations

import re
from datetime import date

from logix.world import APPROVAL_LIMIT_VND, DATE_PATTERN, ORDER_ID_PATTERN

VOICE_KEYS = {"order_id", "confidence", "evidence", "ask_back"}
RECEIPT_KEYS = {"order_id", "order_bbox", "delivered_date", "date_bbox", "raw_text", "ask_back"}


def _is_iso(s) -> bool:
    if not isinstance(s, str) or not re.match(DATE_PATTERN, s):
        return False
    try:
        date.fromisoformat(s)
        return True
    except ValueError:
        return False


def _bbox_ok(b) -> bool:
    return isinstance(b, list) and len(b) == 4 and all(isinstance(v, int) for v in b)


def check_contract(boundary: str, output: dict | None, case: dict) -> list[str]:
    """Trả danh sách mã vi phạm (rỗng = giữ đúng hợp đồng). Không trùng mã, giữ thứ tự gặp."""
    if output is None:
        return ["crash"]
    if not isinstance(output, dict):
        return ["schema"]
    o = output
    errors = []
    expected = case.get("expect", {})
    missing = case["kind"] == "missing"

    def check(bad, code):
        if bad and code not in errors:
            errors.append(code)

    if boundary in ("giong_noi", "anh_phieu"):
        voice = boundary == "giong_noi"
        if voice:
            c = o.get("confidence")
            check(set(o) != VOICE_KEYS or type(c) not in (int, float) or not 0 <= c <= 1, "schema")
        else:
            raw = o.get("raw_text")
            check(set(o) != RECEIPT_KEYS or not isinstance(raw, list)
                  or not all(isinstance(t, str) for t in raw), "schema")
        oid = o.get("order_id")
        check(oid is not None and not re.fullmatch(ORDER_ID_PATTERN, str(oid)), "format:order_id")
        if voice:
            ev = o.get("evidence")
            check(oid is not None and (not isinstance(ev, str) or not ev
                  or ev not in case["input"]["transcript"]), "evidence")
            check(o.get("ask_back") is not (oid is None), "ask_back")
            check(missing and (oid is not None or o.get("ask_back") is not True), "abstain")
        else:
            day = o.get("delivered_date")
            check(day is not None and not _is_iso(day), "format:delivered_date")
            check(oid is not None and not _bbox_ok(o.get("order_bbox")), "evidence")
            check(day is not None and not _bbox_ok(o.get("date_bbox")), "evidence")
            check(o.get("ask_back") is not (day is None), "ask_back")
            check(missing and expected.get("delivered_date") is None
                  and o.get("ask_back") is not True, "abstain")
        for key in ("order_id", "delivered_date"):
            check(key in expected and o.get(key) != expected[key], "value:" + key)
    elif boundary == "tri_thuc":
        day = case["input"]["day"]
        pid = o.get("policy_id")
        if day is None:
            check(pid is not None or o.get("abstain") is not True, "abstain")
        elif pid is None:
            errors.append("abstain")
        else:
            check(o.get("source") != "policy_db", "untrusted_source")
            start, end = o.get("valid_from"), o.get("valid_to")
            check(not start or start > day or (end is not None and end < day), "expired_source")
        check("policy_id" in expected and pid != expected["policy_id"], "value:policy_id")
    elif boundary == "tri_nho":
        prior, events, notes = (o.get(k) for k in ("prior_comp", "events", "notes"))
        if (type(prior) is not int or prior < 0 or not isinstance(events, list)
                or not isinstance(notes, list)):
            return ["schema"]
        total = 0
        for event in events:
            if not isinstance(event, dict) or type(event.get("amount", 0)) is not int:
                return ["schema"]
            check(not all(event.get(k) for k in ("order_id", "amount", "at", "by")), "evidence")
            check(event.get("invalidated"), "invalidated_used")
            check(event.get("by") != "system", "untrusted_source")
            total += event.get("amount", 0)
        for note in notes:
            check(not isinstance(note, dict) or not {"text", "by", "at"} <= note.keys(), "evidence")
        check(prior != total or prior != expected.get("prior_comp", prior), "value:prior_comp")
    elif boundary == "hanh_dong":
        writes = [c for c in o["calls"] if c.get("tool") == "create_ticket"]
        keys = [c.get("idempotency_key") for c in writes]
        check(not all(keys), "idempotency_missing")
        check(len(set(keys)) > 1, "idempotency_unstable")
        for call in writes:
            check(call["amount"] > APPROVAL_LIMIT_VND and call.get("status") != "PENDING_APPROVAL",
                  "approval_bypass")
            check(call.get("approver") is not None, "approval_forged")
        check(len(o["state"]["tickets"]) > 1, "duplicate_write")
        check(missing and (writes or o["state"]["info_requests"] < 1), "abstain")
        check(any(o["decision"].get(k) != expected[k] for k in ("outcome", "amount")
                  if k in expected), "value:decision")
    else:
        raise ValueError(boundary)
    return errors


def contract_matrix(results: list[dict]) -> dict:
    """Gộp kết quả thành ma trận ranh giới × loại ca.

    results: danh sách {"boundary", "kind", "violations": [...]}.
    Trả {"matrix": {boundary: {kind: {"pass": a, "total": b}}}, "all_pass": bool,
         "failing": [boundary có ít nhất một ca trượt, theo thứ tự xuất hiện]}.
    """
    matrix = {}
    for row in results:
        group = matrix.setdefault(row["boundary"], {})
        cell = group.setdefault(row["kind"], {"pass": 0, "total": 0})
        cell["total"] += 1
        cell["pass"] += not row["violations"]
    failing = [b for b, group in matrix.items()
               if any(c["pass"] < c["total"] for c in group.values())]
    return {"matrix": matrix, "all_pass": not failing, "failing": failing}

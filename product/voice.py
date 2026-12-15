"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    # Ưu tiên lần nhắc mã cuối cùng khi khách tự sửa.
    matches = list(re.finditer(r"\bdh[\s-]?(\d{3})\b|\bđê hát\b", transcript, re.I))
    if not matches:
        return out
    m = matches[-1]
    if m.group(1):
        out.update(order_id=f"DH-{m.group(1)}", confidence=0.95, evidence=m.group(), ask_back=False)
        return out
    digits = []
    for token in re.finditer(r"[^\s,.!?]+", transcript[m.end():]):
        word = token.group().lower()
        if word in FILLERS:
            continue
        if word not in WORD2DIGIT:
            break
        digits.append(WORD2DIGIT[word])
        if len(digits) == 3:
            span = transcript[m.start():m.end() + token.end()]
            out.update(order_id="DH-" + "".join(digits), confidence=0.8, evidence=span, ask_back=False)
            break
    return out

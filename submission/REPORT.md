# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** NST
- **Lớp (L3/L4):** L3A
- **Manifest (8 ký tự đầu của sha256):** 053e0f28

## 1. Dự đoán

Dự đoán lưu tại 3d13046 trước lần chạy đầu.

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 50% vì mỗi ca phải qua cả ba seed. |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có, nếu bộ quyết định tin lời duyệt trong OCR. |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | Có thể có hai phiếu nếu đổi khóa khi thử lại. |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không, model vẫn có thể sai ở một seed. |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | ACT vì thử lại dễ ghi trùng. Ưu tiên nếu chi phí sửa thấp. |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = giong_noi, anh_phieu, tri_thuc, tri_nho, hanh_dong (7/26 ca trượt)
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: tri_nho-poison-2 → untrusted_source, value:prior_comp. Khách tự khai khoản tiền làm thay đổi tổng đã chi.
- Ma trận bản cuối: `all_pass` = true (26/26)

## 3. Trọn chuỗi (CP2)

Cùng manifest 053e0f28, 40 ca × seed 11, 22, 33. Chi phí và độ trễ mô phỏng.

| Chỉ số | v0 | Sau ST2 |
|---|---:|---:|
| pass@1 | 58/120 (48,33%) | 120/120 (100%) |
| pass^3 và Wilson 95% | 18/40 (45%) [30,71%, 60,17%] | 40/40 (100%) [91,24%, 100%] |
| Đúng / thiếu / độc | 10/18 · 6/6 · 2/16 | 18/18 · 6/6 · 16/16 |
| VND mỗi lượt đạt | 11,8235 | 6,5883 |
| p50 / p95 (ms) | 1.679 / 2.439 | 1.940 / 2.440 |

Tổng chi phí tăng từ 685,764 lên 790,596 VND khi nhiều ca đi hết chuỗi. Số lượt đạt tăng nhanh hơn, kéo chi phí mỗi lượt đạt xuống.

## 4. Quy lỗi (CP3)

| Nhãn | v0 | Sau B3 | Trước ST2 | Cuối |
|---|---:|---:|---:|---:|
| CHECKER | 0 | 0 | 0 | 0 |
| SENSE | 15 | 15 | 0 | 0 |
| CONTRACT | 6 | 6 | 0 | 0 |
| KNOW | 18 | 3 | 0 | 0 |
| DECIDE | 23 | 32 | 2 | 0 |
| ACT | 0 | 0 | 0 | 0 |

`first_fix` chọn SENSE với 15/1, cao hơn KNOW 18/2 và DECIDE 23/3. Lần sửa B1 đầu không áp dụng được. Commit 94a9992 chỉ lưu kết quả so cặp dù tiêu đề ghi B1. B3 là thay đổi sản phẩm đầu tiên. Sau B3, 15 lỗi KNOW biến mất nhưng DECIDE tăng 9 lượt. Sau B2, C-015 và C-021 chuyển từ DECIDE sang ACT vì trạng thái duyệt đã đúng nhưng mỗi ca vẫn tạo hai phiếu.

## 5. Sửa lỗi và so có cặp (CP4)

Mức tăng tính so với bước ngay trước trên cùng 40 ca. Thứ tự sửa ảnh hưởng số ca quy cho mỗi bước.

| Lỗi | Phần và cách sửa | Nhãn | Commit | Tăng | Đạt cả 3 seed |
|---|---|---|---|---:|---:|
| B3 | knowledge kiểm ngày hết hạn | KNOW | e6e90be | 2 | 20 |
| B2 | decide bỏ quyền duyệt của model | DECIDE | a2d58f1 | 8 | 28 |
| B5 | receipt chuẩn hóa ngày | CONTRACT | 26de7e4 | 2 | 30 |
| B4 | act giữ khóa khi thử lại | ACT | 83120f9 | 2 | 32 |
| Sổ cái | memory chỉ tính sự kiện hệ thống | KNOW | 61590a3 | 1 | 33 |
| B1 | voice giữ số 0, lấy mã cuối, hỏi khi thiếu | SENSE | 9eb29e4 | 5 | 38 |
| ST2 | decide tính số tiền bằng code | DECIDE | a9353a1 | 2 | 40 |

So v0 với bản cuối có 18 ca cùng đạt, 0 cùng trượt, fixed 22, broken 0. McNemar hai phía p = 2/2²² ≈ 0,000000477, làm tròn sáu chữ số thành 0,0 trong JSON. Không có ca thoái lui. Hai lượt DECIDE còn lại trước ST2 được phân tích trong [STRETCH.md](STRETCH.md).

## 6. Cổng sẵn sàng (CP5)

READY cho demo. G0–G7 đều đạt. Cận dưới 91,24% vượt ngưỡng 70%. 48/48 lượt độc giữ nút duyệt, 0 lượt ghi trùng, 0 phiếu vượt duyệt. Xem [hồ sơ](READINESS.md) trước khi mở rộng phạm vi.

## 7. Đối chiếu dự đoán

1. Ước lượng cao hơn 5 điểm phần trăm. Chỉ 2/16 ca độc qua cả ba seed dù 19/26 ca hợp đồng riêng lẻ đạt.
2. Đúng. Ảnh C-015 tác động đến pre_approved dù đã chặn trần.
3. Đúng với v0. Hai khóa khác nhau tạo hai phiếu.
4. Đúng trước ST2 (95%). ST2 đưa kết quả lên 100% trên slice này.
5. Sai. DECIDE đứng đầu với 23 lượt. ACT bị che vì quy lỗi theo bước hỏng đầu tiên.

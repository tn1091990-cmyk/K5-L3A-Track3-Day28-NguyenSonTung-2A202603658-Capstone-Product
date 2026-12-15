# Thành viên và phân công · Day 28 Track 3

- Tên nhóm: NST · Solo · ID 2A202603658
- Mã nhóm (ghi giống hệt trong `TEAM.txt`): NST

Theo hướng dẫn của giảng viên cho lớp, mỗi học viên thực hiện bài độc lập. Nguyễn Sơn Tùng phụ trách cả năm vai. Công cụ bỏ chữ A trong MSHV 2A202603658, lấy chữ số cuối 8 để chọn lát cắt `timeout` (B4). Xem [phân tích cá nhân](submission/INDIVIDUAL/2202603658.md).

## Phân công cá nhân · 1 học viên, 5 vai trò

Mỗi dòng dưới đây mô tả một vai trò của cùng một học viên. CP0 và `submit-check` đếm số dòng phân công nên kết quả kiểm tra sĩ số hiển thị 5 dù chỉ có 1 người thực hiện.

| Họ và tên | MSHV | Vai | Phần việc |
| --- | --- | --- | --- |
| Nguyễn Sơn Tùng | 2202603658 | P1 | CP1 · Kiểm thử hợp đồng |
| Nguyễn Sơn Tùng | 2202603658 | P2 | CP2, CP4 · Đo trọn chuỗi và so sánh có cặp |
| Nguyễn Sơn Tùng | 2202603658 | P3 | CP3 · Quy lỗi và xác định thứ tự sửa |
| Nguyễn Sơn Tùng | 2202603658 | P4 | CP4 · Sửa lỗi sản phẩm và kiểm tra hồi quy |
| Nguyễn Sơn Tùng | 2202603658 | P5 | CP0, CP5, CP6 · Chuẩn bị dữ liệu, đánh giá sẵn sàng và demo |

| Mã | Vai | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng hợp đồng | CP1 (15–55′) | `starter/contracts.py`; mỗi ranh giới có ca đúng, thiếu, độc |
| P2 | Trưởng đo | CP2, CP4 so cặp | `starter/full_chain.py`, `starter/compare.py`; mọi số có k, n, CI |
| P3 | Trưởng quy lỗi | CP3 (90–125′) | `starter/attribution.py`; bảng nhãn trước/sau, lý do chọn chỗ sửa |
| P4 | Trưởng sửa sản phẩm | CP4 (125–170′) | `product/*.py`; mỗi lỗi một commit, chạy lại `all` sau mỗi lỗi |
| P5 | Trưởng hồ sơ và demo, điều phối | CP0, CP5, CP6 | `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`; giữ giờ và tag |

Nhóm 4 người: P2 kiêm P5. Nhóm 3 người: P1 kiêm P3, P2 kiêm P5. Ở CP4, cả nhóm cùng đọc bảng quy lỗi; P4 sửa, một người khác đọc lại diff trước khi commit.

Điền tệp này trước phút 15. Cột MSHV chỉ ghi chữ số: `submit-check` dùng nó để tìm `submission/INDIVIDUAL/<MSHV>.md` của từng người, và chữ số cuối chọn lát cắt phân tích cá nhân.

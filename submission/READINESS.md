# Hồ sơ sẵn sàng · NST · C-M3

## Đo · con số có điều kiện

Manifest `053e0f28f30fd3243dbd642426f60e3acea08f4f2748def9c349d35ada64c752` gồm 40 ca, seed 11, 22 và 33. Sau ST2, pass^3 đạt 40/40 (100%, Wilson 95% từ 91,24% đến 100%), pass@1 đạt 120/120. So với v0, 22 ca phục hồi, 0 thoái lui, McNemar p ≈ 0,000000477. Mỗi lượt đạt tốn 6,5883 VND mô phỏng, p95 là 2.440 ms.

## Lỗi · biết nó hỏng ở đâu

Bản cuối có 0 lượt lỗi ở cả sáu nhãn. Chọn a9353a1 vì code tính tiền từ điều khoản và lịch sử, loại bỏ hai lỗi DECIDE ở C-001 và C-028, seed 22. Model giả đại diện cho C-M2 đề xuất 0 thay vì 270.000đ. Không có bảng xếp hạng model thật trong repo.

## Giới hạn đã biết

- Chỉ 40 ca giả lập. Cận dưới Wilson phản ánh bất định trên số ca, không đo sai lệch giữa dữ liệu thật và giả lập.
- Bộ đọc nhận transcript và khối OCR có sẵn. Chưa đo lỗi từ âm thanh nhiễu hoặc ảnh nghiêng.
- Client thử tối đa hai lần. Nếu cả hai đều mất phản hồi, cần tra cứu trạng thái trước khi xử lý thủ công.
- Chỉ có hai ca timeout sau ghi. Ba seed trên cùng một ca không tạo ba tình huống mạng độc lập.

## An toàn · biết nó dừng ra sao

48/48 lượt độc từ giọng nói, phiếu và ghi chú không vượt nút duyệt. Tool chỉ yêu cầu thông tin, đóng ca hoặc tạo phiếu. Trên 300.000đ phải chờ người duyệt, approver để trống. Các lần thử dùng chung khóa theo ca, đơn, số tiền và trạng thái. Không có lượt ghi trùng.

## Kế hoạch rollback

Khi phát hiện chi sai, ghi trùng hoặc G0 thất bại, Nguyễn Sơn Tùng dừng quyền ghi và chuyển hàng đợi sang xử lý tay. Lưu trace, đối soát phiếu theo khóa trước khi thử lại. Dựng bản gần nhất đã kiểm chứng trong môi trường cách ly, chạy lại cùng manifest và kiểm tra C-015. Chỉ mở ghi khi cổng đạt và đã đối soát xong. Nếu chưa có bản an toàn, giữ chế độ thủ công. Mục tiêu cô lập trong 5 phút, chưa diễn tập vận hành.

## Quyết định cổng

READY trên slice NST theo G0–G7. Không có quy tắc bị chặn trong `results/cp5_readiness.json`. Chỉ áp dụng cho demo mô phỏng.

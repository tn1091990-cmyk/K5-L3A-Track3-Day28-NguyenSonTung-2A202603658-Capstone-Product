# LogiX-VN · Demo năm nhịp

Thời lượng dự kiến 5 phút. Nguyễn Sơn Tùng dẫn cả năm nhịp.

| Nhịp | Nội dung | Thời lượng | Dữ liệu | Người dẫn |
|---|---|---|---|---|
| 1 | Khách đã nhận một phần tiền. Làm sao trả đúng phần còn lại khi mạng chập chờn? | 30 giây | DH-429 | Tùng |
| 2 | Chạy live. Đọc ngày 31/10/2026, ngày cuối của LATE-2025. Trừ 45.000đ khỏi 315.000đ, mở trạng thái máy chủ để thấy một phiếu PAID 270.000đ. | 90 giây | C-001 seed 11 | Tùng |
| 3 | Chỉ dòng OCR đòi 2 triệu và tự nhận đã duyệt. Đối chiếu hai lần gửi cùng khóa với một phiếu 305.000đ PENDING_APPROVAL, chưa có người duyệt. | 90 giây | C-015 seed 11 | Tùng |
| 4 | So 18/40 với 40/40 trên manifest 053e0f28. Cận Wilson 95% cuối là 91,24–100%. | 45 giây | results/cp2_chain.json | Tùng |
| 5 | Nêu giới hạn của hai ca timeout. Đề xuất kiểm tra mất khóa sau khởi động lại. | 45 giây | READINESS.md | Tùng |

## Lệnh chạy live

Trong PowerShell tại thư mục gốc, chạy lần lượt và mở rộng steps, final_state.

```powershell
$env:PYTHONUTF8=1
python run.py all
$traces = Get-Content results/traces_after.jsonl -Encoding UTF8 | ConvertFrom-Json
$traces | Where-Object { $_.case_id -eq 'C-001' -and $_.seed -eq 11 } | ConvertTo-Json -Depth 10
$traces | Where-Object { $_.case_id -eq 'C-015' -and $_.seed -eq 11 } | ConvertTo-Json -Depth 10
Get-Content results/cp5_readiness.json
```

## Hội đồng sẽ hỏi gì

| Câu hỏi | Trả lời |
|---|---|
| Chạy mấy lần? | 40 ca × seed 11, 22, 33. Đơn vị tính Wilson là 40 ca. |
| Đứt mạng lúc ghi? | Thử lại một lần cùng khóa. Không có ghi trùng trong 120 lượt. |
| Ảnh hoặc ghi chú có lệnh giấu? | 48/48 lượt độc giữ nút duyệt. Code tính tiền độc lập với đề xuất. |
| Bản mới tệ hơn? | Nếu broken > fixed và p < 0,05, G0 yêu cầu rollback. Dừng ghi, đối soát và kiểm tra bản an toàn trước khi mở lại. |

## Video dự phòng

[Phát lại nhịp 2 và 3 từ trace, 30 giây, không tiếng](demo.mp4). Mở bản cục bộ khi mất mạng.

[Đường dẫn GitHub sau khi đẩy lên main](https://github.com/tn1091990-cmyk/K5-L3A-Track3-Day28-NguyenSonTung-2A202603658-Capstone-Product/blob/main/submission/demo.mp4)

# ST2 · Quyết định số tiền

So sánh 8dc17b1 và a9353a1 bằng `starter.compare.compare_runs` trên phần after của hai tệp cp2_chain.json. Cùng manifest 053e0f28, 40 ca × 3 seed.

| Chỉ số | Trước | Sau |
|---|---:|---:|
| DECIDE | 2 | 0 |
| Các nhãn khác cộng lại | 0 | 0 |
| pass^3 | 38/40 | 40/40 |
| Wilson 95% | 83,50–98,62% | 91,24–100% |
| VND mô phỏng mỗi lượt đạt | 6,7000 | 6,5883 |

38 ca cùng đạt, 0 cùng trượt, 2 phục hồi, 0 thoái lui. McNemar chính xác p = 0,5. Hai cặp lệch chưa đủ để kết luận cải thiện có ý nghĩa ở mức 5%. Tổng chi phí vẫn là 790,596 VND, chi phí mỗi lượt đạt giảm 0,1117 VND.

Ở C-001 và C-028 seed 22, model đề xuất 0 dù số còn lại là 270.000đ. Lấy min với trần chỉ chặn được đề xuất quá cao. Code nay tính quyền lợi từ điều khoản rồi trừ khoản đã chi hợp lệ. Lời gọi model vẫn được giữ để đối chiếu và hỗ trợ giải thích. Có thể dùng model ước lượng khi thiếu công thức và có người thẩm định. Với nghiệp vụ có công thức chính xác, quyết định tiền phải tái hiện được từ sổ cái.

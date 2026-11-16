# LLM Usage Log (Nhật ký Sử dụng Công cụ Trí tuệ Nhân tạo)

Theo quy định về Liêm chính Học thuật của môn học **CSC17104 - Lập trình cho Khoa học Dữ liệu**, tài liệu này ghi nhận lại toàn bộ các hoạt động tham khảo và hỗ trợ từ công cụ AI / LLM trong quá trình thực hiện đồ án.

> **Cam kết:** Các thành viên trong nhóm hiểu rõ toàn bộ nội dung mã nguồn, các quyết định tiền xử lý, phương pháp phân tích và mô hình máy học được trình bày trong đồ án; công cụ AI chỉ đóng vai trò hỗ trợ giải thích cú pháp, đề xuất cấu trúc và tối ưu hóa tài liệu.

---

## Bảng Nhật Ký Sử Dụng LLM

| Ngày | Công cụ sử dụng | Mục đích / Nội dung câu hỏi | Kết quả nhận được | Cách nhóm tiếp thu / Tinh chỉnh |
|:---|:---|:---|:---|:---|
| 14/10/2026 | Google Gemini / Antigravity | Tư vấn cấu trúc thư mục chuẩn theo yêu cầu đồ án (PDF rubric) | Đề xuất cấu trúc thư mục `data/`, `notebooks/`, `src/`, `environment.yml` và template các file | Nhóm tùy biến cấu trúc phù hợp với dataset Spotify Songs, bổ sung module tải dữ liệu tự động |
| 14/10/2026 | Google Gemini / Antigravity | Gợi ý ý tưởng câu hỏi nghiên cứu thỏa mãn tiêu chí chiều sâu D2 - D6 và Machine Learning | Danh sách câu hỏi phân tích xu hướng âm nhạc theo thập kỷ, độ phổ biến bài hát, phân loại thể loại | Nhóm chọn lọc, điều chỉnh lại biến số và định nghĩa bài toán phân loại để tránh data leakage |
| 14/10/2026 | Google Gemini / Antigravity | Hỗ trợ cấu trúc Notebook 01 theo chuẩn 5 phần, xử lý định dạng ngày tháng đa dạng và chuẩn hóa biểu đồ | Cung cấp mã nguồn xử lý chuỗi ngày tháng mixed-format, vẽ biểu đồ phân phối và so sánh ma trận âm học giữa các thể loại | Sinh viên tự chạy kiểm thử trên dữ liệu thực tế, kiểm tra số dòng khuyết và xác thực logic loại bỏ 5 dòng khuyết |
| 29/10/2026 | Google Gemini / Antigravity | Tư vấn thiết kế 2 câu hỏi nghiên cứu đặc thù, hỗ trợ cấu trúc kiểm định thống kê (D2 - D6) và hàm tính khoảng tin cậy Bootstrap cho Notebook 02 | Gợi ý quy trình kiểm toán chất lượng dữ liệu, hàm tính Cohen's d, Bootstrap CI và kiểm định độ bền vững qua 5 ngưỡng Popularity | Sinh viên tự chọn lọc ngưỡng lọc, chạy đối chiếu kết quả kiểm định Mann-Whitney U, hiện tượng Loudness War và diễn giải sự khác biệt giữa các thể loại |
| 11/11/2026 | Google Gemini / Antigravity | Rà soát dự án theo PDF rubric & chuẩn bài lab (vectorization, kiểm thử `assert`, tránh thiên lệch `keep='first'`), hỗ trợ thiết kế và triển khai Q5 & Q6 (`02_analysis_q5_q6.ipynb`) | Đề xuất tái cấu trúc hàm vector hóa trong `src/utils.py`, sửa neo đường dẫn `src/data_loader.py`, và khung phân tích D2 - D6 cho Q5 (Cross-Genre) & Q6 (Major/Minor) | Sinh viên tự kiểm chứng số liệu thực tế trên 32,833 bản ghi, viết test `assert` trên mẫu nhỏ, chỉnh sửa thống kê kiểm soát confounder và chạy kiểm tra lại toàn bộ 3 notebook |
| 14/11/2026 | Google Gemini / Antigravity | Rà soát toàn diện Q5 & Q6 theo rubric môn học; bổ sung mục Hướng phát triển tương lai (Future Work) cho C5 và C6 | Tư vấn các hướng mở rộng phương pháp (Causal Inference PSM/2SLS, Manifold Learning/Embeddings) cho Q5 và phân tích tiến trình hợp âm chi tiết (Chord Progressions/GAMs) cho Q6 | Sinh viên đối chiếu rubric đề bài, tích hợp các luận điểm mở rộng và tự chỉnh sửa nội dung phản ánh đúng bối cảnh âm nhạc của đồ án |
| 16/11/2026 | Google Gemini / Antigravity | Hoàn thiện tiêu chí kiểm soát số dòng dữ liệu (Cell 12) & bổ sung luận điểm kiểm soát sai số Family-wise (Multiple Testing Correction — Bonferroni/FDR) cho Q5 và Q6 | Đề xuất mã nguồn bổ sung `print_row_count_change` và nội dung luận điểm hiệu chỉnh Bonferroni tại các mục phân tích D5, thảo luận kết quả C5/C6 | Sinh viên tự kiểm tra tính nhất quán số dòng (-8,855 dòng), rà soát lại các giá trị p-value trước và sau hiệu chỉnh Bonferroni để đảm bảo tính chặt chẽ |

*(Tiếp tục cập nhật trong suốt quá trình thực hiện đồ án)*

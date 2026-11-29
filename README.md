# CSC17104 - Lập Trình Cho Khoa Học Dữ Liệu
## ĐỒ ÁN CUỐI KỲ: KHÁM PHÁ VÀ PHÂN TÍCH BỘ DỮ LIỆU SPOTIFY SONGS

> **Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM**  
> **Khoa Công nghệ Thông tin**  
> **Bộ môn Khoa học Dữ liệu**

---

## 👥 1. Thông Tin Nhóm & Phân Công Công Việc

* **Kho lưu trữ mã nguồn (GitHub Repository):** [https://github.com/chauvsnhat/CSC17104_Final_Project_30000_Spotify_Songs](https://github.com/chauvsnhat/CSC17104_Final_Project_30000_Spotify_Songs)
* **Bảng phân công & Quản lý tiến độ (Trello / Google Sheets):** [Link bảng theo dõi công việc nhóm](https://trello.com/b/JouleRZw/csc17104-final)

| STT | Họ và Tên | MSSV | Vai trò / Nhánh Git | Câu hỏi phụ trách | Tỷ lệ đóng góp |
|:---:|:---|:---:|:---:|:---|:---:|
| 1 | *LÊ NGUYỄN MINH NHẬT* | *23120068* | Leader / minhnhat | Q1 & Q2 | 100% |
| 2 | *NGUYỄN TRẦN QUỲNH NHƯ* | *23120069* | Member / quynhnhu | Q3 & Q4 | 100% |
| 3 | *ĐẶNG MAI QUỐC* | *23120078* | Member / dangquoc | Q5 & Q6 | 100% |

---

## 📊 2. Giới Thiệu Bộ Dữ Liệu (Dataset Description)

* **Tên bộ dữ liệu:** 30,000 Spotify Songs
* **Chủ đề:** Dữ liệu âm thanh và siêu dữ liệu của các bài hát trên nền tảng Spotify từ những năm 1960 đến 2020.
* **Nguồn dữ liệu:** Được chia sẻ trên chương trình [TidyTuesday (2020-01-21)](https://github.com/rfordatascience/tidytuesday/blob/master/data/2020/2020-01-21/readme.md).
* **Tác giả thu thập:** Kaylin Pavlik thu thập thông qua package R `spotifyr` (tác giả: Charlie Thompson, Josiah Parry, Donal Phipps, Tom Wolff) từ Spotify Web API.
* **Giấy phép (License):** Tuân theo điều khoản sử dụng của Spotify Developer Terms of Service và TidyTuesday Open Data (sử dụng phi thương mại cho mục đích học tập và nghiên cứu).
* **Quy mô:** $32.833$ dòng và $23$ cột.
* **Các công trình/notebook công khai liên quan:**
  * [Kaylin Pavlik's Blog: Classifying songs genres with audio features](https://www.kaylinpavlik.com/classifying-songs-genres/)
  * Điểm khác biệt của đồ án: Đồ án không chỉ phân loại thể loại như bài viết gốc mà còn phân tích xu hướng thời lượng qua 7 thập kỷ (Q1), so sánh "gu" âm thanh nội bộ từng thể loại (Q2), đo độ thuần khiết/giao thoa bằng không gian k-NN (Q3), huấn luyện mô hình ML chia theo nghệ sĩ để tránh rò rỉ dữ liệu (Q4), kiểm chứng sức hút giao thoa đa thể loại (Q5) và sự dịch chuyển giọng điệu Trưởng/Thứ (Q6).

---

## ❓ 3. Danh Sách Câu Hỏi Nghiên Cứu (Research Questions)

1. **Câu hỏi 1 (Q1 - Thời lượng bài hát qua thời gian):** *Thời lượng bài hát (`duration_min`) đã thay đổi như thế nào qua các thập kỷ từ năm 1960 đến 2020? Xu hướng bài hát ngày càng ngắn đi có diễn ra ở tất cả các thể loại nhạc hay chỉ do sự thay đổi tỷ trọng của một vài thể loại?* (Thỏa tiêu chí **D2, D3, D4**)
2. **Câu hỏi 2 (Q2 - So sánh yếu tố tạo độ phổ biến theo từng thể loại):** *Trên Spotify, có phải mọi dòng nhạc đều dùng chung một "công thức" âm thanh để tạo nên bài hát nổi bật (Top 20% phổ biến nhất) hay mỗi thể loại lại có một "gu" khác nhau?* (Thỏa tiêu chí **D3, D4, D5, D6**)
3. **Câu hỏi 3 (Q3 - Phân tích đa biến & Tương quan thể loại):** *Mức độ đa dạng âm học và tính thuần khiết âm học giữa 6 thể loại nhạc lớn khác nhau ra sao, và những thể loại con nào có sự giao thoa phong cách mạnh nhất?* (Thỏa tiêu chí **D2, D3, D4**)
4. **Câu hỏi 4 (Q4 - Machine Learning):** *Dựa hoàn toàn vào các đặc trưng âm học sẵn có khi sản xuất bài hát (loại trừ metadata tránh rò rỉ dữ liệu), liệu mô hình học máy có thể dự đoán chính xác Thể loại chính (`playlist_genre`) của bài hát không? Mô hình nào hoạt động tốt nhất và đặc trưng nào đóng vai trò quyết định?* (Thỏa tiêu chí **ML Pipeline, Baseline, Tuning, Error Analysis, Model Interpretation**)
5. **Câu hỏi 5 (Q5 - Bài hát giao thoa nhiều thể loại có thực sự phổ biến hơn? — Đặng Mai Quốc):** *Liệu các bài hát xuất hiện ở nhiều thể loại (giao thoa) có thực sự phổ biến hơn các bài chỉ nằm trong một thể loại không? Lợi thế này đến từ việc bài hát có âm thanh dễ nghe, gần với nhạc Pop đại chúng, hay chỉ đơn thuần do được xuất hiện trên nhiều danh sách phát (playlist)?* (Thỏa tiêu chí **D2, D3, D4, D5, D6**)
6. **Câu hỏi 6 (Q6 - Tỷ lệ nhạc giọng Thứ có tăng qua các thập kỷ và có đúng "Trưởng vui – Thứ buồn"? — Đặng Mai Quốc):** *Tỷ lệ bài hát sử dụng giọng Thứ (Minor, `mode = 0`) có thực sự tăng lên qua các thập kỷ từ 1960s đến 2020s hay không? Và quan niệm phổ biến "Nhạc giọng Trưởng thì vui – Nhạc giọng Thứ thì buồn" có còn đúng trên dữ liệu Spotify, hay còn phụ thuộc vào từng thể loại nhạc?* (Thỏa tiêu chí **D2, D3, D4, D5, D6**)

---

## 💡 4. Tóm Tắt Phát Hiện Chính (Key Findings)

* **Q1 — Xu hướng bài hát ngày càng ngắn đi ở mọi thể loại:** Thời lượng trung bình đạt đỉnh vào thập niên 1980s ($4.47$ phút) và giảm liên tục xuống còn $3.24$ phút ở thập niên 2020s ($-27.5\%$). Khi tách riêng từng thể loại (kiểm soát cơ cấu dữ liệu từ Rock sang Pop/EDM/Rap, chỉ xét ô có $n \ge 30$), cả 6/6 thể loại đều rút ngắn thời lượng rõ rệt (Rap $-34.9\%$, EDM $-34.5\%$, R&B $-32.5\%$, Latin $-27.5\%$, Pop $-25.5\%$, Rock $-15.3\%$).
* **Q2 — Không có công thức chung, mỗi thể loại có một "gu" riêng để lọt Top 20%:** Phân tích trong giai đoạn streaming (`2010s–2020s`) để tránh nhiễu từ các bản thu cũ cho thấy: điểm chung hiếm hoi ở cả 6 thể loại là bài nổi bật có giọng hát rõ (ít không lời `instrumentalness`: $d$ từ $-0.098$ đến $-0.488$) và âm lượng hậu kỳ cao hơn (`loudness`: $+0.148$ đến $+0.370$). Ngược lại, các yếu tố đặc thù phân hóa mạnh: **Rap** cần tính dễ nhảy (`danceability`: $d = +0.505$); **EDM** phổ biến trên Spotify chuộng phong cách có ca sĩ hát, nhạc cụ mộc (`acousticness`: $+0.337$), vui tươi (`valence`: $+0.286$), gọn nhẹ (`duration_min`: $-0.328$) và năng lượng dịu hơn (`energy`: $-0.297$); còn **R&B** lại thiên về bài ngắn ($-0.319$) và cảm xúc lắng đọng (`valence`: $-0.142$). Toàn bộ 10/10 phát hiện giữ vững khi mở rộng ra toàn bộ `1960s–2020s`, siết lên Top 10%, bỏ `popularity = 0` hay dùng tương quan Spearman.
* **Q5 — Lợi thế bài hát giao thoa nhiều thể loại & âm thanh gần nhạc Pop:** Điểm phổ biến tăng đều theo số thể loại mà bài hát góp mặt ($1 \rightarrow 5$ thể loại: $37.92 \rightarrow 93.14$). Ngay cả khi đối chứng cùng xuất hiện trên $\ge 2$ danh sách phát, nhóm giao thoa thể loại (`Cross-Genre`, $61.68$) vẫn vượt trội nhóm chỉ nằm trong một thể loại (`Multi-Playlist 1 genre`, $56.17$) thêm $+5.51$ điểm ($d = +0.251$, $p = 1.46 \times 10^{-17}$), sở hữu âm thanh gần nhạc Pop hơn (`dist_pop_z`: $2.628$ vs $2.820$, $p = 1.68 \times 10^{-12}$), có giọng hát rõ ràng (`instrumentalness`: $0.037$) và thời lượng gọn gàng ($\approx 3.60$ phút); kết luận giữ vững trong cả 6/6 thể loại của thập kỷ `2010s` ($+22.09$ đến $+28.60$ điểm).
* **Q6 — Tỷ lệ nhạc giọng Thứ tăng gấp đôi & Phá vỡ quan niệm "Trưởng vui – Thứ buồn":** Tỷ lệ bài hát giọng Thứ (`mode = 0`) tăng hơn gấp đôi từ $21.97\%$ (1960s) lên $46.49\%$ (2020s) ($\chi^2 = 221.70$, $p = 4.52 \times 10^{-45}$), xuất hiện ở cả sự dịch chuyển sang Rap/EDM/R&B lẫn bên trong từng thể loại (Rock tăng từ $23.6\%$ lên $48.9\%$). Quan niệm "Trưởng vui hơn Thứ" không đúng khi xét toàn cục ($d = -0.006$, $p = 0.572$) và **phân hóa rõ theo thể loại**: chỉ đúng ở Rock (`Major > Minor`, $d = +0.155$, $p = 2.82 \times 10^{-6}$), không khác biệt ở EDM/Pop và đảo chiều ở R&B (`Minor > Major`, $d = -0.131$, $p = 7.18 \times 10^{-6}$).
* **Q4 — Thể loại chỉ một phần là thực thể âm học:** Chỉ với 12 đặc trưng âm học và chia train/test theo nghệ sĩ (không nghệ sĩ nào xuất hiện ở cả hai tập), `HistGradientBoosting` đạt Macro-F1 $0.521$ (baseline đa số $0.046$; Top-2 Accuracy $74.5\%$). Mô hình tuyến tính kém hơn khoảng $8$ điểm, còn tinh chỉnh chỉ thêm $+0.004$: trần hiệu năng nằm ở đặc trưng, không ở mô hình. `danceability`, `tempo`, `speechiness`, `energy` chiếm $63\%$ tầm quan trọng, trong khi `key`/`mode` gần như bằng $0$. Rock ($F1 = 0.658$) và EDM ($0.624$) dễ nhận diện, Pop khó nhất ($0.363$). Bất ngờ là bài hit (popularity $\ge 76$) khó phân loại nhất (accuracy $0.34$). Kết luận bền vững qua 5 seed ($0.528 \pm 0.019$).
* **Q3 — Pop là thể loại "không có vùng riêng" & cầu nối EDM-Pop:** Trong không gian 10 đặc trưng âm học chuẩn hóa, Rap trải rộng nhất (khoảng cách TB tới tâm $3.08$) và Pop hẹp nhất ($2.56$), nhưng khác biệt nhỏ ($\varepsilon^2 = 0.041$) và hơn $93\%$ độ đa dạng nằm *trong* từng thể loại con. Mọi thể loại thuần khiết hơn ngẫu nhiên ($37.4\%$ so với $16.8\%$ hàng xóm cùng thể loại, permutation $p \le 0.005$); Rock (lift $\times 3.1$) và EDM ($\times 2.7$) thuần khiết nhất, **Pop kém thuần khiết nhất ở 10/10 kịch bản bền vững** (chỉ $26.5\%$ hàng xóm là Pop). Giao thoa mạnh nhất là `pop edm` ↔ `dance pop` (lift $1.70$, khoảng cách tâm $0.29$, $123$ bài dùng chung); `new jack swing` ↔ `southern hip hop` chỉ là giao thoa của thập niên 1990s (biến mất khi cố định 2010s).

---

## 📁 5. Cấu Trúc Thư Mục Dự Án (Repository Structure)

```text
CSC17104_Final_Project_30000_Spotify_Songs/
├── .gitignore                          # Cấu hình bỏ qua file nhị phân, cache, dữ liệu lớn
├── environment.yml                     # Cấu hình môi trường Conda có khả năng tái lập
├── LLM_USAGE.md                        # Nhật ký sử dụng công cụ AI (theo chuẩn liêm chính)
├── README.md                           # Giới thiệu đồ án, thành viên, hướng dẫn chạy
├── slides.pdf                          # Slide báo cáo cuối kỳ (bổ sung khi hoàn tất thuyết trình)
├── data/
│   ├── raw/
│   │   ├── .gitkeep
│   │   └── spotify_songs.csv           # File dữ liệu gốc (~7.97MB, không commit lên Git)
│   └── processed/
│       └── .gitkeep                    # File dữ liệu sau khi làm sạch (không commit lên Git)
├── docs/
│   └── DATASET_ORIGIN.md               # Tài liệu chi tiết từ tác giả TidyTuesday
├── notebooks/
│   ├── 01_collection_exploration.ipynb # Mục 1 (Thu thập) & Mục 2 (Khám phá dữ liệu)
│   ├── 02_analysis.ipynb               # Mục 3 & Mục 4 (Q1 & Q2 - Thời lượng & gu từng thể loại)
│   ├── 02_analysis_q3.ipynb            # Mục 3 & Mục 4 (Q3 - Đa dạng, thuần khiết & giao thoa thể loại)
│   ├── 02_analysis_q5_q6.ipynb         # Mục 3 & Mục 4 (Q5 & Q6 - Sức hút Crossover & Dịch chuyển giọng điệu)
│   └── 03_ml_question.ipynb            # Mục 3 & Mục 4 (Q4 - Câu hỏi Machine Learning)
├── src/
│   ├── __init__.py
│   ├── data_loader.py                  # Module tự động tải và nạp dữ liệu an toàn
│   └── utils.py                        # Các hàm tiện ích dùng chung (vẽ biểu đồ, kiểm tra dòng)
└── tests/
    └── test_src.py                     # Kiểm thử đơn vị cho module src/data_loader.py và src/utils.py
```

---

## 🚀 6. Hướng Dẫn Cài Đặt Và Chạy (How to Reproduce)

### Bước 0: Tải mã nguồn từ GitHub
```bash
git clone https://github.com/chauvsnhat/CSC17104_Final_Project_30000_Spotify_Songs.git
cd CSC17104_Final_Project_30000_Spotify_Songs
```

### Bước 1: Khởi tạo môi trường Conda
Mở terminal (Anaconda Prompt hoặc Bash) tại thư mục dự án và chạy:
```bash
conda env create -f environment.yml
conda activate pds_spotify
```

### Bước 2: Tự động tải / kiểm tra dữ liệu
Dữ liệu gốc có thể được đặt tại `data/raw/spotify_songs.csv`. Nếu file chưa có sẵn, hàm `src.data_loader.load_spotify_data()` sẽ tự động tải trực tiếp từ GitHub repository chính thức của TidyTuesday.

### Bước 3: Chạy các Notebook theo thứ tự
1. `notebooks/01_collection_exploration.ipynb`: Đọc hiểu cấu trúc, xử lý giá trị khuyết, chuẩn hóa kiểu dữ liệu, bảng tóm tắt 5 số và xuất dữ liệu sạch `data/processed/spotify_songs_cleaned.csv`.
2. `notebooks/02_analysis.ipynb`: Giải quyết các câu hỏi phân tích Q1–Q2 (xu hướng thời lượng qua 7 thập kỷ và so sánh yếu tố nổi bật theo từng thể loại).
3. `notebooks/02_analysis_q3.ipynb`: Giải quyết câu hỏi Q3 (đa dạng, thuần khiết âm học của 6 thể loại & giao thoa giữa 24 thể loại con).
4. `notebooks/02_analysis_q5_q6.ipynb`: Giải quyết câu hỏi phân tích chuyên sâu Q5–Q6 (giao thoa đa thể loại & sự dịch chuyển giọng điệu Trưởng/Thứ).
5. `notebooks/03_ml_question.ipynb`: Xây dựng pipeline máy học phân loại thể loại bài hát và phân tích độ quan trọng của đặc trưng.

### Bước 4: Chạy kiểm thử đơn vị (Unit Tests)
```bash
python -m unittest discover -s tests -v
```

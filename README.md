# CSC17104 - Lập Trình Cho Khoa Học Dữ Liệu
## ĐỒ ÁN CUỐI KỲ: KHÁM PHÁ VÀ PHÂN TÍCH BỘ DỮ LIỆU SPOTIFY SONGS

> **Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM**  
> **Khoa Công nghệ Thông tin**  
> **Bộ môn Khoa học Dữ liệu**

---

## 👥 1. Thông Tin Nhóm & Phân Công Công Việc

* **Bảng phân công & Quản lý tiến độ (Trello / Google Sheets):** [Link bảng theo dõi công việc nhóm](https://trello.com/b/JouleRZw/csc17104-final)

| STT | Họ và Tên | MSSV | Vai trò / Nhánh Git | Câu hỏi phụ trách | Tỷ lệ đóng góp |
|:---:|:---|:---:|:---:|:---|:---:|
| 1 | *LÊ NGUYỄN MINH NHẬT* | *23120068* | Leader / minhnhat | Q1 & Q2 | 100% |
| 2 | *NGUYỄN TRẦN QUỲNH NHƯ* | *23120069* | Member / ---- | Q3 & Q4 | 100% |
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
  * Điểm khác biệt của đồ án: Đồ án này không chỉ phân loại thể loại mà còn phân tích sự biến đổi âm học theo dòng thời gian (thập kỷ), kiểm định thống kê sự khác biệt giữa các bài hát thịnh hành (Hits) và kiểm soát các biến gây nhiễu.

---

## ❓ 3. Danh Sách Câu Hỏi Nghiên Cứu (Research Questions)

1. **Câu hỏi 1 (Q1 - Phân tích xu hướng thời gian):** *Thời lượng bài hát (`duration_min`) và các chỉ số sản xuất âm thanh cốt lõi (âm lượng `loudness`, năng lượng `energy`, tính khiêu vũ `danceability`) đã biến đổi như thế nào từ thời kỳ đĩa vật lý (1960s–1990s) sang kỷ nguyên phát trực tuyến (2000s–2020s)? Xu hướng bài hát ngày càng ngắn dần có diễn ra đồng loạt trên cả 6 thể loại âm nhạc hay chỉ là do sự trỗi dậy của một vài thể loại cục bộ (Nghịch lý Simpson)?* (Thỏa tiêu chí **D2, D3, D4**)
2. **Câu hỏi 2 (Q2 - Kiểm định thống kê):** *Liệu các bản Hit thịnh hành (`track_popularity >= 75`) có thực sự đòi hỏi tiết tấu nhanh (`tempo`), giai điệu vui tươi (`valence`) hay năng lượng bùng nổ (`energy`) vượt trội hơn bài hát thông thường như các định kiến truyền miệng hay không? Những đặc trưng âm học nào thực sự tạo nên sự khác biệt có ý nghĩa thống kê giữa bài Hit và Non-Hit, và kết luận này có bền vững trước các ngưỡng định nghĩa Top Hit khác nhau?* (Thỏa tiêu chí **D3, D5, D6**)
3. **Câu hỏi 3 (Q3 - Phân tích đa biến & Tương quan thể loại):** *Mức độ đa dạng âm học và tính thuần khiết âm học giữa 6 thể loại nhạc lớn khác nhau ra sao, và những thể loại con nào có sự giao thoa phong cách mạnh nhất?* (Thỏa tiêu chí **D2, D3, D4**)
4. **Câu hỏi 4 (Q4 - Machine Learning):** *Dựa hoàn toàn vào các đặc trưng âm học sẵn có khi sản xuất bài hát (loại trừ metadata tránh rò rỉ dữ liệu), liệu mô hình học máy có thể dự đoán chính xác Thể loại chính (`playlist_genre`) của bài hát không? Mô hình nào hoạt động tốt nhất và đặc trưng nào đóng vai trò quyết định?* (Thỏa tiêu chí **ML Pipeline, Baseline, Tuning, Error Analysis, Model Interpretation**)
5. **Câu hỏi 5 (Q5 - Sức hút của âm nhạc giao thoa thể loại & Cấu trúc âm thanh đại chúng — Đặng Mai Quốc):** *Liệu các bài hát giao thoa nhiều thể loại (Crossover) có thực sự đạt độ phổ biến vượt trội hơn bài hát thuần một thể loại hay không? Lợi thế này đến từ việc sở hữu cấu trúc âm thanh đại chúng (hướng về chuẩn Pop) hay đơn thuần chỉ là hiệu ứng hiển thị do xuất hiện trên nhiều danh sách phát?* (Thỏa tiêu chí **D2, D3, D4, D5, D6**)
6. **Câu hỏi 6 (Q6 - Dịch chuyển giọng điệu Trưởng/Thứ & Thử thách định kiến cảm xúc hòa âm — Đặng Mai Quốc):** *Âm nhạc hiện đại có thực sự ngày càng chuộng giọng Thứ (Minor) hơn giọng Trưởng (Major) qua các thập kỷ hay không? Và định kiến nhạc lý truyền thống "Giọng Trưởng vui tươi – Giọng Thứ u buồn" có còn đúng trong kỷ nguyên nhạc số, hay cảm xúc bài hát phụ thuộc vào thể loại âm nhạc?* (Thỏa tiêu chí **D2, D3, D4, D5, D6**)

---

## 💡 4. Tóm Tắt Phát Hiện Chính (Key Findings)

* **Q1 — Kỷ nguyên bài hát ngắn & Cuộc chiến âm lượng (Loudness War):** Thời lượng trung bình giảm đồng loạt ở cả 6 thể loại từ đỉnh $4.47$ phút (1980s) xuống $3.24$ phút (2020s) ($-27.5\%$; EDM giảm mạnh nhất $-43.2\%$), chứng minh tính phổ quát của xu hướng rút ngắn và bác bỏ hoàn toàn Nghịch lý Simpson. Đồng thời, âm lượng trung bình tăng từ $-9.92$ dB (1960s) lên đỉnh $-6.39$ dB (2010s) do kỹ thuật nén dải động kỹ thuật số.
* **Q2 — Giải mã cấu trúc bản Top Hit & Nghịch lý Năng lượng:** Bác bỏ định kiến phổ biến: bài Hit không đòi hỏi tiết tấu nhanh (`tempo` $p = 0.143$, $d = -0.008$) hay cảm xúc vui tươi (`valence` $p = 0.206$, $d = +0.037$). Ngược lại, xác lập **Nghịch lý Năng lượng**: bài Hit có `energy` thấp hơn bài thông thường ($-0.042$, $d = -0.231$, $p = 8.89 \times 10^{-22}$), nhưng sở hữu `danceability` cao hơn ($+0.024$, $p = 1.60 \times 10^{-10}$) và `loudness` lớn hơn ($+0.681$ dB, $p = 1.75 \times 10^{-16}$); kết luận bền vững qua mọi ngưỡng Hit $60 - 80$.
* **Q5 — Lợi thế bài hát Crossover & Công thức âm thanh đại chúng:** Điểm phổ biến tăng vọt theo số thể loại mà bài hát góp mặt ($1 \rightarrow 5$ thể loại: $37.92 \rightarrow 93.14$). Ngay cả khi đối chứng cùng xuất hiện trên $\ge 2$ danh sách phát, nhóm giao thoa thể loại (`Cross-Genre`, $61.68$) vẫn vượt trội nhóm chỉ nằm trong một thể loại (`Multi-Playlist 1 genre`, $56.17$) thêm $+5.51$ điểm ($d = +0.251$, $p = 1.46 \times 10^{-17}$), sở hữu cấu trúc âm thanh gần với chuẩn nhạc Pop (giọng hát rõ ràng, ít nhạc không lời, thời lượng gọn gàng $\approx 3.6$ phút); kết luận bền vững trong cả 6 thể loại của thập kỷ 2010s ($+22.09$ đến $+28.60$ điểm).
* **Q6 — Sự trỗi dậy của giọng Thứ & Phá vỡ định kiến "Trưởng vui – Thứ buồn":** Tỷ lệ bài hát giọng Thứ (`mode = 0`) tăng hơn gấp đôi từ $21.97\%$ (1960s) lên $46.49\%$ (2020s) ($\chi^2 = 221.70$, $p = 4.52 \times 10^{-45}$), phản ánh cơ chế hòa âm của xu hướng âm nhạc ngày càng trầm lắng. Định kiến nhạc lý cổ điển "Trưởng vui hơn Thứ" không còn đúng khi xét toàn cục ($d = -0.006$, $p = 0.572$) và **phân cực rõ rệt theo thể loại**: chỉ đúng ở Rock (`Major > Minor`, $d = +0.155$, $p = 2.82 \times 10^{-6}$), biến mất ở EDM/Pop và đảo chiều hoàn toàn ở R&B (`Minor > Major`, $d = -0.131$, $p = 7.18 \times 10^{-6}$, nơi điệu Thứ kết hợp với tiết tấu nảy tạo cảm xúc tích cực và cuốn hút hơn).
* **Q4 — Thể loại chỉ một phần là thực thể âm học:** Chỉ với 12 đặc trưng âm học và chia train/test theo nghệ sĩ (không nghệ sĩ nào xuất hiện ở cả hai tập), `HistGradientBoosting` đạt Macro-F1 $0.521$ (baseline đa số $0.046$; Top-2 Accuracy $74.5\%$). Mô hình tuyến tính kém hơn khoảng $8$ điểm, còn tinh chỉnh chỉ thêm $+0.004$: trần hiệu năng nằm ở đặc trưng, không ở mô hình. `danceability`, `tempo`, `speechiness`, `energy` chiếm $63\%$ tầm quan trọng, trong khi `key`/`mode` gần như bằng $0$. Rock ($F1 = 0.658$) và EDM ($0.624$) dễ nhận diện, Pop khó nhất ($0.363$). Bất ngờ là bài hit (popularity $\ge 76$) khó phân loại nhất (accuracy $0.34$). Kết luận bền vững qua 5 seed ($0.528 \pm 0.019$).
* **Q3 — Pop là thể loại "không có vùng riêng" & cầu nối EDM-Pop:** Trong không gian 10 đặc trưng âm học chuẩn hóa, Rap trải rộng nhất (khoảng cách TB tới tâm $3.08$) và Pop hẹp nhất ($2.56$), nhưng khác biệt nhỏ ($arepsilon^2 = 0.041$) và hơn $93\%$ độ đa dạng nằm *trong* từng thể loại con. Mọi thể loại thuần khiết hơn ngẫu nhiên ($37.4\%$ so với $16.8\%$ hàng xóm cùng thể loại, permutation $p \le 0.005$); Rock (lift $	imes 3.1$) và EDM ($	imes 2.7$) thuần khiết nhất, **Pop kém thuần khiết nhất ở 8/8 kịch bản bền vững** (chỉ $26.5\%$ hàng xóm là Pop). Giao thoa mạnh nhất là `pop edm` ↔ `dance pop` (lift $1.70$, khoảng cách tâm $0.29$, $123$ bài dùng chung); `new jack swing` ↔ `southern hip hop` chỉ là giao thoa của thập niên 1990s (biến mất khi cố định 2010s).

---

## 📁 5. Cấu Trúc Thư Mục Dự Án (Repository Structure)

```text
doan/
├── .gitignore                          # Cấu hình bỏ qua file nhị phân, cache, dữ liệu lớn
├── environment.yml                     # Cấu hình môi trường Conda có khả năng tái lập
├── LLM_USAGE.md                        # Nhật ký sử dụng công cụ AI (theo chuẩn liêm chính)
├── README.md                           # Giới thiệu đồ án, thành viên, hướng dẫn chạy
├── data/
│   ├── raw/
│   │   ├── .gitkeep
│   │   └── spotify_songs.csv           # File dữ liệu gốc (~7.97MB)
│   └── processed/
│       └── .gitkeep                    # File dữ liệu sau khi làm sạch
├── docs/
│   └── DATASET_ORIGIN.md               # Tài liệu chi tiết từ tác giả TidyTuesday
├── notebooks/
│   ├── 01_collection_exploration.ipynb # Mục 1 (Thu thập) & Mục 2 (Khám phá dữ liệu)
│   ├── 02_analysis.ipynb               # Mục 3 & Mục 4 (Q1 & Q2 - Phân tích thống kê)
│   ├── 02_analysis_q3.ipynb            # Mục 3 & Mục 4 (Q3 - Đa dạng, thuần khiết & giao thoa thể loại)
│   ├── 02_analysis_q5_q6.ipynb         # Mục 3 & Mục 4 (Q5 & Q6 - Sức hút Crossover & Dịch chuyển giọng điệu)
│   └── 03_ml_question.ipynb            # Mục 3 & Mục 4 (Câu hỏi Machine Learning)
├── src/
│   ├── __init__.py
│   ├── data_loader.py                  # Module tự động tải và nạp dữ liệu an toàn
│   └── utils.py                        # Các hàm tiện ích dùng chung (vẽ biểu đồ, kiểm tra dòng)
└── tests/
    └── test_src.py                     # Kiểm thử đơn vị cho module src/data_loader.py và src/utils.py
```

---

## 🚀 6. Hướng Dẫn Cài Đặt Và Chạy (How to Reproduce)

### Bước 1: Khởi tạo môi trường Conda
Mở terminal (Anaconda Prompt hoặc Bash) tại thư mục dự án và chạy:
```bash
conda env create -f environment.yml
conda activate pds_spotify
```

### Bước 2: Tự động tải / kiểm tra dữ liệu
Dữ liệu gốc có thể được đặt tại `data/raw/spotify_songs.csv`. Nếu file chưa có sẵn, hàm `src.data_loader.load_spotify_data()` sẽ tự động tải trực tiếp từ GitHub repository chính thức của TidyTuesday.

### Bước 3: Chạy các Notebook theo thứ tự
1. `notebooks/01_collection_exploration.ipynb`: Đọc hiểu cấu trúc, xử lý giá trị khuyết, chuẩn hóa kiểu dữ liệu, kiểm tra IQR outliers và xuất dữ liệu sạch `data/processed/spotify_songs_cleaned.csv`.
2. `notebooks/02_analysis.ipynb`: Giải quyết các câu hỏi phân tích Q1–Q2 (xu hướng thời gian và kiểm định Top Hits).
3. `notebooks/02_analysis_q3.ipynb`: Giải quyết câu hỏi Q3 (đa dạng, thuần khiết âm học của 6 thể loại & giao thoa giữa 24 thể loại con).
4. `notebooks/02_analysis_q5_q6.ipynb`: Giải quyết câu hỏi phân tích chuyên sâu Q5–Q6 (giao thoa đa thể loại & sự dịch chuyển giọng điệu Trưởng/Thứ).
5. `notebooks/03_ml_question.ipynb`: Xây dựng pipeline máy học phân loại thể loại bài hát và phân tích độ quan trọng của đặc trưng.

### Bước 4: Chạy kiểm thử đơn vị (Unit Tests)
```bash
python -m unittest discover -s tests -v
```

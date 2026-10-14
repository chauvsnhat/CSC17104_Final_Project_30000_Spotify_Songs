# CSC17104 - Lập Trình Cho Khoa Học Dữ Liệu
## ĐỒ ÁN CUỐI KỲ: KHÁM PHÁ VÀ PHÂN TÍCH BỘ DỮ LIỆU SPOTIFY SONGS

> **Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM**  
> **Khoa Công nghệ Thông tin**  
> **Bộ môn Khoa học Dữ liệu**

---

## 👥 1. Thông Tin Nhóm & Phân Công Công Việc

* **Bảng phân công & Quản lý tiến độ (Trello / Google Sheets):** [Link bảng theo dõi công việc nhóm](https://docs.google.com/spreadsheets/d/your-tracking-link-here)

| STT | Họ và Tên | MSSV | Vai trò / Nhánh Git | Câu hỏi phụ trách | Tỷ lệ đóng góp |
|:---:|:---|:---:|:---:|:---|:---:|
| 1 | *[Họ tên thành viên 1]* | *[MSSV 1]* | Leader / `member-1` | Q1 & Q2 | 100% |
| 2 | *[Họ tên thành viên 2]* | *[MSSV 2]* | Member / `member-2` | Q3 & Q4 | 100% |
| 3 | *[Họ tên thành viên 3 (nếu có)]* | *[MSSV 3]* | Member / `member-3` | Q5 & Q6 | 100% |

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

1. **Câu hỏi 1 (Q1 - Phân tích xu hướng thời gian):** *Đặc trưng âm thanh (danceability, energy, acousticness, thời lượng) của các bài hát đã biến đổi như thế nào qua các thập kỷ (1960s – 2020s), và xu hướng này có nhất quán giữa các thể loại nhạc khác nhau không?* (Thỏa tiêu chí **D2, D3, D4**)
2. **Câu hỏi 2 (Q2 - Kiểm định thống kê):** *Các bài hát có độ phổ biến cao (Top Hits, Popularity $\ge 75$) có cấu trúc âm học (tempo, loudness, valence) khác biệt có ý nghĩa thống kê so với các bài hát ít phổ biến không? Kết luận có nhạy cảm với việc thay đổi ngưỡng lọc không?* (Thỏa tiêu chí **D3, D5, D6**)
3. **Câu hỏi 3 (Q3 - Phân tích đa biến & Tương quan thể loại):** *Mức độ đa dạng âm học và tính thuần khiết âm học giữa 6 thể loại nhạc lớn khác nhau ra sao, và những thể loại con nào có sự giao thoa phong cách mạnh nhất?* (Thỏa tiêu chí **D2, D3, D4**)
4. **Câu hỏi 4 (Q4 - Machine Learning):** *Dựa hoàn toàn vào các đặc trưng âm học sẵn có khi sản xuất bài hát (loại trừ metadata tránh rò rỉ dữ liệu), liệu mô hình học máy có thể dự đoán chính xác Thể loại chính (`playlist_genre`) của bài hát không? Mô hình nào hoạt động tốt nhất và đặc trưng nào đóng vai trò quyết định?* (Thỏa tiêu chí **ML Pipeline, Baseline, Tuning, Error Analysis, Model Interpretation**)

---

## 💡 4. Tóm Tắt Phát Hiện Chính (Key Findings)

*(Sẽ được cập nhật chi tiết sau khi hoàn thành phân tích ở Mục 4)*
* **Xu hướng bài hát ngắn dần:** Thời lượng trung bình của bài hát giảm rõ rệt trong kỷ nguyên streaming để tối ưu hóa lượt nghe lặp lại.
* **Âm thanh điện tử và năng lượng cao:** Các bài hát thập niên 2010s - 2020s có năng lượng và âm lượng cao hơn hẳn so với thập niên 1960s - 1970s.
* **Đặc trưng phân loại thể loại:** Năng lượng (`energy`), tính acoustic (`acousticness`) và độ nói (`speechiness`) là các yếu tố quan trọng nhất để phân biệt giữa EDM, Rock, R&B và Rap.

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
│   ├── 02_analysis.ipynb               # Mục 3 & Mục 4 (Các câu hỏi phân tích thống kê)
│   └── 03_ml_question.ipynb            # Mục 3 & Mục 4 (Câu hỏi Machine Learning)
└── src/
    ├── __init__.py
    ├── data_loader.py                  # Module tự động tải và nạp dữ liệu an toàn
    └── utils.py                        # Các hàm tiện ích dùng chung (vẽ biểu đồ, kiểm tra dòng)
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
1. `notebooks/01_collection_exploration.ipynb`: Đọc hiểu cấu trúc, xử lý giá trị khuyết, chuẩn hóa kiểu dữ liệu và trực quan hóa phân phối biến.
2. `notebooks/02_analysis.ipynb`: Giải quyết các câu hỏi phân tích, xu hướng thời gian và kiểm định giả thuyết.
3. `notebooks/03_ml_question.ipynb`: Xây dựng pipeline máy học phân loại thể loại bài hát và phân tích độ quan trọng của đặc trưng.

# W4GZ — Bạn giỏi tiếng Việt đến đâu?

Quiz 20 câu về chính tả, từ Hán Việt và nghĩa của từ, thuộc Writing for gen Z (W4GZ).

- `index.html` — giao diện và cách chạy quiz (mở thẳng trong trình duyệt là chạy).
- `questions.js` — toàn bộ câu hỏi, đáp án, giải thích và các mức kết quả. Muốn sửa nội dung thì chỉ cần sửa file này.

## Nguồn

Đáp án dựa trên **Từ điển tiếng Việt** (Hoàng Phê chủ biên, Viện Ngôn ngữ học). Những cặp từ chưa thống nhất giữa các từ điển (ví dụ *tham quan/thăm quan*, *khuyến mãi/khuyến mại*, *đường sá/đường xá*) được cố ý để ngoài quiz.

Các câu được chọn theo những nhóm lỗi mà nghiên cứu về chính tả tiếng Việt thường ghi nhận: lẫn âm đầu do phương ngữ (s/x, tr/ch, d/gi/r), lẫn âm cuối (n/ng, p/t) và hiểu sai yếu tố Hán Việt.

## Bài kiểm tra Đọc & Nghe C2 (`c2/`)

68 câu trắc nghiệm mức tương đương C2: 52 câu Đọc (đọc hiểu, từ vựng, ngữ pháp, dạng bài đọc, ngữ dụng) và 16 câu Nghe, mỗi câu ứng với một năng lực. Phần Nghe đang được ẩn (`hideListening: true` trong `c2/questions.js`); âm thanh tiếng Việt tạm thời nằm trong `c2/audio/` (giọng đọc máy, có thể thay bằng ghi âm người thật cùng tên file). Kết quả cho điểm tổng, điểm Đọc/Nghe riêng và điểm theo từng nhóm.

- `c2/index.html` — giao diện
- `c2/questions.js` — câu hỏi; `options[0]` luôn là đáp án đúng (giao diện tự xáo thứ tự)

### Văn bản gốc

Bài đọc chính và các đoạn trích trong phần Dạng bài đọc lấy nguyên văn từ tác phẩm đã hết bản quyền của Phan Kế Bính (1875–1921), theo Wikisource tiếng Việt:

- *Việt-Hán văn-khảo* (1918), Tiết thứ I “Luận về nguyên-lý văn-chương” — https://vi.wikisource.org/wiki/Việt_Hán_văn_khảo/I
- *Việt Nam phong tục* (1915), chương Ăn trầu và bài Tựa — https://vi.wikisource.org/wiki/Việt_Nam_phong_tục

Giữ nguyên chính tả gốc; chỗ lược bỏ được đánh dấu (…) hoặc […].

### Chế độ làm bài

- **Thi:** không hiện đáp án trong lúc làm; nộp bài xong xem lại từng câu (lựa chọn, đáp án đúng, giải thích).
- **Luyện tập:** chọn xong là hiện ngay đáp án và giải thích.

Câu hỏi Đọc được sinh từ `c2/build_reading.py` (chạy `python3 c2/build_reading.py c2/questions.js`); có thể sửa thẳng `c2/questions.js` nếu không dùng script.

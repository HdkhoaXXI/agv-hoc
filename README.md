# AGV học – ôn – kiểm · Learn, review, test

[![Làm bài ngay / Start now](nut-lam-bai.svg)](https://hdkhoaxxi.github.io/agv-hoc/)

**https://hdkhoaxxi.github.io/agv-hoc/**

Bấm nút là làm được ngay trên điện thoại hoặc máy tính, không cần đăng nhập.
*Tap the button to start on a phone or computer. No sign-in needed.*

| Phần / Section | Nội dung | What you do |
|---|---|---|
| Học / Learn | 12 bài về hệ thống xe, 2 bài lý thuyết thêm (Kalman, LQR) | 12 lessons on the robot, 2 extra theory lessons (Kalman, LQR) |
| Ôn / Review | Thẻ ôn, hỏi đáp báo cáo, lưu đồ | Flashcards, report Q&A, flowcharts |
| Kiểm / Test | Trắc nghiệm và tự luận; chế độ Hội đồng: 5 câu, mỗi câu 90 giây | Multiple-choice and written questions; mock defense: 5 questions, 90 seconds each |

Câu nào cũng có **căn cứ**: đoạn trích hoặc công thức trong báo cáo, bấm số trang là mở đúng chỗ đó. Báo cáo không có thì ghi rõ "Ngoài báo cáo" kèm công thức.
*Every question shows its **evidence**: a quote or formula from the report; tap the page number to jump to it. Anything not in the report is labelled as such, with the formula.*

Sửa câu hỏi: ghi căn cứ vào `kiem/can_cu.txt`, chạy `python kiem/dung.py bao_cao.pdf` rồi `node kiem/kiem.js`. Còn lỗi thì không đẩy.
*Editing questions: add evidence to `kiem/can_cu.txt`, run the two commands above, and push only when they report no errors.*

## Chọn người, đồng bộ, chấm chéo · Profile, sync, cross-marking

1. Vào trang thì chọn tên và xác nhận một lần. · *Pick your name once when the page opens.*
2. Máy đã nối với Pi của nhóm (mạng riêng): tiến độ tự đồng bộ theo tên, nộp bài xong thì ba mô hình Claude chấm riêng từng câu tự luận rồi lấy điểm giữa. · *On devices linked to the team's Pi (private network), progress syncs by name, and three Claude models mark each written answer independently; the median counts.*
3. Máy chưa nối Pi vẫn học được: điểm tự luận là điểm tạm, và có thể bấm **Nộp vào GitHub** để được chấm sau. · *Without the Pi, written answers get a provisional score; tap **Nộp vào GitHub** to submit for marking.*

Tiến độ nằm ở nhánh [`tien-do`](https://github.com/HdkhoaXXI/agv-hoc/tree/tien-do), ai cũng xem được. · *Progress is stored on the public `tien-do` branch.*

## Bài làm · Submissions

[**Mở thư mục `bai-lam` / Open the submissions folder**](bai-lam)

Mỗi bài là một file. Dòng đầu tiên và tên file chỉ có hai trạng thái:
*Each submission is one file. Its first line and file name show one of two states:*

| Trạng thái / State | Dòng đầu / First line | Tên file / File name |
|---|---|---|
| Chưa chấm / Not graded | `# 🔴 CHƯA CHẤM` | `..._CHUA-CHAM.md` |
| Số điểm / Score | `# 🟢 8,5/10 ĐIỂM` | `..._8.5-DIEM.md` |

Cách chấm: [CHAM_DIEM.md](CHAM_DIEM.md) · *Marking scheme: [CHAM_DIEM.md](CHAM_DIEM.md)*

## Liên quan · Related

- [Bản đồ tàu điện của hệ thống AGV / Metro map of the AGV system](https://hdkhoaxxi.github.io/agv-apriltag-robot/)
- [Mã nguồn robot / Robot source code](https://github.com/HdkhoaXXI/agv-apriltag-robot)

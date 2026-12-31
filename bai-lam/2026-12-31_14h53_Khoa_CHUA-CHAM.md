# 🔴 CHƯA CHẤM

- Người làm: Khoa
- Nộp: 2026-12-31 14h53
- Trắc nghiệm máy chấm: 9/11 câu đúng
- Tự luận chờ chấm: 9 câu

## Tự luận

### Câu 2

**Hỏi:** Ô đỏ là vật cản. Đường ngắn nhất từ xe tới đích dài mấy bước (mỗi bước một ô, không đi chéo)?

**Trả lời:** 7 bước

### Câu 4

**Hỏi:** Odometry nói góc 30°, POSE nói 22°. Vị trí khớp, xe đứng yên đã lâu và trước đó đã nhận POSE rồi. Góc mới là bao nhiêu độ?

**Trả lời:** 26 °

### Câu 6

**Hỏi:** Camera đang ở (−55; −1425) mm, xe hướng 90°. Tọa độ x của tâm xe là bao nhiêu mm?

**Trả lời:** 1568 mm

### Câu 9 (b151)

**Hỏi:** Thuật toán tìm thẻ AprilTag trong ảnh bằng cách nào?

**Trả lời:** agv-loc dò 2 ảnh mỗi giây, qua ba giai đoạn: lọc từng thẻ, tính và kiểm tư thế xe, gửi POSE. Xe đang chạy thì tạm ngưng dò.

### Câu 11

**Hỏi:** Odometry nói góc −135°, POSE nói −144°. Vị trí khớp, xe đứng yên đã lâu và trước đó đã nhận POSE rồi. Góc mới là bao nhiêu độ?

**Trả lời:** -137,3 °

### Câu 14 (b102)

**Hỏi:** Thẻ dán lệch so với bảng tọa độ thì Kalman có tự sửa được không?

**Trả lời:** kalman không lọc được sai số do ảnh lệch khi dán hoặc lệch do vị trí

### Câu 15

**Hỏi:** Xe đặt tốc độ 170 mm/s, vừa bị chốt ToF. Vật phải cách cảm biến ít nhất bao nhiêu mm thì chốt mới nhả?

**Trả lời:** 245,5 mm

### Câu 18

**Hỏi:** Tâm xe đang RUN cách tường 370 mm. Điều gì đúng? Trả lời và giải thích vì sao.

**Trả lời:** xe chạy và quay được

### Câu 19

**Hỏi:** Tại các ô kỳ vọng, mỗi lần chờ đủ 2 s, lần lượt: không có POSE, không có POSE. Bây giờ xe thế nào? Trả lời và giải thích vì sao.

**Trả lời:** PAUSE NOFIX

## Trắc nghiệm sai

- POSE lệch 340 mm và 5° so với odometry. Xe đang ở trạng thái RUN nhưng đủ chậm để qua cửa đứng yên. Trước đó xe đã từng nhận POSE, chưa có POSE nào đang chờ. Kết quả? → HOLD, chờ POSE thứ hai (học: bài 5, mục 4.2.3, Bảng C.4, Hình 4.6)
- Sai số tới mốc này là bao nhiêu mm? → 31,9 mm (học: bài 11, mục 5.1.1)

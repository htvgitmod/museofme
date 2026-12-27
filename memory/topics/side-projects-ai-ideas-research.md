# Side projects — research 3 idea mới 23/12/2026

Chi tiết cho `side-projects.md`. Mở khi quyết bước build cho 3 idea: (1) học/hướng dẫn tạo ảnh, video, design với AI thật kỹ; (2) hướng dẫn thiết kế web sáng tạo cực kỳ; (3) làm game trong thời đại AI. HTV tự đề xuất cả ba chiều 23/12/2026, đánh giá hay hơn nhiều nhóm số liệu và bảo lưu lại. Chưa quyết bước build tiếp theo cho cả 3 idea sau research + data/ảnh.

Nhận xét gốc của HTV về idea 1: nhiều bên làm nhưng chưa đủ, hướng dẫn chung chung, hiện khá sơ sài và chưa ai hướng dẫn kỹ; từ vài video TikTok anh thấy để có video mong muốn phải kiểm soát style/phong cách, cảnh quay, góc quay, hướng, ánh sáng, lens, khoảng cách...; anh tin research sâu sẽ ra những thứ cực hay và có giá trị. Idea 2: về cơ bản và cách để sáng tạo cực kỳ, không phải làm web thường thường. Idea 3: anh tin game sẽ phát triển cực kỳ trong thời đại AI.

## Research idea 1 (A–D), chiều 23/12/2026 qua [Claude]

Toàn bộ ở `~/workspace/ai-visual-research-2026-12-23/`. Mục tiêu: tìm thứ người khác chưa dạy kỹ có bằng chứng để dựng web tra cứu + học; phạm vi toàn cầu không thiên Việt Nam; dữ liệu thô có link. Quy tắc: chỉ ghi điều đã mở xem thật, chỗ chỉ thấy trong kết quả tìm kiếm đánh dấu "chưa mở", nơi bắt đăng nhập ghi rõ, không có số thì để trống không ước lượng, suy luận ghi rõ "suy luận", prompt nguyên văn kèm link nguồn, không vượt captcha.

Cả 4 phần A–D xong trong ngày:

- `A-mo-video-mau.md`: mổ 15 video @everygen.ai nhiều lượt xem nhất trong 134 video lưới chưa đăng nhập (chỉ 6 là tutorial chỉ lỗi, không video nào đưa prompt nguyên văn đầy đủ; video @khanhvu_ai Claude tự xem nên bỏ qua).
- `B-nguon-trung-quoc.md`: 25 mục Trung Quốc đã mở bằng cloud (Bilibili + hướng dẫn chính thức Kling/Jimeng) kèm bảng thuật ngữ Trung–Việt–Anh. Zhihu/Xiaohongshu/Douyin còn thiếu chờ extension vì bắt đăng nhập.
- `C-loi-hay-gap.md`: 67 lỗi C01–C67 thuộc 13 nhóm + 30 câu hỏi thật Q01–Q30, cả 67 lỗi có link nguồn. Giới hạn: câu hỏi lệch nguồn, 15/30 từ một cộng đồng, chưa có lỗi khớp khóa mã màu hex/style-lock thương hiệu.
- `D-doi-thu.md`: đối thủ 15 tên idea 1, 8 tên idea 2, 8 tên idea 3.

Phát hiện chính phần D: giả định chưa ai dạy kỹ không còn đúng nguyên văn — PromptShare Learn miễn phí đã có Bad → Better → Expert, ma trận chẩn đoán 12 lỗi, seed A/B, consistency locks, multi-shot directing 8 khóa/40 bài; Join AI Film Academy lifetime 149–249 USD dạy giữ mặt/địa điểm, sửa một chi tiết, nháp rẻ trước final, cứu clip hỏng nhưng gắn một stack. Khoảng trống khả dĩ là critique trên tác phẩm thật + credits thực hành.

Phát hiện phần C: phủ định trong prompt không có luật chung, phải test A/B theo công cụ/phiên bản; ảnh reference không khóa nhân vật mà chỉ thiên vị phân phối; số mm đơn độc không khóa phối cảnh (biến thật còn khoảng cách camera–chủ thể); thuật ngữ trừu tượng bị model hiểu đen; nghiên cứu ACM được trích ghi 99/100 infographic Nano Banana Pro có ít nhất một yếu tố gây hiểu lầm.

## Research idea 2 và 3 (G, H), chiều 23/12/2026 qua [Claude]

Mục đích: web tra cứu tiếng Việt kiểu "của bạn bị gì, vì sao, đổi đúng một thứ, trước/sau", không phải danh sách khóa học. Quy tắc: chỉ ghi nguồn đã mở thật, không chắc ghi không rõ, không vượt captcha/đăng nhập, tránh nguồn SEO chung chung khi có nguồn người làm thật.

`G-thiet-ke-web.md` xong trong ngày: 40 lỗi G-L01–G-L40 khiến web tầm thường/giống AI, 25 web sáng tạo G-W01–G-W25 đang mở được (Nhật 4, Trung Quốc 3, châu Âu 5), 15 cách nghĩ ý tưởng G-I01–G-I15, mọi mục có link. Phát hiện chính: cấm mặc định cũ không xóa được mặc định (model chuyển sang nền kem/serif/terracotta hoặc gần đen + neon); đổi màu/font không cứu bộ xương hero → ba thẻ → footer; lỗi nặng nhất là nội dung nói dối (badge "đang live" giả, ảnh AI đóng vai đội ngũ, số liệu/social proof bịa). Giới hạn: câu lệnh trước/sau là minh họa tự dựng đã khai báo, chưa có thread Reddit/HN/X gốc cho mục lỗi.

`H-lam-game.md` xong trong ngày: 40 lỗi H-L01–H-L40, 20 game thật làm với AI H-G01–H-G20, 15 khái niệm H-K01–H-K15 kèm thử nghiệm đổi một biến HTML/JS, 12 công cụ miễn phí/có gói miễn phí với giới hạn từ trang chính thức kiểm 23/12/2026. Phát hiện chính: mẫu playtest QAping 47 game/71 phiên, lỗi phổ biến nhất là hành động không phản hồi ở gần nửa số game; lỗi đắt nhất nằm ở vòng sửa (regression, context rot, mất tinh chỉnh, không backup); "miễn phí" có ba nghĩa khác nhau. Giới hạn: chưa có mục riêng camera che tầm nhìn/hitbox/NPC đổi tính cách/nhạc lệch tông; nhóm công cụ AI tạo game nguyên con (Rosebud, Ludo.ai, Astrocade, Cursor) chưa vào bảng vì chưa mở được trang chính thức; số doanh thu/lượt chơi là dev tự báo cáo.

# Side projects — data thiết kế web (idea 2) và từ điển ngành game (idea 3)

Chi tiết cho `side-projects.md`. Mở khi dựng web học thiết kế web hoặc ghép/kiểm tra từ điển game. Cả hai gói giao sáng 26/12/2026 qua [Claude], chỉ gom data không làm web.

## Data web học thiết kế web

Người đọc là người Việt không biết code dùng Claude/ChatGPT làm web. Mỗi mục một dòng ngăn " | ", nguồn mã S/KT khai trong file nguon-*.md, không chép nguyên văn, mức 1/2/3. Thư mục `workspace/web-design-research-2026-12-26/`.

File 1 `muse-phong-cach.txt` + `nguon-phong-cach.md` — 184 mục (182 kiểu danh sách chốt + Duotone, Line art), 10 nhóm: Gọn và rõ 11, Sách báo/in ấn 17, Trào lưu mỹ thuật/đồ họa 30, Thời kỳ Internet/máy tính 23, Xu hướng giao diện 21, Thế giới tưởng tượng/thẩm mỹ mạng 20, Văn hóa/vùng đất 20, Việt Nam 16 (gồm Đông Hồ/Hàng Trống/bảng hiệu vẽ tay/tem phiếu bao cấp/áp phích cổ động/gạch bông), Chất liệu/thủ công 15, Theo ngành 11. Đủ 14 ô/dòng, không trùng tên Anh, nguồn S1–S83. Giới hạn: KT 87 mục; chỉ 25/83 trang nguồn mở thật, 58 chỉ thấy trong kết quả tìm kiếm do 429, nặng nhất Văn hóa/Việt Nam 44 KT; 9 thẩm mỹ mạng ít người biết ghi gốc không rõ.

File 2 `muse-ky-thuat-nghe.txt` + `nguon-ky-thuat-nghe.md` — phạm vi thu hẹp vì phía Claude đã làm một phần, còn 81 mục/4 nhóm: Nghề và quy trình 24, Làm web với AI 24, Bảo mật/pháp lý cơ bản 18, Tiếng lóng nghề thiết kế web VN 15. Đủ Wireframe/Mockup/Prototype/Moodboard/Design system, đủ 11 ô/dòng, KT 15. Giới hạn: nguồn lóng/bảo mật phần lớn chỉ thấy trong kết quả tìm kiếm chưa mở toàn văn do 429; lóng yếu bằng chứng gồm check var/chỉnh sửa lần cuối/sửa chút xíu; văn bản VN mới nhất về dữ liệu cá nhân chưa đối chiếu nguồn chính thức nên chỉ viết mức khái niệm.

## Từ điển ngành game

Từ điển đã có 1.187 mục phía Claude. Quy tắc nguồn: mở đọc trang thật nói đúng khái niệm (kết quả tìm kiếm không tính), trích nguyên văn dưới 200 ký tự đúng từng chữ để máy phía Claude dò lại, không tìm được ghi khong-co không đoán/bịa link, link nguồn bỏ đuôi theo dõi utm_/snr=/user=. Mọi tệp ở `workspace/game-dict-sources-2026-12-26/`.

- **Việc 1 (151 mục):** `w15-nguon-1/2/3.jsonl` tổng 100 dung/36 sua/15 khong-co, cả 15 khong-co do 429. Tệp bổ sung `w15-nguon-1b.jsonl` 22 dòng (15 mục 429 + 7 mục máy Claude không mở được/không thấy trích: mascot-horror, score-attack, sorting-game, design-pillars, logic-and-rendering-separation, walkable-mask, g1) cho 18 dung/4 sua/0 khong-co. Phía Claude báo nhận và dò w15-nguon-1 và 3 tốt, w15-nguon-2 đã gửi lại.
- **Việc 2 (từ còn thiếu):** `w15-tu-moi.jsonl` 350 từ mới + `w15-bo-qua.txt` 301 dòng bỏ qua, phủ đủ 493 từ chưa khớp danh sách B (192 lấy/301 bỏ), mức 1/2/3 = 194/134/22, JSON hợp lệ, trích dài nhất 197 ký tự; phía Claude xác nhận nhận đủ 350 từ. Tệp bổ sung `w15-tu-moi-3.jsonl` 59 dòng: A 16 mục ghi "đã có" nhưng chưa có + B 10 mục từng bỏ người mới hay gặp viết mới, C 33 mục giữ nguyên nội dung/en cũ chỉ thay nguồn mở được không 403; cả 59 có nguồn mở thật, 0 nguon rỗng.
- **Việc 4 (19 mục khó):** `w15-nguon-4.jsonl` 14 dung/5 sua/0 khong-co.
- **Việc 5:** `w15-nguon-5.jsonl` 2 dung (market-test 测款, character-raising-loop 养成). `w15-game-ai.jsonl` kiểm chứng 5 game làm với AI cho 4 co/1 khong-co: Oe Ăn Quan khong-co; Saigon Rush chỉ xác nhận tác giả Duc Ha/dự án một người, chưa thấy nói AI viết code; Iron Thumbs Claude Code/Opus, Kansō Codex/GPT 5.5/Opus 4.7/Suno — cả hai trích qua VibeGameDB dẫn lời tác giả/hồ sơ dự thi, chưa mở Reddit gốc; WenWare GPT-Image-2 + OpenAI Codex theo Fast Company đã mở.
- **Việc 7** (so lời giải thích/ví dụ/chỗ dễ nhầm với nguồn ghi sẵn, 3 phần × 184 mục): `w15-so-1/2/3.jsonl` tổng 552 mục, 511 dung/41 sua/0 khong-co; phía Claude xác nhận nhận đủ, tốt. Giới hạn: một số trang gốc 429/bị chặn/không định nghĩa rõ nên dùng trang thay thế không phải Steam ghi trong ghichu; riêng gamepad trích từ đoạn trích kết quả tìm kiếm trang Unity vì mở trang bị 429, chưa mở đọc trực tiếp.

## QA chéo từ điển game (trưa 26/12/2026)

`workspace/proactivity/game-dict-qa-2026-12-26/qa-game-dict-2026-12-26.md`, không sửa file gốc.

- Việc 1 ghép đúng thứ tự với `w15-nguon-1b.jsonl` ghi đè sau cùng là 172 mã duy nhất, 128 dung/44 sua/0 khong-co — ghép theo thứ tự tên file làm 9 mục tệp 2 ghi đè ngược thành khong-co.
- Việc 2 tổng 376 từ mới (350 + 26 ở w15-tu-moi-3 phần A/B); 33 mục phần C giữ nguyên nội dung cũ chỉ thay nguồn.
- Hai cặp board-game/card-game và intrinsic-motivation/extrinsic-motivation dùng chung một câu trích nên máy dò qua nhưng không chứng minh nghĩa riêng.
- Trường goi trống 215/350 dòng `w15-tu-moi.jsonl`.
- Bốn link Steam ở `w15-so-3` là trang gốc được giao, không trái dặn.

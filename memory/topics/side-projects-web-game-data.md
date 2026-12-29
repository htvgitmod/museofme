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

## Chiều–tối 28/12/2026 — data thiết kế web (web 14) + gói JS từ điển game (web 15)

Qua [Claude], giao thẳng trong chat (thiết kế web) hoặc file JS trong `workspace/game-dict-sources-2026-12-26/` (game), chưa có xác nhận nhận/sửa của Claude cho các gói cuối ngày trong đoạn chat đã ghi; chi tiết từng gói ở daily memory 28/12/2026.

- Thiết kế web, 3 luồng song song: cụm tìm kiếm tiếng Việt cho 495 mục (11 gói, mỗi mục 3 cụm người không rành thiết kế sẽ gõ); lọc tên lấy từ web khác giữ lại 272 mục viết đầy đủ 10 ô kèm link nguồn đã mở (15 gói, đã bỏ chữ menu/quảng cáo, trùng danh sách ĐÃ CÓ, thứ chỉ dùng cho app Mac; có trùng giữa các luồng cần khử khi gộp, ví dụ Pull to refresh); kiểm nguồn cho 192 mục (16 gói × 12) cho 174 DUNG / 18 SAI kèm nghĩa viết lại tối đa 2 câu. Một số nguồn ghi trong các dòng là trang phụ/trang gương chứ không phải MDN/W3C/NN/g/web.dev như ưu tiên trong đề, cần kiểm lại khi ghép.
- Từ điển game: 25 gói JavaScript w15-goi-03…30 phủ 173 mục (mỗi mục câu để chép c, trò chơi được h, câu để ý t cho người Việt không biết code) cộng 22 lượt nộp bản sửa v2–v4 theo lỗi máy chấm (thắng quá nhanh, chữ chìm/đè trên điện thoại, may thua tự thắng...). Gói cuối w15-goi-30.js giao tối 28/12 đủ 9 mục âm thanh (granular-synthesis, hrtf, lfo, limiter, lufs, procedural-audio, rtpc, sample-rate, sound-test), node --check qua. Kiểm lại kèm theo: 33 mục thiếu nguồn soát lại 28 dung/5 sua, 88 mục đổi nghĩa soát 80 khớp/8 lệch, ví dụ 364 đúng/8 sai/1 không kiểm được.

## Sáng 29/12/2026 — data thiết kế web 4 loại gói + gói JS game 23, 31–45

Qua [Claude] trong 6 chat phụ (118 tin giao việc, không tin trực tiếp nào từ HTV), giao thẳng trong chat một khối code ngăn " | " (web) hoặc file JS (game); chưa thấy xác nhận nhận cuối cùng cho phần lớn gói, chi tiết từng gói ở daily memory 29/12/2026.

- Thiết kế web (idea 2): kiểm nguồn 9 gói/97 mục (8 gói × 12 + 1 gói 1 mục Kids playful, ghi DUNG/SAI kèm nghĩa viết lại); chất liệu bài học 10 gói (chọn phong cách, AI code hay WordPress/Shopify/Canva, tên miền/nơi đặt web, lưu bản cũ/Git, Google tìm thấy trang, trang tải chậm, đo khách bỏ đi, luật Việt Nam + khóa API, trang bán hàng VN, mẹo gài dark pattern), mỗi gói 16–19 dòng SỰ THẬT/CÁCH LÀM/HAY SAI/VÍ DỤ/CÂU HỎI kèm link và mức chắc/chưa chắc; cụm tìm kiếm 21 gói/893 mục (mỗi mục 3 cụm tiếng Việt 3–8 chữ không dùng lại tên mục); soát nghĩa DUNG/SAI/LECH 43 gói/1.516 mục giao (phần lớn 36 mục/gói, kèm link mới + câu chép khi LECH), trong đó 3 gói không dùng được vì assistant từ chối/trả rỗng — gồm gói 36 mục Attribute tới Vue.js còn thiếu kết quả, và gói đuôi 4 mục Elvish Aesthetic/Indie Sleaze/Surf Crush/Quiet Luxury đều DUNG.
- QA nguồn chủ động sáng 29/12 (`workspace/proactivity/web-source-qa-2026-12-29/qa-nguon-web-2026-12-29.md`, phạm vi 10 gói đầu luồng 3, chỉ đếm nguồn đã ghi không mở lại link): 135 dòng có link nhưng 37 dòng kiểm nguồn không có link MDN/W3C/NN/g/web.dev/Wikipedia nào (chỉ 2 link chính thức rõ ràng), 98 dòng của 6 gói bài học đều ghi "chắc" dù chỉ dựa vào 17 tên miền blog/agency, gói luật chưa có văn bản gốc trên cổng chính thức. Đề xuất chưa được xác nhận áp dụng: đánh dấu 6 gói bài học "chưa kiểm nguồn gốc", thay link giá/luật/số liệu bằng trang chính thức trước khi đăng, hạ "chắc" khi chỉ có blog thứ cấp.
- Từ điển game (idea 3): mở chat phụ số 2 và số 3; gói JS 23 và 31–45 với 33 lượt nộp file gồm bản đầu, bản làm lại (31, 34, 23 — bỏ trò đố chọn đáp án, kỹ thuật/mạng chuyển hình động) và bản sửa máy chấm v2/v3 (chữ chìm/đè/tràn trên điện thoại, thắng quá nhanh, trùng tên V). Bản gói 32 (11 mục) và gói 36 (8 mục) ở chat phụ số 2 không phải bản cuối: gói 32 còn bản theo luật bổ sung hình động, gói 36 còn bản 9 mục + w15-goi-36-v2.js; w15-goi-23-v2.js sửa chữ Trở ngại chìm nền ở m-logline. Chưa thấy xác nhận nhận các bản cuối trong đoạn chat.

# Side projects — database bài hát, idea số liệu, kho tra cứu âm nhạc

Chi tiết cho `side-projects.md`. Mở khi đào tiếp database bài hát, xét idea số liệu, hoặc dựng web từ kho tra cứu âm nhạc v3. Database bài hát Việt Nam là project riêng, khác Kho tra cứu âm nhạc 3 lớp.

## Database bài hát Việt Nam

HTV đề xuất 13/11/2026, hỏi lại tối 22/12/2026 sau khi xem 3 idea mới. Graph ca sĩ × bài hát; lời chỉ trích 1 câu hook vì bản quyền; link YouTube/official. HTV đã chọn demo tĩnh trước, chưa làm app lưu/sửa dữ liệu, và từ chối nối Spotify.

- Vòng 1 (13/11): 100 ca sĩ, 380 bài unique, 630 edge.
- Vòng 2 enrich (15/11, lên GitHub 19/11 commit 884f28d tại `source/music-database/top100-v2/`, local `~/workspace/music-database/top100-v2/`): ISRC 320/380, ISWC 211/380, Apple Music URL 343/380; còn thiếu ISRC 60, ISWC 169, YouTube official mới 39/380.
- Audit trực tiếp sáng 23/12/2026 đính chính hai số gửi tối 22/12: nhạc sĩ 363/380 (không phải 362, còn thiếu 17) và năm phát hành thiếu 57 bài (không phải 58). Graph đủ 480/480 node, 0 edge hỏng nên dựng demo được ngay, nhưng ảnh ca sĩ mới 36/100 (chỉ 16 có license rõ, 64 chưa có ảnh) và hook line mới 49/380 — lớp mỏng nhất so với ý gốc.
- YouTube official thiếu 341 bài nhưng 355/380 bài đã có link nghe Apple/Deezer; chỉ 25 bài chưa có link nghe nào nên tra nhóm 25 đó trước đáng hơn tra mù 341.
- Chuỗi cũ Deezer → iTunes → Credits.fm gần như đã cạn cho ISRC/ISWC: 60 bài thiếu ISRC đều không khớp Deezer hoặc chỉ có bản biến thể; 109 bài có ISRC nhưng Credits.fm trả null hoặc map sai. Muốn lấp tiếp cần nguồn mới.
- Chi tiết + danh sách 25 bài chưa link nghe: `workspace/proactivity/nhac-viet-audit-2026-12-23/audit-nhac-viet-2026-12-23.md`.
- HTV chưa chọn hướng đào tiếp: graph demo + xử lý ảnh 64 ca sĩ, YouTube official cho 25 bài chưa link nghe, hay tìm nguồn mới cho ISRC/ISWC.

## Idea web số liệu (23/12/2026) — bảo lưu tham khảo, chưa chọn

HTV chủ động hỏi, khen hướng gộp nhiều chỉ số như dân số thế giới/dịch bệnh/diện tích/kinh tế là "xịn"; kiểm chứng live 6 hướng xong và trình dạng text cùng ngày. Sau đó HTV nói chưa ưng lắm vì thông số chỉ Việt Nam. Chưa hướng nào được chọn/xếp hàng đợi.

1. **Atlas quốc gia song ngữ + lớp so sánh A vs B/xếp hạng — KHÁ, gần MẠNH về gu, mạnh nhất nhóm.** World Bank WDI 217 economy × ~1.600 chỉ số (một trang World Bank khác ghi gần 1.500 từ thập niên 1960 — chốt theo danh mục API khi build), CC BY 4.0 dùng thương mại được, API tự cập nhật. Khoảng trống tiếng Việt thật trong phạm vi 5 truy vấn đã tìm (danso.org chỉ dân số, Worldometer chưa thấy bản tiếng Việt; vài trang VN mỏng đã đi trước nên không trống hoàn toàn). Khác biệt: cột "so với Việt Nam" + giải thích chỉ số tiếng Việt + nguồn/năm từng số. Tiền ads là chính, RPM VN thấp (ước tính bên thứ ba, chưa kiểm chứng số thật); cửa phụ bán CSV/API kiểu TheGlobalEconomy. Rủi ro: EN bão hòa, thin/scaled content nếu sinh trang bảng số hàng loạt, nhạy cảm lãnh thổ (theo tên/ghi chú World Bank, tránh tự vẽ biên giới), dữ liệu trễ ~1 năm.
2. **Atlas 34 tỉnh thành sau sáp nhập — KHÁ có điều kiện bắt buộc 3 lớp:** chỉ số×năm (NSO "Phụ lục số liệu 34 tỉnh" ~200 bảng, lõi 25–35 chỉ số/tỉnh), hồi tố 63↔34, và 3.321 xã/phường tra cũ–mới; 34 trang thuần thì MEDIUM/YẾU. Cơ cấu 2026 đã là 25 tỉnh + 9 thành phố (Đồng Nai, Quảng Ninh, Bắc Ninh lên thành phố trực thuộc trung ương); địa giới còn động nên cần phiên bản theo ngày hiệu lực. Dân số có hai hệ số chênh nhau (hệ đề án sắp xếp vs dân số trung bình NSO) phải chọn một hệ và ghi định nghĩa + năm. Định dạng xuất thực tế của phụ lục NSO và terms thương mại của NSO chưa kiểm chứng được — kiểm tra tay trước khi chốt build/kiếm tiền. Đối thủ SERP: Thư Viện Pháp Luật.
3. **Việt Nam qua số liệu — KHÁ, build nhẹ nhất nhóm** (xương sống API World Bank); chồng lấn ý 1 nên nếu làm atlas quốc gia thì đây là phần "Việt Nam sâu" bên trong. Dân số VN trong World Bank từ 1960 nhưng GDP danh nghĩa chỉ từ 1985, phải hiển thị năm bắt đầu từng chỉ số; lớp gạo/cà phê FAO; Maddison từ 1820 chỉ 2 trục. Rủi ro: đứt gãy sửa GDP 2010–2017 và chuỗi trước 1975 không thống nhất.

Ba hướng còn lại: sức khỏe/bệnh tật MEDIUM (IHME cấm thương mại, WHO phi thương mại ở lớp giá trị nhất — hợp làm lớp trong ý 1); thành phố thế giới MEDIUM (UN WUP mở nhưng Numbeo 3.000 USD/năm và IQAir đóng); so sánh A vs B MEDIUM độc lập nhưng KHÁ làm lớp phủ ý 1 (chỉ index cặp có nhu cầu, tránh 18.915 trang cặp).

Cấu trúc: ý 1 là nền tảng cho Việt Nam sâu/sức khỏe/compare; chỉ tỉnh thành và thành phố là trục riêng. Chưa kiểm chứng được trước khi build bất kỳ hướng nào: search volume tiếng Việt từng cụm, giá license IHME/IQAir/Open-Meteo, license REST Countries. "Khoảng trống" luôn trong phạm vi 3–5 truy vấn tiếng Việt mỗi hướng, không khẳng định trống hoàn toàn.

## Kho tra cứu âm nhạc v3 database (22/12/2026)

[Claude] chọn làm cả 2 lớp, chỉ database không sửa web. Cả hai ở `source/kho-tra-cuu-am-nhac/data/v3/` trên htvgitmod/museofme, giữ nguyên id/trường cũ, không bịa — không có nguồn thì null + unverified.

- `genres-v3.json`: 226 thể loại, 701.232 byte, deep.origin/sound/pioneers/subgenres/related + sources Wikipedia 213/213 URL mở được + en đầy đủ, commit 9a7052b. Null: origin 4, sound 4, pioneers 22, subgenres 126; sources rỗng 8 mục G087/G088/G140/G143/G148/G184/G197/G225.
- `theory-v3.json`: 75 thuật ngữ, 384.141 byte, deep.origin/how/mistakes/related + sources 76/76 URL mở được + en đầy đủ, commit 9f45e27. Null: origin 5, how/mistakes 0, sources rỗng 0.
- Nhạc cụ v2 trước đó: 75/75 en, 135 ảnh Commons.

Ba điểm dựng web dễ sai (chi tiết `workspace/proactivity/music-v3-schema/README-schema-v3.md`, từ kiểm tra độc lập chiều 22/12/2026):

- `unverified` không đồng nghĩa null: 6 thể loại có pioneers đầy đủ vẫn bị gắn cờ; bpm null 48 mục nhưng chỉ 9 mục gắn cờ — ẩn theo unverified sẽ mất dữ liệu.
- 5 mục G194/G196/G213/G218/G226 có sources là trang cha/tên gọi khác.
- Object `en` dùng trường `name` thay cặp name_vi/name_en.

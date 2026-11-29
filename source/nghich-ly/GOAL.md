# GOAL — Nghịch lý: Câu đố làm não kẹt

- Tracking: goal_c39d6af94dde
- Output: `~/workspace/nghich-ly/nghich-ly.html` (1 file HTML tự chứa) + `~/workspace/nghich-ly/data/nghich-ly.json` + `nghich-ly.md`.
- GITHUB (quy tắc bổ sung 25/11 23:34, áp dụng khi QA xong): folder riêng `source/nghich-ly/` trên repo htvgitmod/museofme, đưa CẢ data raw (md/json) + bản final (HTML) + sơ đồ/ảnh đã cào (giữ nguyên cấu trúc thư mục). Upload bằng trình duyệt qua Upload Files với login htvgitmod đã lưu, KHÔNG hỏi OAuth lại, TUYỆT ĐỐI KHÔNG dùng trình sửa web GitHub cho file >1 MB, file trùng tên thì upload đè trực tiếp. Xong kiểm chứng live (github.com + GitHub Pages) rồi báo số commit trong báo cáo bàn giao.
- Tối thiểu 100 nghịch lý THẬT, mục tiêu 110–115 để trừ hao loại trùng/sai. Mỗi mục đủ trường, không bịa.

## Bộ trường mỗi mục (JSON)
- id: NL-001… (theo batch, không trùng)
- en_name: tên tiếng Anh chuẩn (đúng tên Wikipedia EN)
- vi_name: tên tiếng Việt
- category: 1 trong 7 — logic | xac-suat | thoi-gian | vo-cuc | tu-tham-chieu | vat-ly | quyet-dinh
- puzzle: câu đố tiếng Việt, nêu vấn đề cụ thể có số/ví dụ, 2–4 câu, tự đứng được
- explanation: đúng 3 câu ngắn (3 dòng), giải thích cách giới triết/toán/khoa học giải hoặc vì sao vẫn mở
- interactive: "none" | "monty-hall" | "birthday" | "quiz" (quiz = 2–3 lựa chọn đáp án, ghi đáp án đúng trong quiz_answer)
- source_url: Wikipedia EN (ưu tiên) + nguồn gốc nếu có; source_status: "verified" | "chua-kiem-chung"
- note: ghi rõ nếu nguồn bị chặn 403/429

## Phân loại (7)
logic, xac-suat, thoi-gian, vo-cuc, tu-tham-chieu, vat-ly, quyet-dinh

## Thiết kế (Letter)
Nền giấy ấm #FAF6EF, serif Alegreya, tiêu đề Caveat, accent terracotta #B85C38. Câu đố lên trước, đáp án/giải thích ẩn sau nút "Mở lời giải". Header + stats + tìm kiếm không dấu + lọc theo phân loại + nút ngẫu nhiên. Mô phỏng thật: Monty Hall (đổi/không đổi ×100 lần), Sinh nhật (23 người, chạy nhiều lần), Zeno (thanh trượt), Theseus (thanh trượt thay ván).

## Quy tắc dữ liệu
- Chỉ nghịch lý có trang Wikipedia EN hoặc nguồn gốc kiểm chứng được. Dùng browser.search/browser.open để xác minh tên + URL. Không bịa số, không bịa nghịch lý.
- Viết lại bằng tiếng Việt của mình, không copy nguyên văn Wikipedia.
- Ảnh: chỉ Wikimedia Commons public domain/CC, ghi giấy phép + nguồn; không có sơ đồ phù hợp thì dùng typography, không ép ảnh. (Nghịch lý ít cần ảnh — ưu tiên typography + mô phỏng.)
- Batch: A logic+tu-tham-chieu 25, B xac-suat+quyet-dinh 25, C thoi-gian+vo-cuc 25, D vat-ly+triet 25, E bổ sung 15.
- Coordinator duyệt từng batch, sai làm lại, lặp tới done rồi mới build HTML.

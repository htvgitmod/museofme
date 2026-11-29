# SPEC — Mở rộng 109 nghịch lý: lớp "Đọc sâu thêm"

- Tracking: goal_b521a88f246d
- Nguồn dữ liệu gốc: `~/workspace/nghich-ly/data/nghich-ly.json` (109 mục, id NL-001…NL-109).
- Design: GIỮ NGUYÊN phong cách Letter của trang hiện tại (nền giấy ấm, Alegreya + Caveat,
  terracotta #B85C38) — đây là mở rộng cùng project, không phải project mới.
- Không sửa puzzle / explanation / quiz / source_url hiện có. Chỉ THÊM trường `deep_dive`.

## Bộ trường mới mỗi mục (`deep_dive`)
- `origin` (2–3 câu): ai nêu ra lần đầu, năm nào, trong bối cảnh nào.
- `variant` (2–3 câu): biến thể hay nhất / ví dụ mở rộng nổi tiếng nhất của nghịch lý này.
- `why_it_matters` (2 câu): vì sao nó quan trọng — nó thay đổi cách nghĩ / ứng dụng thực tế ở đâu.
- `related_ids`: tối đa 3 id NL-xxx KHÁC trong 109 mục, có liên hệ thật (cùng họ, cùng tác giả,
  cùng bài toán gốc). Chỉ dùng id có trong `nghich-ly.json`.
- `unverified`: mảng tên trường trong ["origin","variant","why_it_matters"] mà KHÔNG kiểm chứng
  được từ bài Wikipedia của mục đó (để trống [] nếu kiểm chứng được hết).

## Quy tắc kiểm chứng (bắt buộc, theo skill verify_claims_before_presenting)
- Nguồn DUY NHẤT: bài Wikipedia EN trong `source_url` của chính mục đó. Đọc bằng browser.open
  (hoặc browser.search nếu open bị chặn). Tóm tắt lại bằng tiếng Việt của mình, không copy nguyên văn.
- Mọi tên người, năm, con số trong origin/variant/why_it_matters phải có trong bài Wikipedia đó.
- Không tìm thấy trong bài → ghi câu "Chưa rõ ..." + đưa tên trường vào `unverified`. KHÔNG bịa,
  KHÔNG lấy từ trí nhớ, KHÔNG lấy từ blog lạ.
- Nguồn bị chặn (403/429/login wall) → ghi vào `unverified` cả 3 trường + ghi chú trong báo cáo
  (ghi rõ đã thử route nào), làm tiếp các mục khác.
- `related_ids` chỉ cần liên hệ có lý và có trong 109 mục; nếu không có mục nào liên hệ rõ ràng
  thì để [] (không ép).

## Chia batch (theo id)
- Batch 1: NL-001–NL-022 (22 mục) → `data/deep-batch-1.json`
- Batch 2: NL-023–NL-044 (22 mục) → `data/deep-batch-2.json`
- Batch 3: NL-045–NL-066 (22 mục) → `data/deep-batch-3.json`
- Batch 4: NL-067–NL-088 (22 mục) → `data/deep-batch-4.json`
- Batch 5: NL-089–NL-109 (21 mục) → `data/deep-batch-5.json`

Mỗi file là mảng JSON: [{"id":"NL-001","deep_dive":{"origin":"...","variant":"...",
"why_it_matters":"...","related_ids":["NL-xxx"],"unverified":[]}}, ...]
- Coordinator duyệt từng batch, sai làm lại, rồi gộp vào nghich-ly.json/md, cập nhật
  build_html.py để render mục "Đọc sâu thêm" (ẩn sau nút, giống lời giải), build lại HTML,
  QA rồi upload đè lên GitHub source/nghich-ly/.

## SONG NGỮ — Việt + Anh (bổ sung 29/11 23:14)
- Database song ngữ, web KHÔNG đổi (giữ nguyên tiếng Việt như hiện tại).
- Sau khi gộp deep_dive tiếng Việt, chạy thêm 1 pass dịch sang tiếng Anh cho TOÀN BỘ 109 mục,
  lưu trong object `en` riêng của mỗi mục (không sửa trường tiếng Việt):
  - `en.puzzle`: bản dịch tiếng Anh của `puzzle` (dịch sát nghĩa, giữ số/ví dụ).
  - `en.explanation`: bản dịch tiếng Anh của `explanation` (đúng 3 câu).
  - `en.deep_dive`: {origin, variant, why_it_matters} — bản dịch tiếng Anh của deep_dive
    tiếng Việt (dịch sát, không thêm fact mới; trường nào unverified thì giữ nguyên
    ghi chú "chưa rõ" đã dịch).
  - `en_name` / `vi_name` đã có sẵn, không dịch lại. `related_ids` dùng chung, không dịch.
- Dịch: dịch sát nghĩa, giữ tên riêng/người/năm/số như bản Việt; thuật ngữ triết/toán theo
  chuẩn Wikipedia EN (lấy từ chính bài nguồn của mục đó khi có).
- File database cuối giao cho John: `data/nghich-ly.json` (đầy đủ song ngữ) — gửi kèm file
  trong tin bàn giao + đã có trên GitHub source/nghich-ly/data/.

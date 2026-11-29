# Kho Tra Cứu Âm Nhạc — Database (v2.0, 29/11/2026)

Database portable cho project "Kho Tra Cứu Âm Nhạc — 3 lớp trong 1 chỗ".
Tổng: **226 thể loại + 75 nhạc cụ + 75 thuật ngữ lý thuyết = 376 mục**.

## File

| File | Nội dung | Dung lượng |
|---|---|---|
| `music-glossary-database.json` | Đủ 3 lớp: `genres` (226), `instruments` (75, đã làm dày), `theory` (75), kèm `previews_itunes` (226 preview iTunes) + `metadata` | ~1,07 MB — **trên 1 MB: chỉ upload bằng Upload Files, KHÔNG dùng trình sửa web GitHub** |
| `instruments-database.json` | Chỉ 75 nhạc cụ, cùng format, để đem đi nơi khác dùng riêng | ~0,77 MB |
| `music-glossary-database-README.md` | File này | |

## Nhạc cụ — đã làm dày (v2.0, 29/11/2026)

Mỗi nhạc cụ giữ nguyên 10 trường gốc (id, name_vi, name_en, family, level, mood,
sound, orchestra_position, use_when, example_piece) và thêm:

- `description_vi` (3–5 câu: là gì, nguồn gốc/lịch sử, cấu tạo)
- `how_it_works_vi` (cách tạo âm / chơi)
- `range_vi` (âm vực — chỉ ghi khi kiểm chứng được)
- `techniques_vi` — list `{name, description}` (2–5 kỹ thuật)
- `famous_players_vi` — list `{name, note}` (2–3 nghệ sĩ)
- `repertoire_vi` — list `{title, composer}` (4–5 tác phẩm)
- `variants_vi`, `difficulty_vi`, `learning_note_vi` (ước lượng chung, không phải số giờ chính xác)
- `source_urls` (1–3 link nguồn thật/mục)
- `images` — list `{url, credit, license, source_url, caption_vi, is_main}`:
  135 ảnh, **75/75 nhạc cụ có ảnh chính**, 60/75 có ảnh thứ 2.
  Tất cả là Wikimedia Commons, URL tuyệt đối dạng `upload.wikimedia.org`,
  đã kiểm chứng HTTP 200 ngày 29/11/2026. Dùng lại ảnh phải giữ credit + license.
- `en` — object song ngữ Anh đầy đủ 15 trường (name, family, description,
  how_it_works, range, techniques, sound, orchestra_position, use_when,
  difficulty, learning_note, famous_players, repertoire, variants, mood).
  Tên tác phẩm/nghệ sĩ giữ nguyên.

## Ghi chú "chưa kiểm chứng" — đọc trước khi dùng làm fact

- `range_vi`: 23/75 nhạc cụ còn ghi "chưa kiểm chứng" (thường là nốt biên
  tuyệt đối chưa đối chiếu đủ; một số nhạc cụ điện tử/gõ không có âm vực chuẩn
  chung nên ghi rõ lý do). Các trường khác không có nhãn này, trừ
  `variants_vi` ở 2 mục (I062 Celesta, I060 Trống cơm).
- `famous_players_vi` của I060 Trống cơm là `[]` — trống giữ nhịp trong dàn
  chèo/hát bội, không tìm được nghệ sĩ độc tấu đã kiểm chứng nên để trống
  thay vì gán bừa (object `en` cũng để `famous_players: []`).
- 1 URL ảnh dùng chung 2 mục: ảnh Steinway D-274 (grand piano) vừa là ảnh
  chính của I046 Grand piano, vừa là ảnh thứ 2 của I045 Piano.

## Nghe thử

- Preview chỉ lấy từ **iTunes** (`audio-ssl.itunes.apple.com`, không hết hạn).
  **Không dùng Spotify preview** (Spotify đã cắt cho app mới từ 27/11/2024)
  và **không dùng Deezer** (link Deezer có `exp=` hết hạn chỉ ~15 phút sau lúc lấy).
- Database này không chứa link Deezer nào.

## Thể loại & lý thuyết

Giữ nguyên như v1 (25/11/2026): genres 226 mục, theory 75 mục, không làm lại
trong đợt này.

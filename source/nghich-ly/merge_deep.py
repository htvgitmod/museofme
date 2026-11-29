#!/usr/bin/env python3
"""Gộp deep_dive (batch 1-5 + fix 3/4) vào data/nghich-ly.json + data/nghich-ly.md."""
import json, re

base = json.load(open("/home/hatch/workspace/nghich-ly/data/nghich-ly.json"))
assert len(base) == 109
ids = {x["id"] for x in base}

deep = {}
for f in ["deep-batch-1.json", "deep-batch-2.json", "deep-batch-3.json",
          "deep-batch-4.json", "deep-batch-5.json"]:
    for x in json.load(open(f"/home/hatch/workspace/nghich-ly/data/{f}")):
        deep[x["id"]] = x["deep_dive"]
# fix-up ghi đè các mục bị chặn 429
for f in ["deep-batch-3fix.json", "deep-batch-4fix.json"]:
    for x in json.load(open(f"/home/hatch/workspace/nghich-ly/data/{f}")):
        deep[x["id"]] = x["deep_dive"]

print("deep entries:", len(deep))
missing = ids - set(deep)
print("missing:", sorted(missing))
assert not missing, missing

def count_sentences(s):
    # đếm câu, bỏ qua viết tắt dạng "J. M. E." đã được xử lý ở nguồn
    parts = [p for p in re.split(r"[.!?]\s", s.strip()) if p.strip()]
    return len(parts)

unverified = {}
for x in base:
    dd = deep[x["id"]]
    assert set(dd) == {"origin", "variant", "why_it_matters", "related_ids", "unverified"}, (x["id"], dd.keys())
    for r in dd["related_ids"]:
        assert r in ids and r != x["id"], (x["id"], r)
        assert len(dd["related_ids"]) <= 3
    for f in dd["unverified"]:
        assert f in ("origin", "variant", "why_it_matters"), (x["id"], f)
    if dd["unverified"]:
        unverified[x["id"]] = dd["unverified"]
    x["deep_dive"] = dd

print("items with unverified fields:", len(unverified))
for k, v in sorted(unverified.items()):
    print(" ", k, v)

json.dump(base, open("/home/hatch/workspace/nghich-ly/data/nghich-ly.json", "w"),
          ensure_ascii=False, indent=2)

# Regenerate md with deep dive section
CAT_VI = {"logic": "Logic", "xac-suat": "Xác suất", "thoi-gian": "Thời gian",
          "vo-cuc": "Vô cực", "tu-tham-chieu": "Tự tham chiếu",
          "vat-ly": "Vật lý", "quyet-dinh": "Quyết định"}
lines = ["# Nghịch lý — Câu đố làm não kẹt (dữ liệu nguồn)",
         "",
         f"Tổng: **{len(base)} nghịch lý**, mỗi mục có câu đố + lời giải 3 câu + lớp Đọc sâu thêm "
         "(nguồn gốc, biến thể, vì sao quan trọng, nghịch lý liên quan) + bản tiếng Anh trong object `en`.",
         "Tất cả 106 URL nguồn riêng biệt đã kiểm tra HTTP 200 ngày 25/11/2026; 0 mục 'chưa kiểm chứng' "
         "ở lớp gốc. Lớp Đọc sâu thêm: trường nào không tìm thấy trong bài Wikipedia của mục đó thì "
         "ghi 'Chưa rõ ...' và liệt kê trong mục 'Chưa kiểm chứng' dưới đây.",
         "",
         "## Chưa kiểm chứng (lớp Đọc sâu thêm)",
         ""]
if unverified:
    for k, v in sorted(unverified.items()):
        item = next(x for x in base if x["id"] == k)
        lines.append(f"- {k} {item['vi_name']}: {', '.join(v)}")
else:
    lines.append("- Không có.")
lines += ["",
          "## Lưu ý nguồn",
          "- Bootstrap / Predestination / Causal loop cùng trỏ bài Wikipedia `Temporal_paradox`.",
          "- 4 nghịch lý Zeno cùng trỏ bài `Zeno's paradoxes`.",
          "- Tristram Shandy trỏ `Temporal_finitism`, Problem of future contingents trỏ `Contingency_(philosophy)`, Polchinski trỏ `Novikov_self-consistency_principle`.",
          "- Inspection paradox trỏ `Renewal_theory`, Meno's paradox trỏ `Meno`.",
          "- Paradox of choice trỏ trang sách `The_Paradox_of_Choice` của Barry Schwartz.",
          "- Hydrostatic paradox: bài EN Wikipedia 'Hydrostatic paradox' là một mục trong bài `Vertical pressure variation` (source_url trỏ đúng bài chứa mục).",
          "- NL-022 Quine: deep_dive dựa trên mục phân loại của Quine trong bài Wikipedia về nghịch lý (cùng nội dung với bài riêng, chưa đối chiếu trực tiếp bài Quine's paradox).",
          "- 6 mục trùng đã loại khi gộp lần đầu (giữ bản batch chính A/B/D): Crocodile dilemma (E), Braess's paradox (E), Downs–Thomson paradox (E), Paradox of tolerance (E), Sleeping Beauty problem (E), Boy or Girl paradox (E).",
          "",
          "## Danh sách",
          ""]
for x in base:
    dd = x["deep_dive"]
    lines.append(f"### {x['id']} — {x['vi_name']} ({x['en_name']}) [{CAT_VI[x['category']]}]")
    lines.append(f"- Câu đố: {x['puzzle']}")
    lines.append(f"- Lời giải: {x['explanation']}")
    if x["interactive"] == "quiz":
        opts = "; ".join(f"{chr(65+i)}. {o}" for i, o in enumerate(x["quiz_options"]))
        lines.append(f"- Quiz: {x['quiz_question']} — {opts} (Đáp án: {chr(65+x['quiz_answer'])})")
    elif x["interactive"] in ("monty-hall", "birthday"):
        lines.append(f"- Mô phỏng tương tác: {x['interactive']}")
    lines.append(f"- Đọc sâu thêm — Nguồn gốc: {dd['origin']}")
    lines.append(f"- Đọc sâu thêm — Biến thể: {dd['variant']}")
    lines.append(f"- Đọc sâu thêm — Vì sao quan trọng: {dd['why_it_matters']}")
    if dd["related_ids"]:
        rel = ", ".join(f"{r} ({next(y['vi_name'] for y in base if y['id']==r)})" for r in dd["related_ids"])
        lines.append(f"- Liên quan: {rel}")
    if dd["unverified"]:
        lines.append(f"- Chưa kiểm chứng: {', '.join(dd['unverified'])}")
    lines.append(f"- Nguồn: {x['source_url']}")
    lines.append("")
open("/home/hatch/workspace/nghich-ly/data/nghich-ly.md", "w").write("\n".join(lines))
print("wrote nghich-ly.json + nghich-ly.md with deep_dive")

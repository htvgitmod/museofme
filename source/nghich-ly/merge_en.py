#!/usr/bin/env python3
"""Gộp object en (batch dịch 1-5) vào data/nghich-ly.json + QA song ngữ."""
import json, re

base = json.load(open("/home/hatch/workspace/nghich-ly/data/nghich-ly.json"))
assert len(base) == 109

en = {}
for f in ["en-batch-1.json", "en-batch-2.json", "en-batch-3.json",
          "en-batch-4.json", "en-batch-5.json"]:
    for x in json.load(open(f"/home/hatch/workspace/nghich-ly/data/{f}")):
        en[x["id"]] = x["en"]
print("en entries:", len(en))
missing = {x["id"] for x in base} - set(en)
print("missing:", sorted(missing))
assert not missing

# Vietnamese-specific chars: đ/Đ + precomposed Vietnamese vowels U+1EA0-U+1EF9
VI_RE = re.compile(r"[\u0111\u0110\u1EA0-\u1EF9]")

def sentences(s):
    return [p for p in re.split(r"[.!?]\s", s.strip().rstrip(".")) if p.strip()]

problems = []
for x in base:
    e = en[x["id"]]
    assert set(e) == {"puzzle", "explanation", "deep_dive"}, (x["id"], e.keys())
    assert set(e["deep_dive"]) == {"origin", "variant", "why_it_matters"}, x["id"]
    # explanation EN đúng 3 câu
    n = len(sentences(e["explanation"]))
    if n != 3:
        problems.append((x["id"], "explanation_en sentences", n))
    # quét ký tự Việt sót
    for field in ("puzzle", "explanation"):
        m = VI_RE.search(e[field])
        if m:
            problems.append((x["id"], f"en.{field} viet char", m.group(0)))
    for field in ("origin", "variant", "why_it_matters"):
        m = VI_RE.search(e["deep_dive"][field])
        if m:
            problems.append((x["id"], f"en.deep_dive.{field} viet char", m.group(0)))
    x["en"] = e

print("problems:", problems if problems else "NONE")
json.dump(base, open("/home/hatch/workspace/nghich-ly/data/nghich-ly.json", "w"),
          ensure_ascii=False, indent=2)
import os
print("nghich-ly.json bytes:", os.path.getsize("/home/hatch/workspace/nghich-ly/data/nghich-ly.json"))
print("total chars (VI puzzle+expl+deep):",
      sum(len(x['puzzle'])+len(x['explanation'])+len(x['deep_dive']['origin'])+len(x['deep_dive']['variant'])+len(x['deep_dive']['why_it_matters']) for x in base))
print("total chars (EN puzzle+expl+deep):",
      sum(len(x['en']['puzzle'])+len(x['en']['explanation'])+len(x['en']['deep_dive']['origin'])+len(x['en']['deep_dive']['variant'])+len(x['en']['deep_dive']['why_it_matters']) for x in base))

# -*- coding: utf-8 -*-
"""Rebuild assets/sec/*.svg section banners.

Edit SECTIONS below to change titles / colors, then run:/n    python scripts/gen_section_banners.py
It also rewrites the banner image references in README.md.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "sec")
os.makedirs(OUT, exist_ok=True)

# (num, cn, en, color_start, color_end)
SECTIONS = [
    ("01", "这是什么", "What is this", "#0e7490", "#06b6d4"),
    ("02", "它解决什么问题", "What problem does it solve", "#be123c", "#e11d48"),
    ("03", "核心亮点", "Highlight", "#b45309", "#d97706"),
    ("04", "和你手动做的区别", "Manual vs. this skill", "#6d28d9", "#8b5cf6"),
    ("05", "一次实验怎么跑", "How a lab runs", "#0369a1", "#0284c7"),
    ("06", "覆盖范围", "Coverage", "#047857", "#059669"),
    ("07", "目录结构", "Directory structure", "#475569", "#64748b"),
    ("08", "使用条件", "Requirements", "#155e75", "#0891b2"),
    ("09", "快速开始", "Quick start", "#075985", "#0ea5e9"),
    ("10", "实测踩坑", "Field notes", "#b91c1c", "#dc2626"),
    ("11", "边界与不适用", "Scope", "#c2410c", "#ea580c"),
    ("12", "版权与许可", "Copyright & License", "#1d4ed8", "#2563eb"),
    ("13", "版本说明", "Version notes", "#4b5563", "#6b7280"),
]

FONT = "Noto Sans SC, Microsoft YaHei, PingFang SC, Hiragino Sans GB, sans-serif"

TPL = """<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="64" viewBox="0 0 1000 64" role="img" aria-label="{aria}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c1}"/>
      <stop offset="1" stop-color="{c2}"/>
    </linearGradient>
    <linearGradient id="gloss" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffffff" stop-opacity="0.20"/>
      <stop offset="0.55" stop-color="#ffffff" stop-opacity="0.04"/>
      <stop offset="1" stop-color="#000000" stop-opacity="0.06"/>
    </linearGradient>
  </defs>
  <rect width="1000" height="64" rx="12" fill="url(#bg)"/>
  <rect width="1000" height="64" rx="12" fill="url(#gloss)"/>
  <rect x="0.5" y="0.5" width="999" height="63" rx="12" fill="none" stroke="#ffffff" stroke-opacity="0.22"/>
  <circle cx="46" cy="32" r="21" fill="#ffffff" fill-opacity="0.16" stroke="#ffffff" stroke-opacity="0.42" stroke-width="1.2"/>
  <text x="46" y="32" text-anchor="middle" dominant-baseline="central" font-family="{font}" font-size="18" font-weight="700" fill="#ffffff">{num}</text>
  <text x="84" y="32" text-anchor="start" dominant-baseline="central" font-family="{font}" font-size="23" font-weight="700" fill="#ffffff" letter-spacing="0.4">{title}</text>
  <text x="958" y="32" text-anchor="end" dominant-baseline="central" font-family="{font}" font-size="14" font-weight="500" fill="#ffffff" fill-opacity="0.72" letter-spacing="0.6">{sub}</text>
</svg>
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


made = 0
for num, cn, en, c1, c2 in SECTIONS:
    # Chinese banner: Chinese title, English subtitle
    svg = TPL.format(aria=esc(num + " " + cn), c1=c1, c2=c2, font=FONT,
                     num=num, title=esc(cn), sub=esc(en))
    with open(os.path.join(OUT, f"{num}-cn.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
    # English banner: English title, Chinese subtitle
    svg = TPL.format(aria=esc(num + " " + en), c1=c1, c2=c2, font=FONT,
                     num=num, title=esc(en), sub=esc(cn))
    with open(os.path.join(OUT, f"{num}-en.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
    made += 2

print("svg files written:", made)

# ---- swap README badge lines ----
readme = os.path.join(ROOT, "README.md")
with open(readme, encoding="utf-8") as f:
    text = f.read()

pat = re.compile(r"!\[[^\]]*\]\(https://img\.shields\.io/badge/-(\d\d)_[^)]*?style=flat-square\)")

count = {"cn": 0, "en": 0}
# first 13 occurrences = Chinese block, next 13 = English block
def repl(m):
    num = m.group(1)
    idx = count["cn"] + count["en"]
    if idx < 13:
        count["cn"] += 1
        suffix = "cn"
    else:
        count["en"] += 1
        suffix = "en"
    return f"![{num}](assets/sec/{num}-{suffix}.svg)"

new_text, n = pat.subn(repl, text)
print("badge lines replaced:", n, count)

with open(readme, "w", encoding="utf-8", newline="\n") as f:
    f.write(new_text)
print("done")

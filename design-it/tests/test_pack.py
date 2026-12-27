#!/usr/bin/env python3
import csv, os, sys
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
expect={"design/brand_board.png":(1080,1350),"design/business_card_front.png":(1050,600),
"design/business_card_back.png":(1050,600),"design/social_post.png":(1080,1080),
"design/social_story.png":(1080,1920),"design/menu_sample.png":(1240,1754),
"design/logo_mark_transparent.png":(800,800)}
for rel,size in expect.items():
    p=os.path.join(ROOT,rel); assert os.path.getsize(p)>3000, rel
    with Image.open(p) as im: assert im.size==size,(rel,im.size)
for rel in ["README.md","index.html","design/logo_mark.svg","design/BRAND_GUIDELINES_ar.md",
            "design/make_designs.py","it/IT_PACK_ar.md"]:
    t=open(os.path.join(ROOT,rel),encoding="utf-8").read(); assert len(t)>200,rel
    assert "01277793709" in t or "IT" in t or "svg" in t, rel
for rel in ["it/ticket_template.csv","it/backup_log.csv"]:
    rows=list(csv.reader(open(os.path.join(ROOT,rel),encoding="utf-8")))
    assert len(rows)>=2 and len(rows[0])>=5, rel
html=open(os.path.join(ROOT,"index.html"),encoding="utf-8").read()
assert 'dir="rtl"' in html and "#C9A227" in html and "wa.me/201277793709" in html
print("ALL DESIGN+IT TESTS PASS", len(expect),"images")

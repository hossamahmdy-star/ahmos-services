#!/usr/bin/env python3
"""Ahmos graphic design pack - original code-drawn identity, no external assets."""
from PIL import Image, ImageDraw, ImageFont
import math, os

OUT = os.path.dirname(os.path.abspath(__file__))
NAVY=(11,31,58); GOLD=(201,162,39); CREAM=(247,239,224); TEAL=(18,140,140); INK=(27,27,27); WHITE=(255,255,255)
KUFI_B="/usr/share/fonts/truetype/noto/NotoKufiArabic-Bold.ttf"
KUFI="/usr/share/fonts/truetype/noto/NotoKufiArabic-Regular.ttf"
SANS_B="/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf"
SANS="/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"
LATIN_B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LATIN="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(p,s): return ImageFont.truetype(p,s)
def txt(d,xy,s,font,fill,anchor="mm"):
    d.text(xy,s,font=font,fill=fill,anchor=anchor,direction="rtl",language="ar")
def txt_l(d,xy,s,font,fill,anchor="mm"):
    d.text(xy,s,font=font,fill=fill,anchor=anchor)

def eye(d,cx,cy,r,color=GOLD,width=10):
    # Eye of Horus-inspired original geometric mark (simple shapes, not copied artwork)
    d.arc([cx-r,cy-r*0.62,cx+r,cy+r*0.62],180,360,fill=color,width=width)
    d.arc([cx-r,cy-r*0.62,cx+r,cy+r*0.62],0,180,fill=color,width=width)
    d.ellipse([cx-r*0.28,cy-r*0.28,cx+r*0.28,cy+r*0.28],fill=color)
    d.line([cx-r*0.55,cy+r*0.45,cx-r*0.55,cy+r*0.95],fill=color,width=width)
    d.arc([cx+r*0.05,cy+r*0.35,cx+r*0.85,cy+r*1.05],270,90,fill=color,width=width)
    d.arc([cx-r*1.05,cy-r*1.05,cx+r*1.05,cy-r*0.15],200,340,fill=color,width=width)

def pyramid(d,x,y,w,h,color=GOLD):
    d.polygon([(x,y+h),(x+w/2,y),(x+w,y+h)],outline=color,width=6)
    d.line([x+w/2,y,x+w/2,y+h],fill=color,width=4)

def bg(w,h,color=NAVY):
    im=Image.new("RGB",(w,h),color); d=ImageDraw.Draw(im)
    for i in range(0,w,90):
        d.line([i,h,i+300,0],fill=(18,45,80),width=2)
    d.rectangle([0,h-14,w,h],fill=GOLD)
    return im,d

# 1) Brand board 1080x1350
im,d=bg(1080,1350)
eye(d,540,300,150,GOLD,14)
txt(d,(540,560),"أحمس 1",F(KUFI_B,120),CREAM)
txt(d,(540,660),"إعلان - تصميم - سلامة - أدوات ذكية",F(SANS,44),GOLD)
for i,(name,hexv,c) in enumerate([("كحلي","#0B1F3A",NAVY),("ذهبي","#C9A227",GOLD),("كريمي","#F7EFE0",CREAM),("فيروزي","#128C8C",TEAL)]):
    x=140+i*215
    d.rounded_rectangle([x,760,x+180,940],24,fill=c,outline=GOLD,width=3)
    txt(d,(x+90,985),name,F(SANS_B,36),CREAM)
    txt_l(d,(x+90,1035),hexv,F(LATIN,30),GOLD)
txt(d,(540,1160),"هوك من أول ثانية - صوت مصري - تسليم منظم",F(SANS,42),CREAM)
txt_l(d,(540,1245),"WhatsApp 01277793709",F(LATIN_B,40),GOLD)
im.save(f"{OUT}/brand_board.png")

# 2) Business card front/back 1050x600 (3.5x2 in @300dpi)
im,d=bg(1050,600)
eye(d,210,250,95,GOLD,10)
txt(d,(640,215),"حسام حمدي",F(KUFI_B,72),CREAM)
txt(d,(640,305),"أحمس 1 - إعلانات وتصميم وسلامة",F(SANS,38),GOLD)
txt_l(d,(640,420),"01277793709",F(LATIN_B,46),CREAM)
txt_l(d,(640,490),"hossamahmdy-star.github.io/ahmos-services",F(LATIN,30),CREAM)
im.save(f"{OUT}/business_card_front.png",dpi=(300,300))
im,d=bg(1050,600,CREAM)
d.rectangle([0,586,1050,600],fill=GOLD)
eye(d,525,210,90,NAVY,10)
txt(d,(525,385),"إعلان 30 ثانية 150 جنيه",F(KUFI_B,54),NAVY)
txt(d,(525,465),"عينة 8 ثواني - تعديل واحد - دفع مقدمًا",F(SANS,38),INK)
im.save(f"{OUT}/business_card_back.png",dpi=(300,300))

# 3) Social post 1080x1080 + story 1080x1920
for name,(w,h) in [("social_post.png",(1080,1080)),("social_story.png",(1080,1920))]:
    im,d=bg(w,h)
    cy=h//2
    eye(d,w//2,cy-330,120,GOLD,12)
    txt(d,(w//2,cy-90),"إعلانك في 8 ثواني",F(KUFI_B,86),CREAM)
    txt(d,(w//2,cy+30),"هوك يوقف الإصبع من أول ثانية",F(SANS,48),GOLD)
    d.rounded_rectangle([w//2-300,cy+140,w//2+300,cy+270],40,fill=GOLD)
    txt(d,(w//2,cy+205),"ابدأ بعينة",F(KUFI_B,56),NAVY)
    txt_l(d,(w//2,h-130),"01277793709",F(LATIN_B,48),CREAM)
    im.save(f"{OUT}/{name}")

# 4) Menu sample A4 1240x1754 - sample only, prices to confirm
im=Image.new("RGB",(1240,1754),(43,16,23)); d=ImageDraw.Draw(im)
d.rectangle([40,40,1200,1714],outline=GOLD,width=6)
txt(d,(620,170),"منيو تجريبي",F(KUFI_B,92),CREAM)
txt(d,(620,275),"لمة العيلة... على أصولها",F(SANS,48),GOLD)
items=[("صينية مشويات مشكلة","240"),("طاجن لحمة بالبصل","200"),("رقاق باللحمة","180"),("سلطة بلدي","60"),("أرز بسمتي","90"),("حلو اليوم","70")]
y=430
for name,price in items:
    txt(d,(900,y),name,F(SANS_B,54),CREAM,anchor="rm")
    txt_l(d,(240,y),price,F(LATIN_B,54),GOLD)
    d.line([180,y+55,1060,y+55],fill=(120,80,60),width=2)
    y+=150
txt(d,(620,1480),"الأسعار تجريبية وتتأكد من صاحب المكان",F(SANS,40),CREAM)
txt_l(d,(620,1600),"WhatsApp 01277793709",F(LATIN_B,46),GOLD)
im.save(f"{OUT}/menu_sample.png",dpi=(150,150))

# 5) Logo transparent
im=Image.new("RGBA",(800,800),(0,0,0,0)); d=ImageDraw.Draw(im)
eye(d,400,360,220,GOLD,20)
im.save(f"{OUT}/logo_mark_transparent.png")
print("designs done:",sorted(os.listdir(OUT)))
#!/usr/bin/env python3
from PIL import Image, ImageDraw, ImageFont
import math
import os

# Canvas: 1200x675 (16:9)
W, H = 1200, 675
img = Image.new('RGB', (W, H), (220, 60, 20))
draw = ImageDraw.Draw(img)

FONT_DIR = os.path.join(os.path.dirname(__file__), 'canvas-fonts')

def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except:
        return ImageFont.load_default()

# ── Background gradient (left crimson → right amber) ──
for x in range(W):
    t = x / W
    r = int(200 + t * 40)
    g = int(40 + t * 80)
    b = int(10 + t * 5)
    draw.line([(x, 0), (x, H)], fill=(r, g, b))

# ── Radial burst from center-right ──
import random
random.seed(42)
cx, cy = int(W * 0.62), int(H * 0.45)
for i in range(28):
    angle = math.radians(i * (360 / 28))
    length = random.randint(220, 420)
    ex = cx + int(math.cos(angle) * length)
    ey = cy + int(math.sin(angle) * length)
    alpha = 18 + (i % 4) * 4
    for _ in range(2):
        draw.line([(cx, cy), (ex, ey)], fill=(255, 220, 80, alpha), width=2)

# ── Dynamic arc sweeps ──
for layer in range(6):
    offset = layer * 18
    alpha_val = 30 + layer * 8
    color = (255, 200, 60) if layer % 2 == 0 else (255, 255, 255)
    # Bottom-right arc sweep
    draw.arc(
        [W - 500 + offset, H - 500 + offset, W + 300 - offset, H + 300 - offset],
        start=180, end=270,
        fill=(*color, alpha_val), width=3
    )

# ── Top-right decorative arcs ──
for i in range(5):
    r2 = 180 + i * 55
    ox, oy = W - 20, -20
    draw.arc([ox - r2, oy, ox + r2, oy + r2 * 2], start=180, end=250,
             fill=(255, 230, 100), width=2 + i)

# ── Bottom-left accent arc ──
for i in range(4):
    r3 = 120 + i * 40
    draw.arc([-r3, H - r3, r3, H + r3], start=270, end=360,
             fill=(255, 180, 60), width=2)

# ── Ping-pong player silhouette (LEFT side) ──
def draw_pingpong_player(draw, ox, oy, scale=1.0, flip=False):
    s = scale
    def pt(x, y):
        if flip:
            return (int(ox - x * s), int(oy + y * s))
        return (int(ox + x * s), int(oy + y * s))

    c = (255, 255, 255)
    # Body
    draw.ellipse([pt(-14,-90)[0], pt(-14,-90)[1], pt(14,-62)[0], pt(14,-62)[1]], fill=c)  # head
    # torso
    draw.polygon([pt(-16,-60), pt(16,-60), pt(22,0), pt(-10,0)], fill=c)
    # left arm with paddle
    draw.polygon([pt(16,-50), pt(55,-20), pt(62,-5), pt(48,5), pt(18,-35)], fill=c)
    # paddle head
    draw.ellipse([pt(52,-30)[0], pt(52,-30)[1], pt(85,5)[0], pt(85,5)[1]], fill=c)
    # right arm reaching
    draw.polygon([pt(-16,-48), pt(-50,-15), pt(-42,5), pt(-10,-30)], fill=c)
    # legs
    draw.polygon([pt(-10,0), pt(22,0), pt(28,70), pt(10,70)], fill=c)
    draw.polygon([pt(-10,0), pt(12,0), pt(5,70), pt(-18,70)], fill=c)
    # feet
    draw.ellipse([pt(8,65)[0], pt(8,65)[1], pt(38,80)[0], pt(38,80)[1]], fill=c)
    draw.ellipse([pt(-28,65)[0], pt(-28,65)[1], pt(2,80)[0], pt(2,80)[1]], fill=c)

# ── Badminton player silhouette (RIGHT side) ──
def draw_badminton_player(draw, ox, oy, scale=1.0):
    s = scale
    def pt(x, y):
        return (int(ox + x * s), int(oy + y * s))

    c = (255, 255, 255)
    # Head
    draw.ellipse([pt(-14,-100)[0], pt(-14,-100)[1], pt(14,-72)[0], pt(14,-72)[1]], fill=c)
    # Torso - leaning back for smash pose
    draw.polygon([pt(-18,-70), pt(18,-70), pt(30,0), pt(-12,0)], fill=c)
    # Racket arm raised high
    draw.polygon([pt(18,-65), pt(45,-110), pt(55,-95), pt(28,-50)], fill=c)
    # Racket head (oval)
    draw.ellipse([pt(40,-145)[0], pt(40,-145)[1], pt(75,-95)[0], pt(75,-95)[1]], fill=c)
    # Racket strings hint
    draw.line([pt(48,-142), pt(68,-98)], fill=(220,220,220), width=1)
    draw.line([pt(42,-130), pt(72,-118)], fill=(220,220,220), width=1)
    # Other arm
    draw.polygon([pt(-18,-60), pt(-48,-30), pt(-38,0), pt(-8,-40)], fill=c)
    # Legs - dynamic split
    draw.polygon([pt(-12,0), pt(20,0), pt(35,75), pt(15,75)], fill=c)
    draw.polygon([pt(-12,0), pt(10,0), pt(-5,75), pt(-28,75)], fill=c)
    # feet
    draw.ellipse([pt(20,70)[0], pt(20,70)[1], pt(50,84)[0], pt(50,84)[1]], fill=c)
    draw.ellipse([pt(-38,70)[0], pt(-38,70)[1], pt(-8,84)[0], pt(-8,84)[1]], fill=c)

# Draw players
draw_pingpong_player(draw, 170, 490, scale=1.55)
draw_badminton_player(draw, 1020, 480, scale=1.5)

# ── Table tennis table (left lower area) ──
table_color = (100, 200, 240)
draw.polygon([(60, 540), (340, 510), (340, 530), (60, 560)], fill=table_color)
draw.line([(60, 535), (340, 520)], fill=(255,255,255), width=2)  # net line
draw.rectangle([(195, 510), (200, 540)], fill=(255,255,255))    # net post

# ── Ping pong ball ──
draw.ellipse([260, 490, 285, 515], fill=(255,255,255))
draw.arc([260, 490, 285, 515], 30, 150, fill=(220,220,220), width=1)

# ── Shuttlecock (right side) ──
sx, sy = 920, 360
draw.ellipse([sx-10, sy-10, sx+10, sy+10], fill=(255,255,255))
for i in range(8):
    a = math.radians(i * 45)
    draw.line([(sx, sy), (int(sx + math.cos(a)*28), int(sy + math.sin(a)*28))],
              fill=(255, 240, 200), width=1)

# ── Subtle crowd silhouette at bottom ──
for x in range(0, W, 18):
    h_person = 28 + (x % 3) * 6
    px = x + 9
    draw.ellipse([px-5, H-h_person-8, px+5, H-h_person+2], fill=(180,40,10))
    draw.rectangle([px-7, H-h_person+2, px+7, H-20], fill=(180,40,10))

# ── Dark bottom band ──
draw.rectangle([0, H-38, W, H], fill=(30, 10, 5))
# Gold line above band
draw.rectangle([0, H-42, W, H-38], fill=(220, 170, 40))

# ── Semi-transparent center overlay for text readability ──
overlay = Image.new('RGBA', (W, H), (0,0,0,0))
od = ImageDraw.Draw(overlay)
od.rectangle([0, 200, W, 420], fill=(0,0,0,25))
img_rgba = img.convert('RGBA')
img_rgba = Image.alpha_composite(img_rgba, overlay)
img = img_rgba.convert('RGB')
draw = ImageDraw.Draw(img)

# ── TYPOGRAPHY ──

# Main title line 1 (big Chinese bold)
try:
    f_title = ImageFont.truetype(os.path.join(FONT_DIR, 'BigShoulders-Bold.ttf'), 90)
except:
    f_title = ImageFont.load_default()

try:
    f_noto_bold = ImageFont.truetype('/System/Library/Fonts/PingFang.ttc', 82)
except:
    try:
        f_noto_bold = ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc', 82)
    except:
        f_noto_bold = font('BigShoulders-Bold.ttf', 82)

try:
    f_sub = ImageFont.truetype('/System/Library/Fonts/PingFang.ttc', 32)
except:
    try:
        f_sub = ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc', 32)
    except:
        f_sub = font('WorkSans-Regular.ttf', 32)

try:
    f_small = ImageFont.truetype('/System/Library/Fonts/PingFang.ttc', 22)
except:
    try:
        f_small = ImageFont.truetype('/System/Library/Fonts/STHeiti Medium.ttc', 22)
    except:
        f_small = font('WorkSans-Regular.ttf', 22)

# Title with shadow
title1 = "凝心聚力  乒羽争锋"
bbox = draw.textbbox((0,0), title1, font=f_noto_bold)
tw = bbox[2] - bbox[0]
tx = (W - tw) // 2
# Shadow
draw.text((tx+4, 244), title1, font=f_noto_bold, fill=(120, 20, 0))
# Main white
draw.text((tx, 240), title1, font=f_noto_bold, fill=(255, 255, 255))

# Thin gold underline
draw.rectangle([tx, 335, tx+tw, 339], fill=(220, 180, 50))

# Subtitle
sub1 = "海拉尔工务段2025年职工羽毛球、乒乓球交流赛"
bbox2 = draw.textbbox((0,0), sub1, font=f_sub)
sw = bbox2[2] - bbox2[0]
sx2 = (W - sw) // 2
draw.text((sx2+2, 362), sub1, font=f_sub, fill=(180, 60, 20))
draw.text((sx2, 360), sub1, font=f_sub, fill=(255, 255, 255))

# Organizer
org = "主办：海拉尔工务段工会"
bbox3 = draw.textbbox((0,0), org, font=f_small)
ow = bbox3[2] - bbox3[0]
ox2 = (W - ow) // 2
draw.text((ox2, 415), org, font=f_small, fill=(255, 235, 160))

# Date (bottom band)
date_str = "2025.11"
try:
    f_date = ImageFont.truetype(os.path.join(FONT_DIR, 'WorkSans-Bold.ttf'), 22)
except:
    f_date = f_small
bbox4 = draw.textbbox((0,0), date_str, font=f_date)
dw = bbox4[2] - bbox4[0]
draw.text(((W - dw)//2, H-32), date_str, font=f_date, fill=(220, 180, 50))

# ── Decorative dots ──
for i, dx in enumerate(range(tx, tx+tw+1, tw//8)):
    draw.ellipse([dx-3, 348, dx+3, 354], fill=(255,220,80))

# ── Save ──
out_path = os.path.join(os.path.dirname(__file__), 'sports_poster.png')
img.save(out_path, 'PNG', quality=95)
print(f"Saved: {out_path}")

#!/usr/bin/env python3
"""Draw the 4 December 2026 front page -> entry.png (1024x1024).

Fresh build for make.fun news-image-20261204. All facts verified
same-day (first reported Fri 4 Dec 2026) from live sources; see
METHODOLOGY.md. Pillow only, no network, deterministic output.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (20, 20, 20)
GREY = (90, 86, 78)
RED = (178, 34, 24)
BLUE = (28, 68, 120)
TEAL = (14, 92, 84)
GOLD = (146, 96, 10)
DARK = (22, 22, 22)
RULE = (180, 172, 156)

FDIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FDIR + "DejaVuSerif-Bold.ttf"
SANS = FDIR + "DejaVuSans.ttf"
SANS_B = FDIR + "DejaVuSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped paragraph; returns y after last line."""
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def tag(draw, x, y, text, color):
    f = font(SANS_B, 18)
    tw = draw.textlength(text, font=f) + 16
    draw.rounded_rectangle([x, y, x + tw, y + 26], radius=4, fill=color)
    draw.text((x + 8, y + 3), text, font=f, fill=(255, 255, 255))
    return tw


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 36  # side margin

# ---------- Masthead ----------
d.text((W // 2, 18), "THE WORLD TODAY", font=font(SERIF_B, 62),
       fill=INK, anchor="mt")
d.text((W // 2, 92), "FRIDAY 4 DECEMBER 2026  •  SIX STORIES, ONE DAY",
       font=font(SANS_B, 20), fill=GREY, anchor="mt")
d.line([(MX, 126), (W - MX, 126)], fill=INK, width=3)
d.line([(MX, 132), (W - MX, 132)], fill=INK, width=1)

# ---------- Stat strip ----------
sy, sh = 140, 62
d.rectangle([MX, sy, W - MX, sy + sh], fill=DARK)
stats = [
    ("-5.01%", "KOSPI"),
    ("6.00%", "RBI REPO RATE"),
    ("13", "KILLED IN KYIV, DEC 2-3"),
    ("70,000", "FLYERS HIT IN ITALY"),
    ("P817.9M", "DUTERTE CHARGE"),
]
cw = (W - 2 * MX) / len(stats)
for i, (num, lab) in enumerate(stats):
    cx = MX + i * cw
    d.text((cx + cw / 2, sy + 6), num, font=font(SANS_B, 26),
           fill=(255, 255, 255), anchor="mt")
    d.text((cx + cw / 2, sy + 38), lab, font=font(SANS_B, 13),
           fill=(200, 196, 186), anchor="mt")
    if i:
        d.line([(cx, sy + 8), (cx, sy + sh - 8)], fill=(90, 86, 78), width=1)

# ---------- Hero: KOSPI ----------
hy = 218
tag(d, MX, hy, "SEOUL  •  MARKETS", RED)
d.text((MX, hy + 34), "KOSPI PLUNGES 5%,",
       font=font(SANS_B, 40), fill=INK)
d.text((MX, hy + 82), "RALLY ENDS",
       font=font(SANS_B, 40), fill=INK)
y = para(d, MX, hy + 138,
         "Seoul's six-day winning streak snaps on reports OpenAI "
         "is missing revenue targets. The exchange trips a sell-side "
         "sidecar at 14:43.",
         font(SANS, 20), 560, leading=26)
y = para(d, MX, y + 6,
         "WHY IT MATTERS: the AI rally's wobble hit Asia's hottest "
         "market — both Seoul bourses tripped their brakes.",
         font(SANS_I, 18), 560, fill=GREY, leading=23)

# Hero chart panel (right): open -> close, two real points only
px0, py0, px1, py1 = 640, hy + 8, 988, hy + 236
d.rectangle([px0, py0, px1, py1], outline=RULE, width=2, fill=(255, 255, 255))
d.text((px0 + 14, py0 + 10), "KOSPI, FRIDAY 4 DEC",
       font=font(SANS_B, 17), fill=INK)
# plot area
ax0, ay0, ax1, ay1 = px0 + 30, py0 + 44, px1 - 24, py1 - 44
# open 5,619.51 (+1.83%) top-left; close 5,241.55 (-5.01%) bottom-right
ox, oy = ax0 + 10, ay0 + 8
cx2, cy2 = ax1 - 10, ay1 - 26
d.line([(ox, oy), (cx2, cy2)], fill=RED, width=5)
d.ellipse([ox - 6, oy - 6, ox + 6, oy + 6], fill=RED)
d.ellipse([cx2 - 6, cy2 - 6, cx2 + 6, cy2 + 6], fill=RED)
d.text((ox + 14, oy - 6), "OPEN 5,619.51  +1.8%",
       font=font(SANS_B, 16), fill=INK)
close_lab = "CLOSE 5,241.55  -5.01%"
clw = d.textlength(close_lab, font=font(SANS_B, 16))
d.text((px1 - 14 - clw, cy2 + 10), close_lab,
       font=font(SANS_B, 16), fill=RED)
d.text((px0 + 14, py1 - 30), "Sidecar 14:43  •  Kosdaq -5.92%  •  -276.72 pts",
       font=font(SANS, 15), fill=GREY)

d.line([(MX, 496), (W - MX, 496)], fill=INK, width=2)

# ---------- Three leads ----------
ty = 512
colw = 296
gap = 20
leads3 = [
    ("NEW DELHI  •  MONEY", RED,
     "INDIA HIKES 50bp TO 6.00%",
     "Biggest rise in over four years, 5-1, as October inflation "
     "breached 6%. Growth forecast raised to 7.5%.",
     "WHY IT MATTERS: a surprise jumbo hike — dearer loans for "
     "1.4 billion people."),
    ("MANILA  •  POLITICS", BLUE,
     "DUTERTE TAKES THE STAND",
     "Vice President Sara Duterte testifies for the first time in "
     "her trial, Day 49, over P817.9m of unexplained wealth.",
     "WHY IT MATTERS: one charge left, verdict due before Dec 18."),
    ("PYONGYANG  •  DIPLOMACY", TEAL,
     "KIM HOME AT DAWN",
     "Kim crosses back at dawn after his first state visit to "
     "China — Xi talks, Tianjin port and dairy tours.",
     "WHY IT MATTERS: a first state visit in 14 years — Pyongyang "
     "wants lifelines."),
]
for i, (kicker, color, head, deck, why) in enumerate(leads3):
    x = MX + i * (colw + gap)
    tag(d, x, ty, kicker, color)
    y = para(d, x, ty + 36, head, font(SANS_B, 24), colw, leading=29)
    y = para(d, x, y + 6, deck, font(SANS, 18), colw, leading=23)
    para(d, x, y + 6, why, font(SANS_I, 16), colw, fill=GREY, leading=21)

# ---------- Two leads ----------
by = 772
d.line([(MX, by - 14), (W - MX, by - 14)], fill=RULE, width=1)
leads2 = [
    ("KYIV  •  WAR", RED,
     "KYIV MOURNS ITS DEAD",
     "Day of Mourning: flags at half-mast, entertainment banned, "
     "for the 13 killed Dec 2-3.",
     "WHY IT MATTERS: three straight days of daytime strikes — the "
     "war now hits morning shoppers."),
    ("ROME  •  LABOUR", GOLD,
     "ITALY STOPS FOR 24 HOURS",
     "Grassroots unions halt flights 00:00-23:59 and cut trains to "
     "21:00; 70,000 flyers affected.",
     "WHY IT MATTERS: the stoppage lands on the eve of the long "
     "Immacolata weekend."),
]
for i, (kicker, color, head, deck, why) in enumerate(leads2):
    x = MX + i * 486
    tag(d, x, by, kicker, color)
    y = para(d, x, by + 36, head, font(SANS_B, 26), 450, leading=30)
    y = para(d, x, y + 6, deck, font(SANS, 18), 450, leading=23)
    para(d, x, y + 6, why, font(SANS_I, 16), 450, fill=GREY, leading=21)

# ---------- ALSO strip + footer ----------
ay = 952
d.line([(MX, ay), (W - MX, ay)], fill=INK, width=2)
para(d, MX, ay + 10,
     "ALSO: HORMUZ — Tehran's tanker-mine claims reach 5 in two days, "
     "still unconfirmed, no ship named (first reported Dec 3)  •  "
     "EL NIÑO — strongest on record, WMO (Dec 3)  •  US JOBS REPORT due "
     "later today.",
     font(SANS, 16), W - 2 * MX, fill=GREY, leading=21)
d.text((MX, 1008),
       "All leads first reported Fri 4 Dec 2026. Sources: Yonhap, RBI, KCNA, Reuters, AP, GMA, WMO. Morning edition.",
       font=font(SANS, 12), fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)

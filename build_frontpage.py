#!/usr/bin/env python3
"""Build the Dec 4 2026 world-news front page -> entry.png (1024x1024, <1 MiB).

Fresh v2 build, written in-session. No network. Deterministic output:
fixed layout, fixed fonts, no timestamps, no randomness.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (18, 18, 18)
PAPER = (255, 255, 255)
RED = (178, 34, 34)
GREY = (90, 90, 90)
LIGHT = (238, 238, 238)
RULE = (40, 40, 40)
CHART_RED = (178, 34, 34)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 50)
F_DATE = font("DejaVuSans-Bold.ttf", 20)
F_STAT_V = font("DejaVuSans-Bold.ttf", 23)
F_STAT_L = font("DejaVuSans.ttf", 12)
F_KICK = font("DejaVuSans-Bold.ttf", 13)
F_HERO_H = font("DejaVuSans-Bold.ttf", 30)
F_HERO_B = font("DejaVuSans.ttf", 15)
F_HERO_W = font("DejaVuSans-Bold.ttf", 14)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 18)
F_BODY = font("DejaVuSans.ttf", 13)
F_WHY = font("DejaVuSans.ttf", 13)
F_WHY_B = font("DejaVuSans-Bold.ttf", 13)
F_ALSO_H = font("DejaVuSans-Bold.ttf", 13)
F_ALSO = font("DejaVuSans.ttf", 13)
F_FOOT = font("DejaVuSans.ttf", 12)
F_CHART = font("DejaVuSans.ttf", 13)
F_CHART_B = font("DejaVuSans-Bold.ttf", 13)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, spacing=3):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    x0, x1 = M, W - M
    y = 18

    # ---- Masthead ----
    d.text((x0, y), "THE WORLD TODAY", font=F_TITLE, fill=INK)
    y += 62
    d.text((x0, y), "Friday 4 December 2026", font=F_DATE, fill=RED)
    y += 30
    d.line([(x0, y), (x1, y)], fill=RULE, width=3)
    y += 6
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 12

    # ---- Stat strip ----
    stats = [
        ("KOSPI", "-5.01%"),
        ("US JOBS", "-6K"),
        ("RBI RATE", "6.00%"),
        ("PAPUA", "64 dead"),
        ("WOOLWORTHS", "14M"),
        ("DUTERTE", "P817.9m"),
    ]
    col_w = (x1 - x0) / 6
    strip_top = y
    for i, (lab, val) in enumerate(stats):
        cx = x0 + i * col_w
        d.text((cx + 6, y), lab, font=F_STAT_L, fill=GREY)
        d.text((cx + 6, y + 15), val, font=F_STAT_V, fill=RED if i == 0 else INK)
        if i:
            d.line([(cx, y - 2), (cx, y + 42)], fill=LIGHT, width=1)
    y += 48
    d.line([(x0, y), (x1, y)], fill=RULE, width=2)
    y += 12

    # ---- HERO: Seoul KOSPI ----
    d.text((x0, y), "SEOUL  —  HERO", font=F_KICK, fill=RED)
    y += 20
    hero_top = y
    hero_h = 176
    # left text column
    hx = x0
    hw = 560
    y = draw_wrapped(d, hx, y, "KOSPI plunges 5.01% as AI rally cracks",
                     F_HERO_H, hw, spacing=2)
    y += 2
    y = draw_wrapped(
        d, hx, y,
        "KOSPI closed 5,241.55, down 276.72 pts, ending a six-day winning "
        "streak, on reports OpenAI is missing revenue targets. "
        "KOSDAQ -5.92% to 711.39.",
        F_HERO_B, hw, spacing=3)
    y += 4
    d.text((hx, y), "WHY IT MATTERS: ", font=F_WHY_B, fill=RED)
    w0 = d.textlength("WHY IT MATTERS: ", font=F_WHY_B)
    y = draw_wrapped(d, hx + w0, y,
                     "The AI trade's biggest single-day scare — the rally's "
                     "engine under doubt.",
                     F_WHY, hw - w0, spacing=2)
    # chart, right column: ONLY open 5,619.51 and close 5,241.55
    cx0, cx1 = x0 + 590, x1
    cy0, cy1 = hero_top - 2, hero_top + 132
    d.rectangle([cx0, cy0, cx1, cy1], outline=GREY, width=1)
    # map values: open 5619.51 top-ish, close 5241.55 lower
    lo, hi = 5100.0, 5700.0

    def cy(v):
        return cy0 + 30 + (hi - v) / (hi - lo) * (cy1 - cy0 - 62)

    px0, px1 = cx0 + 30, cx1 - 30
    py_open, py_close = cy(5619.51), cy(5241.55)
    d.line([(px0, py_open), (px1, py_close)], fill=CHART_RED, width=4)
    d.ellipse([px0 - 5, py_open - 5, px0 + 5, py_open + 5], fill=CHART_RED)
    d.ellipse([px1 - 5, py_close - 5, px1 + 5, py_close + 5], fill=CHART_RED)
    d.text((px0 - 14, py_open - 26), "Open 5,619.51", font=F_CHART_B, fill=INK)
    d.text((px1 - 118, py_close + 10), "Close 5,241.55", font=F_CHART_B, fill=INK)
    d.text((px1 - 118, py_close + 28), "-276.72  (-5.01%)", font=F_CHART, fill=RED)
    d.text((cx0 + 8, cy1 + 6), "14:43 KST: sidecar halted program selling, 5 min",
           font=F_CHART, fill=GREY)
    d.text((cx0 + 8, cy1 + 24), "First simultaneous sidecars in 10 sessions",
           font=F_CHART, fill=GREY)
    y = hero_top + hero_h
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 10

    # ---- Leads 2-10, two columns ----
    leads = [
        ("WASHINGTON", "US jobs shock: payrolls -6,000, jobless 4.0%",
         "The US shed 6,000 jobs in Nov (vs ~90,000 expected); jobless "
         "fell to 4.0%, lowest since Jan 2025, as the labour force "
         "shrank 178,000. Sept revised to +3K; Oct to +144K.",
         "The last big reading before the Fed's Dec 9 decision."),
        ("NEW DELHI", "RBI hikes 50bp to 6.00%",
         "MPC voted 5-1 to raise the repo rate to 6.00%, the biggest "
         "single-meeting hike in 4+ years. Oct inflation 6.09% breached "
         "the 6% tolerance; FY27 GDP forecast raised to 7.5%.",
         "India chose fighting inflation over growth."),
        ("MANILA", "Duterte takes the stand",
         "VP Sara Duterte testified for the first time in her impeachment "
         "trial, Day 49, over P817.9m unexplained wealth; she denied "
         "knowingly disobeying the Constitution.",
         "The vice-president answered the wealth charges herself."),
        ("PAPUA", "64 dead as riots toll confirmed",
         "Police confirmed 64 dead, 69 injured, 11,100+ displaced in Papua "
         "riots (Dec 1-2), after a Kendari dormitory attack; Wamena 39 dead.",
         "Indonesia's deadliest unrest in years — sparked by a rumour."),
        ("SAROV", "Blast kills 5 at Russia's nuclear arms centre",
         "A gunpowder charge self-detonated at a munitions workshop in the "
         "closed city of Sarov, killing 5; fire contained, no nuclear risk.",
         "A deadly blast inside Russia's nuclear-weapons programme."),
        ("SYDNEY", "Woolworths hack hits 14M",
         "Woolworths disclosed a cyber incident exposing ~14M Australian "
         "member/customer records; no cards, bank details or passwords.",
         "Half of Australia's population in one breached database."),
        ("PYONGYANG", "Kim home at dawn",
         "Kim Jong Un crossed back into North Korea at dawn after his first "
         "state visit to China (7th China trip): Xi talks Tue, Tianjin "
         "tours Thu.",
         "A first state visit — Beijing and Pyongyang showing alignment."),
        ("KYIV", "Day of Mourning",
         "Kyiv marked Dec 4 a Day of Mourning for the 13 killed in Russian "
         "strikes Dec 2-3; flags half-mast, entertainment banned.",
         "The capital stopped to mourn the war's toll."),
        ("ROME", "Italy stops for 24 hours",
         "24-hour general strike by grassroots unions; flights 00:00-23:59 "
         "(protected bands 07:00-10:00, 18:00-21:00), trains cut to 21:00.",
         "A whole country paused — transport hit at once."),
    ]
    col_gap = 24
    col_w = (x1 - x0 - col_gap) / 2
    leads_top = y
    row_h = 99
    for idx, (kick, head, body, why) in enumerate(leads):
        col = idx % 2
        row = idx // 2
        lx = x0 + col * (col_w + col_gap)
        ly = leads_top + row * row_h
        d.text((lx, ly), kick, font=F_KICK, fill=RED)
        ly += 17
        ly = draw_wrapped(d, lx, ly, head, F_LEAD_H, col_w, spacing=1)
        ly = draw_wrapped(d, lx, ly, body, F_BODY, col_w, spacing=1)
        d.text((lx, ly), "WHY IT MATTERS: ", font=F_WHY_B, fill=RED)
        w0 = d.textlength("WHY IT MATTERS: ", font=F_WHY_B)
        draw_wrapped(d, lx + w0, ly, why, F_WHY, col_w - w0, spacing=1)
    y = leads_top + 5 * row_h + 2
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 8

    # ---- ALSO strip ----
    d.text((x0, y), "ALSO", font=F_ALSO_H, fill=RED)
    y += 18
    also = [
        "SYDNEY 40\u00b0C: warmest night in ~10 years (25.5\u00b0C min), 40\u00b0C day, "
        "total fire bans (Dec 4).",
        "HORMUZ: Iran says 3 tankers hit mines since Thu night — still "
        "unconfirmed, no ship named (Dec 4 update; claims began Dec 3).",        "TRUMP signs 63 pardons/commutations (signed Dec 3).",
        "EL NI\u00d1O strongest on record, WMO (announced Dec 3).",
    ]
    for item in also:
        d.text((x0 + 12, y), "\u2022", font=F_ALSO, fill=RED)
        y = draw_wrapped(d, x0 + 26, y, item, F_ALSO, x1 - x0 - 26, spacing=1)
        y += 1
    y += 4
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 6
    F_FOOT_S = font("DejaVuSans.ttf", 11)
    y = draw_wrapped(
        d, x0, y,
        "Friday 4 December 2026  |  Sources: Yonhap, Korea Times, Seoul Economic Daily, "
        "BLS, Reuters, RBI, The Hindu, Economic Times, GMA, ABS-CBN, Philstar, Inquirer, "
        "VnExpress, Straits Times, CNA, WSJ, Al Jazeera, CNN, TASS, BleepingComputer, "
        "KCNA via Korea Herald, Kyiv Independent, UNN.",
        F_FOOT_S, x1 - x0, fill=GREY, spacing=2)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()

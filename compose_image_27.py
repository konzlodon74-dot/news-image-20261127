#!/usr/bin/env python3
"""Compose entry.png: Friday 27 November 2026 world news in one image (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
BG = (250, 247, 240)
INK = (20, 20, 20)
MUT = (90, 90, 90)
RULE = (30, 30, 30)
FDIR = "/usr/share/fonts/truetype/dejavu/"

def F(name, size):
    return ImageFont.truetype(FDIR + name, size)

B = "DejaVuSans-Bold.ttf"
R = "DejaVuSans.ttf"
S = "DejaVuSerif-Bold.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

REGION = {
    "MIDDLE EAST": (178, 34, 34),
    "EUROPE": (30, 80, 160),
    "ASIA": (200, 110, 20),
    "AMERICAS": (20, 130, 80),
    "OCEANIA": (120, 60, 160),
    "GLOBAL": (60, 60, 60),
}
TAGC = {"OFFICIAL": (20, 130, 80), "CONFIRMED": (30, 80, 160), "REPORTED": (190, 130, 20)}

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor=None):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

# ---------- masthead ----------
d.rectangle([0, 0, W, 96], fill=INK)
text(W // 2, 10, "FRIDAY, 27 NOVEMBER 2026", F(S, 44), (255, 255, 255), "ma")
text(W // 2, 62, "27 VERIFIED STORIES FROM ONE FRIDAY  •  EVERY TIME ZONE, ONE PAGE", F(B, 15), (255, 205, 80), "ma")

# ---------- UTC timeline strip ----------
y = 100
d.rectangle([0, y, W, y + 44], fill=(235, 230, 218))
d.line([0, y + 44, W, y + 44], fill=RULE, width=2)
text(12, y + 4, "FRIDAY IN UTC →", F(B, 12), MUT)
tl = [
    ("00:00", "Auckland: final\nvote count day"),
    ("00:13", "Reuters: Duterte\nICC trial preview"),
    ("~02:00", "Islamabad defence\ntalks open"),
    ("morning", "Brussels summit\nresumes, day 2"),
    ("all day", "US Black Friday\nstores open"),
    ("evening", "Doha: Rising Stars\nsemi-final"),
]
x = 120
for t, lab in tl:
    d.ellipse([x, y + 8, x + 10, y + 18], fill=(178, 34, 34))
    text(x + 14, y + 3, t, F(B, 11))
    for i, ln in enumerate(lab.split("\n")):
        text(x + 14, y + 17 + i * 11, ln, F(R, 9), MUT)
    x += 150

# ---------- day in numbers ----------
y = 148
d.rectangle([0, y, W, y + 58], fill=(255, 255, 255))
d.line([0, y + 58, W, y + 58], fill=RULE, width=2)
nums = [
    ("$1tn+", "US holiday sales\nforecast (NRF)"),
    ("€1.582tn", "EU 2028–34 budget\non the table"),
    ("400,000", "NZ special votes\nin final count"),
    ("500k+", "US homes & firms\nwithout power"),
    ("359m", "people under next\nECB president"),
    ("108", "BGB platoons for\nBangladesh shutdown"),
]
x = 14
for big, lab in nums:
    text(x, y + 4, big, F(B, 22), (178, 34, 34))
    for i, ln in enumerate(lab.split("\n")):
        text(x, y + 30 + i * 11, ln, F(R, 9), MUT)
    x += 168
    if x < W - 10:
        d.line([x - 8, y + 6, x - 8, y + 52], fill=(220, 215, 200), width=1)

# ---------- story cards ----------
# (num, region, tag, big, headline, summary, source)
CARDS = [
    (1, "MIDDLE EAST", "CONFIRMED", "2 killed", "Drone attack in Kuwait kills two Italian technicians",
     "Rheinmetall Italia staff at an air-defence station died; a Kuwaiti captain and a Pakistani were hurt. Italy and Kuwait blame Iran.", "Reuters / NYT"),
    (2, "EUROPE", "CONFIRMED", "85 counts", "Duterte faces ICC trial from Monday at The Hague",
     "Ex-Philippine leader, 81, charged over 85 drug-war murders; 500+ victims represented, up to 30,000 deaths cited.", "Reuters"),
    (3, "EUROPE", "CONFIRMED", "€45bn", "EU leaders wrestle over budget and Ukraine loan",
     "Day 2 in Brussels: €1.582tn 2028–34 budget plus €45bn loan for Kyiv. Deal pushed to 17–18 Dec; unanimity of 27 needed.", "AP / Reuters"),
    (4, "AMERICAS", "CONFIRMED", "$1tn+", "Black Friday: cautious shoppers, record forecast",
     "NRF sees Nov–Dec sales up 4.2% past $1tn, yet 82% of consumers are cutting costs as fuel and inflation bite.", "Reuters / NRF"),
    (5, "ASIA", "REPORTED", "4 states", "Nvidia halts AI server shipments to SE Asia",
     "Dell and Supermicro told buyers in Malaysia, Singapore, Thailand and Indonesia orders will not ship under new US chip curbs.", "FT via Reuters"),
    (6, "GLOBAL", "CONFIRMED", "3 level", "Gukesh–Sindarov Game 3 ends in marathon draw",
     "World Championship match still level after three games; longest game of the series so far, both pushed for a win.", "India Today / Hindu"),
    (7, "OCEANIA", "CONFIRMED", "67 / 131", "NZ final election count lands Friday afternoon",
     "About 400,000 special votes decide if the coalition's interim 67-seat majority holds or a hung parliament looms.", "Newstalk ZB"),
    (8, "ASIA", "CONFIRMED", "3 nations", "Pakistan–Saudi–Turkey defence talks open in Islamabad",
     "Foreign ministers meet 27–28 Nov on the mutual defence pact; Islamabad declared a local holiday for Friday.", "Reuters"),
    (9, "ASIA", "REPORTED", "108 platoons", "Bangladesh shutdown begins amid bomb wave",
     "Banned Awami League's 27–28 Nov shutdown: 3 buses torched in Dhaka, bombs at court and university gates.", "Channel Bangladesh"),
    (10, "ASIA", "OFFICIAL", "1 judge", "India top court: PMLA bench needs a judicial member",
     "Supreme Court rules property-attachment benches must include at least one judicial member to confirm orders.", "Times of India"),
    (11, "AMERICAS", "REPORTED", "100th", "US storms postpone 100th Macy's parade, first time ever",
     "Severe Thanksgiving weather knocks out power to 500,000+ homes and businesses; Pacific Northwest hit by a second storm.", "Newstalk ZB / NPR"),
    (12, "EUROPE", "REPORTED", "359m", "Eurozone picks Pablo Hernández de Cos as next ECB chief",
     "Spain's 55-year-old ex-central bank governor to set rates for 359 million people across 21 eurozone countries.", "Channel Bangladesh"),
    (13, "EUROPE", "CONFIRMED", "1st loss", "Lille hand Bayern Munich first defeat of the season",
     "LOSC Lille beat the German champions — Bayern's first loss this campaign — in Friday's headline European result.", "Newsmriti / press"),
]

def icon(cx, cy, n, col):
    # simple drawn glyphs per card
    if n == 1:
        d.polygon([(cx, cy - 9), (cx + 10, cy + 7), (cx - 10, cy + 7)], outline=col, width=2)
        d.line([cx, cy + 7, cx, cy + 12], fill=col, width=2)
    elif n == 2:
        d.rectangle([cx - 9, cy - 8, cx + 9, cy + 10], outline=col, width=2)
        d.line([cx - 9, cy - 2, cx + 9, cy - 2], fill=col, width=2)
    elif n == 3:
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=col, width=2)
        for a in range(12):
            import math
            px, py = cx + 7 * math.cos(a * 0.52), cy + 7 * math.sin(a * 0.52)
            d.ellipse([px - 1.5, py - 1.5, px + 1.5, py + 1.5], fill=col)
    elif n == 4:
        d.rectangle([cx - 9, cy - 4, cx + 9, cy + 10], outline=col, width=2)
        d.arc([cx - 5, cy - 11, cx + 5, cy - 1], 180, 360, fill=col, width=2)
    elif n == 5:
        d.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], outline=col, width=2)
        for i in (-5, 0, 5):
            d.line([cx + i, cy - 8, cx + i, cy - 12], fill=col, width=2)
            d.line([cx + i, cy + 8, cx + i, cy + 12], fill=col, width=2)
    elif n == 6:
        d.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], outline=col, width=2)
        for i in range(4):
            for j in range(4):
                if (i + j) % 2 == 0:
                    d.rectangle([cx - 10 + i * 5, cy - 10 + j * 5, cx - 5 + i * 5, cy - 5 + j * 5], fill=col)
    elif n == 7:
        d.rectangle([cx - 9, cy - 6, cx + 9, cy + 10], outline=col, width=2)
        d.line([cx - 4, cy + 2, cx - 1, cy + 6], fill=col, width=2)
        d.line([cx - 1, cy + 6, cx + 5, cy - 3], fill=col, width=2)
    elif n == 8:
        d.polygon([(cx, cy - 11), (cx + 9, cy - 5), (cx + 9, cy + 4), (cx, cy + 11), (cx - 9, cy + 4), (cx - 9, cy - 5)], outline=col, width=2)
    elif n == 9:
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], outline=col, width=2)
        d.line([cx + 5, cy - 7, cx + 10, cy - 12], fill=col, width=2)
    elif n == 10:
        d.line([cx, cy - 11, cx, cy + 8], fill=col, width=2)
        d.line([cx - 9, cy - 7, cx + 9, cy - 7], fill=col, width=2)
        d.polygon([(cx - 9, cy - 7), (cx - 13, cy + 1), (cx - 5, cy + 1)], outline=col)
        d.polygon([(cx + 9, cy - 7), (cx + 5, cy + 1), (cx + 13, cy + 1)], outline=col)
    elif n == 11:
        d.polygon([(cx + 2, cy - 12), (cx - 6, cy + 2), (cx, cy + 2), (cx - 2, cy + 12), (cx + 7, cy - 2), (cx + 1, cy - 2)], fill=col)
    elif n == 12:
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=col, width=2)
        text(cx, cy, "€", F(B, 14), col, "mm")
    else:
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], outline=col, width=2)
        d.polygon([(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)], fill=col)

def card(x, y, w, h, c):
    n, reg, tag, big, head, summ, src = c
    col = REGION[reg]
    d.rounded_rectangle([x, y, x + w, y + h], 8, fill=(255, 255, 255), outline=(200, 195, 180), width=1)
    d.rectangle([x, y, x + w, y + 6], fill=col)
    # pin number
    d.ellipse([x + 6, y + 10, x + 24, y + 28], fill=col)
    text(x + 15, y + 19, str(n), F(B, 11), (255, 255, 255), "mm")
    icon(x + 42, y + 20, n, col)
    text(x + 58, y + 10, big, F(B, 19), col)
    # tag chip
    tw = d.textlength(tag, font=F(B, 8)) + 10
    d.rounded_rectangle([x + w - tw - 6, y + 10, x + w - 6, y + 24], 6, fill=TAGC[tag])
    text(x + w - tw / 2 - 6, y + 17, tag, F(B, 8), (255, 255, 255), "mm")
    yy = y + 34
    for ln in wrap(head, F(B, 12), w - 14)[:2]:
        text(x + 7, yy, ln, F(B, 12))
        yy += 14
    for ln in wrap(summ, F(R, 9.5), w - 14)[:3]:
        text(x + 7, yy, ln, F(R, 9.5), (55, 55, 55))
        yy += 12
    text(x + 7, y + h - 14, f"{reg}  •  {src}", F(B, 8), MUT)

gy = 212
card(8, gy, 1008, 76, CARDS[0])
cw, ch, gap = 330, 104, 6
for i, c in enumerate(CARDS[1:]):
    r, cc = divmod(i, 3)
    card(8 + cc * (cw + gap), gy + 84 + r * (ch + gap), cw, ch, c)

# ---------- map + region chips ----------
my = gy + 84 + 4 * (ch + gap) + 2
mh = 100
d.rectangle([8, my, 1016, my + mh], fill=(235, 240, 245), outline=(200, 195, 180))
text(16, my + 6, "WHERE FRIDAY HAPPENED — pins match card numbers", F(B, 12))
# crude world map blobs (x,y in map box)
mx0, my0, mw, mhh = 16, my + 24, 640, 68
blobs = [(30, 8, 150, 34), (70, 40, 120, 64), (200, 6, 330, 30), (230, 34, 300, 62),
         (330, 6, 560, 34), (430, 38, 540, 60), (545, 46, 630, 66)]
for (a, b, c2, e) in blobs:
    d.rounded_rectangle([mx0 + a, my0 + b, mx0 + c2, my0 + e], 10, fill=(195, 215, 190), outline=(150, 175, 150))
pins = {1: (365, 28), 2: (285, 16), 3: (275, 20), 4: (80, 22), 5: (500, 32), 6: (330, 24),
        7: (605, 58), 8: (415, 28), 9: (455, 34), 10: (445, 38), 11: (95, 26), 12: (292, 22), 13: (262, 18)}
for n, (px, py) in pins.items():
    col = REGION[CARDS[n - 1][1]]
    d.ellipse([mx0 + px - 8, my0 + py - 8, mx0 + px + 8, my0 + py + 8], fill=col, outline=(255, 255, 255), width=1)
    text(mx0 + px, my0 + py, str(n), F(B, 8), (255, 255, 255), "mm")
# region chips
counts = {}
for c in CARDS:
    counts[c[1]] = counts.get(c[1], 0) + 1
cx = 672
text(cx, my + 24, "CARDS BY REGION", F(B, 11), MUT)
regs = [(r, c) for r, c in REGION.items() if counts.get(r)]
for i, (reg, col) in enumerate(regs):
    cc, rr = divmod(i, 3)
    x = cx + cc * 172
    yy = my + 40 + rr * 20
    d.rounded_rectangle([x, yy, x + 164, yy + 17], 8, fill=col)
    text(x + 8, yy + 3, f"{reg} × {counts[reg]}", F(B, 8.5), (255, 255, 255))
text(cx, my + 40 + 3 * 20 + 2, "+ 14 briefs below, all regions", F(R, 8.5), MUT)

# ---------- also on friday ----------
ay = my + mh + 8
text(10, ay, "ALSO ON FRIDAY — 14 MORE VERIFIED BRIEFS", F(B, 13))
d.line([10, ay + 18, 1014, ay + 18], fill=RULE, width=2)
also = [
    "India SC quashes Bihar's early release of ex-MP Anand Mohan (TOI)",
    "India Cabinet clears ₹11,000 crore construction-equipment scheme",
    "GST cancellations go automatic from 1 Dec, officials confirm",
    "UK net migration falls to lowest since 1997, pandemic aside",
    "Depardieu to stand trial over 2018 allegation, court rules",
    "Hamas weighs response after Israel kills 10 in Gaza",
    "Anthropic's Claude now turns artifacts into apps",
    "Astronomers see hints of a giant planet beyond Neptune",
    "India A face Sri Lanka A in Rising Stars semi-final, Doha",
    "Sinner out of Australian Open 2027 with knee injury",
    "‘Ramayana’ day 22: box office slows to single digits",
    "China: India border situation ‘generally stable’",
    "NZ Black Friday warning: half of ‘deals’ no cheaper (3-mo track)",
    "Ferrari boss sets Hamilton & Leclerc a clear target",
]
colw = 500
for i, s in enumerate(also):
    cc, rr = divmod(i, 7)
    x = 10 + cc * (colw + 8)
    yy = ay + 22 + rr * 13
    text(x, yy, f"{14 + i}.", F(B, 9), (178, 34, 34))
    text(x + 26, yy, s, F(R, 9))

# ---------- date check footer ----------
fy = ay + 22 + 7 * 13 + 6
d.rectangle([0, fy, W, H], fill=INK)
text(12, fy + 5, "DATE CHECK — deliberately EXCLUDED (not 27 Nov):  Trump tariffs on 14 economies (25 Nov) • Kyiv missile strikes, 7 hurt (26 Nov) •", F(B, 10), (255, 205, 80))
text(12, fy + 19, "Bank of Korea +25bp to 3.25% (26 Nov) • Brazil inflation 0.22% (26 Nov) • Guinea-Bissau vote delay to 2028 (26 Nov) • COP31 no pact (22 Nov)", F(R, 10), (255, 255, 255))
text(12, fy + 34, "TAGS: OFFICIAL = authority's own statement/ruling  •  CONFIRMED = multiple outlets / primary source  •  REPORTED = single-source, attributed", F(R, 9), (200, 200, 200))
text(12, fy + 47, "SOURCES: Reuters, AP, FT, Times of India, India Today, The Hindu, Newstalk ZB, NRF, Channel Bangladesh, Newsmriti  •  All 27 stories first reported 27 Nov 2026 (local date)", F(R, 9), (200, 200, 200))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out), "bytes")

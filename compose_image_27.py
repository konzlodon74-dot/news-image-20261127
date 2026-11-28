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
text(W // 2, 62, "32 VERIFIED STORIES FROM ONE FRIDAY  •  EVERY TIME ZONE, ONE PAGE", F(B, 15), (255, 205, 80), "ma")

# ---------- UTC timeline strip ----------
y = 100
d.rectangle([0, y, W, y + 44], fill=(235, 230, 218))
d.line([0, y + 44, W, y + 44], fill=RULE, width=2)
text(12, y + 4, "FRIDAY IN UTC →", F(B, 12), MUT)
tl = [
    ("00:00", "Auckland: final\nvote count day"),
    ("09:37", "Zambia holds\nrate at 10.75%"),
    ("12:00", "Zelensky BBC\ninterview airs"),
    ("afternoon", "Wellington: NZ\nfinal result out"),
    ("all day", "US Black Friday\nstores open"),
    ("evening", "Brussels summit\nends, no deal"),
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
    ("$149.5bn", "US goods deficit\nOct (Census)"),
    ("65 / 130", "NZ coalition seats\n1 short (final)"),
    ("12,021", "Congo Ebola cases\n5,904 deaths"),
    ("$82.5bn", "US online spend\n1–22 Nov, +9.1%"),
    ("100,000", "UK veterans\ncontacted (MoD)"),
    ("4%", "eurozone inflation\n2× ECB target"),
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
     "Rheinmetall staff maintaining Kuwait air-defence kit died; a Kuwaiti and a Pakistani were hurt. Italy/Kuwait blame Iran; Tehran denies it.", "WaPo / CNN"),
    (2, "OCEANIA", "OFFICIAL", "65 / 130", "NZ final count: coalition one seat short, deadlock",
     "After 484,865 special votes, Luxon's bloc has 65 of 130 seats. Newcomer Opportunity (7 seats) holds the balance of power.", "AP / Reuters"),
    (3, "AMERICAS", "OFFICIAL", "$149.5bn", "US goods deficit widens as imports hit record",
     "October gap grew $14.4bn to $149.5bn; imports $365.3bn, highest since 1992, led by AI capital goods (+8.5%).", "Census / Reuters"),
    (4, "AMERICAS", "CONFIRMED", "$82.5bn", "Black Friday: basics join gifts in US carts",
     "Online spend 1–22 Nov hit $82.5bn (+9.1%); Adobe sees $12.9bn on the day. AI tools and war-driven costs steer baskets.", "AP / Adobe"),
    (5, "GLOBAL", "CONFIRMED", "12,021", "Congo Ebola passes 12,000 cases as fighting blocks aid",
     "12,021 cases, 5,904 deaths across 8 provinces; fastest-growing outbreak on record. Only 15% of new cases are known contacts.", "AP / WHO"),
    (6, "EUROPE", "CONFIRMED", "€45bn", "EU summit stalls on budget and Ukraine loan",
     "Merz wants all 27 behind a €45bn loan for Kyiv in 2027; Slovakia, Hungary, Czechia oppose. No budget deal by Friday.", "Guardian / Politico"),
    (7, "EUROPE", "CONFIRMED", "4%", "De Cos picked as next ECB president",
     "Spain's ex-governor to succeed Lagarde on 7 Feb with eurozone inflation at 4%, double target, and debt costs rising.", "AP / Bloomberg"),
    (8, "EUROPE", "CONFIRMED", "‘Strange’", "Zelensky: Trump–Putin ‘friendship’ is strange",
     "‘He's an aggressor, a killer — he can't be a friend,’ Zelensky told the BBC. Trump: ‘I want to make a deal.’", "BBC / AP"),
    (9, "GLOBAL", "CONFIRMED", "14", "Trading partners reject US tariff justification",
     "China, Japan, EU and others dispute Section 301 case on 14 economies (~half of world output). China faces 20%, could hit 40%.", "AP / FT"),
    (10, "ASIA", "REPORTED", "50,000", "North Korea reportedly suspends military aid to Russia",
     "Kyiv intel: missile/artillery deliveries paused; Pyongyang withholds nod to expand troops in Russia from 8,500 to 50,000.", "Telegraph / Reuters"),
    (11, "EUROPE", "CONFIRMED", "85 counts", "Duterte faces ICC trial from Monday at The Hague",
     "Ex-Philippine leader, 81, charged over 85 drug-war murders; 500+ victims represented, up to 30,000 deaths cited.", "BBC / Reuters"),
    (12, "AMERICAS", "OFFICIAL", "2019 law", "Canada top court largely upholds Quebec symbols ban",
     "Bill 21 bars teachers, police and judges from wearing religious symbols at work — first law of its kind in North America.", "BBC / AP"),
    (13, "MIDDLE EAST", "CONFIRMED", "10 killed", "Hamas weighs response after Israel kills 10 in Gaza",
     "Al-Hayya to consult factions; Netanyahu says ~80 militants killed in a month. Israel now controls ~two-thirds of Gaza.", "Reuters / BBC"),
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
cw, ch, gap = 330, 96, 6
for i, c in enumerate(CARDS[1:]):
    r, cc = divmod(i, 3)
    card(8 + cc * (cw + gap), gy + 84 + r * (ch + gap), cw, ch, c)

# ---------- map + region chips ----------
my = gy + 84 + 4 * (ch + gap) + 2
mh = 92
d.rectangle([8, my, 1016, my + mh], fill=(235, 240, 245), outline=(200, 195, 180))
text(16, my + 6, "WHERE FRIDAY HAPPENED — pins match card numbers", F(B, 12))
# crude world map blobs (x,y in map box)
mx0, my0, mw, mhh = 16, my + 24, 640, 62
blobs = [(30, 8, 150, 34), (70, 40, 120, 64), (200, 6, 330, 30), (230, 34, 300, 62),
         (330, 6, 560, 34), (430, 38, 540, 60), (545, 46, 630, 66)]
for (a, b, c2, e) in blobs:
    d.rounded_rectangle([mx0 + a, my0 + b, mx0 + c2, my0 + e], 10, fill=(195, 215, 190), outline=(150, 175, 150))
pins = {1: (365, 24), 2: (605, 52), 3: (80, 20), 4: (95, 24), 5: (265, 44), 6: (275, 18),
        7: (292, 20), 8: (330, 16), 9: (320, 30), 10: (540, 22), 11: (262, 16), 12: (70, 14), 13: (350, 28)}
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
text(cx, my + 40 + 3 * 20 + 2, "+ 19 briefs below, all regions", F(R, 8.5), MUT)

# ---------- also on friday ----------
ay = my + mh + 8
text(10, ay, "ALSO ON FRIDAY — 19 MORE VERIFIED BRIEFS", F(B, 13))
d.line([10, ay + 18, 1014, ay + 18], fill=RULE, width=2)
also = [
    "US jet disabled Pacific Archer; Iran Fri claims 2 tankers retaken (CENTCOM/AP)",
    "Mexico files formal complaint over DEA tip line (Reuters/AP)",
    "SAP confirms security incident; no customer-data evidence (Reuters)",
    "France slips into technical recession: Q3 GDP −0.2% (INSEE)",
    "US Air Force Cloud One platform breached by hackers (Reuters)",
    "Russian Libya convoy turns back after Benghazi sinking (Reuters)",
    "Britain contacts ~100,000 veterans on recall readiness (BBC)",
    "UNCTAD: global maritime trade growth 0% in 2026 (UN)",
    "Migrant boat off Canaries: 8 dead, ~100 aboard (Reuters)",
    "Johannesburg elects Mashaba mayor in ANC-backed deal (Reuters)",
    "Zambia central bank holds policy rate at 10.75% (Reuters)",
    "Fashion brands shift $254m of orders from Bangladesh (Reuters)",
    "Kenya doomsday cult leader convicted over 123 more deaths (BBC)",
    "Guinea-Bissau junta delays civilian rule until 2028 (BBC)",
    "Spain leaders make final pitch before Sunday snap vote (BBC)",
    "US storms: 100,000+ still without power; parade moved (BBC/AP)",
    "Sara Duterte rules out resigning: ‘betray 32.2m voters’ (press)",
    "Nepal–UNDP launch $49.94m glacial-flood project 2026–33 (press)",
    "Mexico seeks US talks on SpaceX launches: 25 → 456/yr (Reuters)",
]
colw = 500
for i, s in enumerate(also):
    cc, rr = divmod(i, 10)
    x = 10 + cc * (colw + 8)
    yy = ay + 22 + rr * 12
    text(x, yy, f"{14 + i}.", F(B, 8.5), (178, 34, 34))
    text(x + 26, yy, s, F(R, 8.5))

# ---------- date check footer ----------
fy = ay + 22 + 10 * 12 + 6
d.rectangle([0, fy, W, H], fill=INK)
text(12, fy + 5, "DATE CHECK — deliberately EXCLUDED (not 27 Nov):  US tariff proposal itself (25 Nov) • Kyiv strikes, 7 hurt (26 Nov) • Bank of Korea +25bp (26 Nov) •", F(B, 10), (255, 205, 80))
text(12, fy + 19, "Brazil inflation 0.22% (26 Nov) • Benghazi corvette sunk (22 Nov) • COP31 no pact (22 Nov) • NZ election day (7 Nov) • Thanksgiving landfall (26 Nov)", F(R, 10), (255, 255, 255))
text(12, fy + 34, "TAGS: OFFICIAL = authority's own statement/ruling  •  CONFIRMED = multiple outlets / primary source  •  REPORTED = single-source, attributed", F(R, 9), (200, 200, 200))
text(12, fy + 47, "SOURCES: Reuters, AP, BBC, FT, Guardian, Politico, Bloomberg, Census, INSEE, UNCTAD, WHO  •  All 32 stories first reported 27 Nov 2026 (local date)", F(R, 9), (200, 200, 200))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out), "bytes")

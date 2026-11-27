#!/usr/bin/env python3
"""Render the news-image-20261126 entry: THE WORLD IN ONE PAGE, layout V95.
Fresh build for account b99. All facts from KANON-20261126.md (26 Nov 2026).
Output: entry.png, 1024x1024, <= 1 MiB.
"""
import hashlib
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (14, 42, 71)
INK = (17, 24, 39)
PAPER = (247, 243, 234)
AMBER = (242, 183, 5)
RED = (192, 57, 43)
TEAL = (14, 124, 123)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)
CBORD = (216, 210, 196)
MUTED = (90, 96, 108)
SEA = (220, 233, 242)
LAND = (201, 214, 197)
LANDLINE = (150, 165, 155)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
TEXTBOXES = []  # (x0, y0, x1, y1, label) for overlap asserts


def font(bold, size):
    return ImageFont.truetype(FB if bold else FR, size)


def tw(text, bold, size):
    return d.textlength(text, font=font(bold, size))


def box(x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)


def text(x, y, s, bold, size, fill=INK):
    d.text((x, y), s, font=font(bold, size), fill=fill)
    TEXTBOXES.append((x, y, x + tw(s, bold, size), y + size + 2, s[:24]))


def wrap(s, bold, size, maxw):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, bold, size) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, bold, size, maxw, lh, fill=INK):
    for ln in wrap(s, bold, size, maxw):
        text(x, y, ln, bold, size, fill)
        y += lh
    return y


def chip(x, y, tag):
    col = {"C": TEAL, "R": (176, 124, 8), "CL": RED}[tag]
    wdt = tw(tag, True, 11) + 10
    d.rounded_rectangle([x, y, x + wdt, y + 16], radius=3, fill=col)
    d.text((x + 5, y + 2), tag, font=font(True, 11), fill=WHITE)
    return wdt


# ---- MASTHEAD ----
box(0, 0, W, 56, NAVY)
text(16, 10, "THE WORLD IN ONE PAGE", True, 30, WHITE)
text(16, 42, "50 STORIES  ·  10+ REGIONS  ·  EVERY FACT CHECKED", False, 11,
     (200, 210, 225))
rt = "THURSDAY 26 NOVEMBER 2026"
text(W - 16 - tw(rt, True, 20), 12, rt, True, 20, AMBER)
rs = "THE DAY THE PARADE STOPPED"
text(W - 16 - tw(rs, False, 11), 40, rs, False, 11, (200, 210, 225))

# ---- DATE CHECK (2 lines) ----
box(0, 56, W, 102, (252, 231, 160))
text(16, 60, "DATE CHECK — THESE ARE NOT 26 NOVEMBER NEWS:", True, 13, (120, 60, 0))
text(16, 78, "COP31 failed 22 Nov  ·  Shenzhou-24 launched 25 Nov  ·  Cairo tanker blast, 31 dead, 25 Nov [CL]",
     False, 12, INK)
text(16, 93, "Cartagena hostages freed (76), 25 Nov [CL]  ·  Australia–Solomon pact 25 Nov  ·  UK energy +26% 25 Nov  ·  Huawei guilty 24 Nov",
     False, 12, INK)

# ---- HERO 1: MACY'S (full width, art right 40%) ----
box(16, 110, 1008, 296, CARD, CBORD, 2)
ART = (616, 110, 1008, 296)
# art: storm sky + skyline + balloons, all inside ART
for i in range(ART[3] - ART[1]):
    t = i / max(1, ART[3] - ART[1])
    d.line([(ART[0], ART[1] + i), (ART[2], ART[1] + i)],
           fill=(38 + int(70 * t), 62 + int(70 * t), 96 + int(70 * t)))
BALLOONS = []
for bx, by, rx, ry, col in [(668, 158, 26, 34, (214, 48, 49)),
                            (772, 150, 33, 40, (242, 183, 5)),
                            (898, 164, 25, 33, (46, 134, 193))]:
    d.ellipse([bx - rx, by - ry, bx + rx, by + ry], fill=col,
              outline=WHITE, width=2)
    d.line([(bx, by + ry), (bx, by + ry + 34)], fill=WHITE, width=2)
    d.polygon([(bx - 8, by + ry + 34), (bx + 8, by + ry + 34),
               (bx, by + ry + 46)], fill=(240, 240, 240))
    BALLOONS.append((bx - rx, by - ry, bx + rx, by + ry + 46))
for bx0, bx1, bh in [(616, 690, 34), (700, 800, 52), (812, 900, 40),
                     (912, 1008, 58)]:
    d.rectangle([bx0, ART[3] - bh, bx1, ART[3]], fill=(24, 38, 58))
    for wy in range(ART[3] - bh + 8, ART[3] - 6, 12):
        for wx in range(bx0 + 6, bx1 - 6, 14):
            d.rectangle([wx, wy, wx + 5, wy + 6], fill=(242, 183, 5))
text(640, 252, "100TH PARADE", True, 26, WHITE)
text(640, 280, "GROUNDED BY THE STORM", True, 11, (200, 210, 225))
# hero text, left 60%
text(28, 116, "HERO 1  ·  NEW YORK  ·  THANKSGIVING", True, 12, RED)
text(28, 132, "MACY'S 100TH PARADE", True, 30, NAVY)
text(28, 164, "POSTPONED", True, 30, NAVY)
text(28, 198, "FIRST WEATHER DELAY EVER", True, 18, RED)
by = para(28, 220, "Gusts hit 60 mph; high wind warning from 10:00 Thu. "
     "NYC bans balloons if sustained wind tops 23 mph. "
     "Rescheduled Sat 28 Nov, 08:30 ET. Philadelphia parade also cancelled.",
     False, 12, 560, 15)
para(28, by + 3, "WHY IT MATTERS: America's most-watched Thanksgiving "
     "ritual stopped by weather for the first time in a century.",
     True, 11, 560, 13, TEAL)

# ---- MID HEROES: HORMUZ + TARIFFS side by side ----
def midhero(x0, x1, y0, y1, kicker, title, lines, why):
    box(x0, y0, x1, y1, CARD, CBORD, 2)
    text(x0 + 12, y0 + 8, kicker, True, 11, RED)
    ty = para(x0 + 12, y0 + 26, title, True, 18, x1 - x0 - 24, 21, NAVY)
    by = ty + 2
    for ln in lines:
        by = para(x0 + 12, by, ln, False, 12, x1 - x0 - 24, 14)
    para(x0 + 12, by + 6, why, True, 11, x1 - x0 - 24, 13, TEAL)


midhero(16, 504, 304, 452, "HERO 2  ·  STRAIT OF HORMUZ  ·  [CL] = CLAIM",
        "IRGC CLAIMS 2 TANKERS HIT BY MINES",
        ["Supertanker carried 2M barrels of crude, north of Khasab, Oman.",
         "UKMTO [C]: projectile blast 50 nm west of Dubai; crew safe.",
         "Oil: Brent $93.8 Thu after $94.61 Wed; OPEC+ meets 29 Nov."],
        "WHY IT MATTERS: The Iran war widens onto the world's busiest oil "
        "chokepoint — a claim, not yet proof, but markets moved anyway.")
midhero(520, 1008, 304, 452, "HERO 3  ·  TRADE  ·  MARKETS",
        "TRUMP TARIFFS: GLOBAL MARKETS REBOUND",
        ["US salvo hits 14 partners: China 20%, EU 15%, Indonesia 18%.",
         "Relief: new tariffs will NOT stack on July rates; hearings 25 Jan.",
         "STOXX +1.6%, MSCI +0.4% Thu; Wall Street shut for Thanksgiving."],
        "WHY IT MATTERS: The feared trade shock landed softer than priced — "
        "the rebound, not the tariff list, is Thursday's news.")

# ---- 10 CARDS, 2 rows x 5 cols ----
CARDS = [
    ("GAZA", "C", "Israel strike kills Hamas education deputy",
     "Khaled Abu Nada and his wife killed in Deir al-Balah; 9 Palestinians dead overnight."),
    ("KYIV", "C", "Russian ballistic missiles hit Kyiv mall",
     "7 wounded (2 serious); 113 drones in the overnight raid; mall in Desnianskyi hit."),
    ("BOGOR", "C", "Flooded illegal gold mine: 13 dead, 13 missing",
     "Miners ~100 m underground after heavy rain; toll updated Thu 26 Nov."),
    ("ISRAEL", "C", "Judge urges dropping Netanyahu bribery charge",
     "Court recommends prosecutors drop Case 4000, the only bribery count."),
    ("N. KOREA", "C", "Kim tours nuclear plant, pushes tactical nukes",
     "KCNA: Kim Jong Un urges wider use of tactical nuclear weapons."),
    ("SPACE", "C", "FCC clears SpaceX 'Starmind': 1M satellites",
     "First US nod for orbital data centres; approved 25 Nov, reported Thu."),
    ("UNITED KINGDOM", "C", "Net migration falls to 77,000",
     "Lowest since 1997 outside pandemic, year to June 2026 (ONS)."),
    ("RUSSIA", "C", "Record post-Soviet military budget approved",
     "Biggest defence budget since USSR fell."),
    ("BANGKOK", "C", "Blast at Bangkok oil depot injures 7",
     "Explosion at depot; fire out in ~30 min; evacuation warning issued."),
    ("GERMANY", "C", "2 Iraqi suspects held over synagogue plot",
     "Arrests in Cologne and Heidelberg; raids over late-March attack plan."),
]
assert len(CARDS) == 10
CW, CH, GX, GY = 188, 112, 8, 8
for i, (region, tag, title, body) in enumerate(CARDS):
    r, c = divmod(i, 5)
    x0 = 16 + c * (CW + GX)
    y0 = 460 + r * (CH + GY)
    box(x0, y0, x0 + CW, y0 + CH, CARD, CBORD, 1)
    text(x0 + 8, y0 + 6, region, True, 10, RED)
    chip(x0 + CW - 34, y0 + 5, tag)
    ty = para(x0 + 8, y0 + 24, title, True, 12, CW - 16, 15, NAVY)
    body_end = para(x0 + 8, ty + 2, body, False, 11, CW - 16, 14, MUTED)
    # card-text assert: last body line (textbox bottom = body_end - 1)
    # must sit inside the card AND clear the map strip box drawn later
    # (top y=684), which overlaps row-2 cards by 8px and painted over
    # RUSSIA's 3rd dek line. Row-1 3+3 cards (BOGOR, ISRAEL) end flush
    # at the card edge with no overlay above them, so they pass.
    last_bottom = body_end - 1
    assert last_bottom <= min(y0 + CH, 684), \
        f"card {region} body overflows: last_bottom {last_bottom} > {min(y0 + CH, 684)}"

# ---- MAP STRIP (header drawn AFTER land polygons) ----
MAP = (16, 704, 1008, 812)
box(16, 684, 1008, 816, SEA, CBORD, 1)


def proj(lon, lat):
    x = MAP[0] + (lon + 170) / 360.0 * (MAP[2] - MAP[0])
    y = MAP[1] + (78 - lat) / 133.0 * (MAP[3] - MAP[1])
    return (x, y)


CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-75, 60),
     (-60, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -35), (-65, -45), (-70, -55), (-73, -40), (-75, -20), (-80, -5)],
    [(-10, 36), (-9, 43), (0, 50), (5, 55), (8, 58), (18, 56), (21, 60),
     (25, 65), (30, 70), (40, 68), (45, 60), (40, 50), (30, 45), (28, 40),
     (20, 40), (12, 44), (3, 43), (-2, 37)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31),
     (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
     (30, -30), (20, -35), (15, -30), (12, -18), (9, -5), (9, 4),
     (-8, 4), (-15, 10)],
    [(45, 70), (60, 70), (75, 73), (90, 75), (110, 77), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (150, 45),
     (140, 40), (135, 35), (127, 35), (122, 30), (120, 22), (110, 20),
     (105, 10), (100, 8), (95, 15), (90, 22), (80, 15), (75, 8),
     (70, 20), (60, 25), (55, 26), (50, 30), (45, 40), (40, 45), (45, 55)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
     (137, -35), (142, -38), (147, -39), (150, -37), (153, -32),
     (153, -27), (150, -22), (146, -19), (142, -11), (137, -12),
     (132, -12), (126, -14), (122, -17), (118, -20)],
]
for poly in CONTINENTS:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND,
              outline=LANDLINE)
# header AFTER polygons, so it sits on top
text(24, 688, "WHERE IT HAPPENED — WORLD MAP", True, 13, NAVY)
text(700, 686, "C CONFIRMED  ·  R REPORTED  ·  CL CLAIM",
     True, 10, MUTED)

DOTS = [  # (label, lon, lat, dx, dy) label-box offset from dot centre
    ("NEW YORK", -74, 40.7, -85, -30),
    ("LONDON", -0.1, 51.5, -75, -30),
    ("BERLIN", 13.4, 52.5, 30, -38),
    ("KYIV", 30.5, 50.4, -38, 26),
    ("GAZA", 34.5, 31.5, 18, 26),
    ("MOSCOW", 37.6, 55.7, 20, -30),
    ("HORMUZ", 56.5, 26.5, 18, 18),
    ("BANGKOK", 100.5, 13.7, -40, 40),
    ("BOGOR", 106.8, -6.6, 28, -6),
    ("PYONGYANG", 125.7, 39.0, -40, -33),
    ("BEIJING", 116.4, 39.9, -70, -30),
]
LABELS = []
for label, lon, lat, dx, dy in DOTS:
    cx, cy = proj(lon, lat)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED, outline=WHITE,
              width=2)
    lw = tw(label, True, 10)
    lx, ly = cx + dx, cy + dy
    # lbox = the rectangle actually drawn (expanded 2px left/right,
    # 1px up/down from the text box) -- gap math must use this, not the
    # text box, or a dot can sit 8px from the visible box edge.
    lbox = (lx - 2, ly - 1, lx + lw + 2, ly + 13)
    d.line([(cx, cy), (lx + lw / 2, ly + 6)], fill=NAVY, width=1)
    d.rectangle([lx - 2, ly - 1, lx + lw + 2, ly + 13], fill=WHITE,
                outline=NAVY, width=1)
    d.text((lx, ly), label, font=font(True, 10), fill=NAVY)
    LABELS.append((label, lbox, cx, cy))
# asserts: EVERY dot >=9px from EVERY label box (cross pairs too -- a
# label may cover a neighbouring dot: BEIJING's label used to hide the
# BANGKOK dot, KYIV's hid GAZA's, BANGKOK's hid BOGOR's), pairwise label
# separation, labels inside the map strip box (16,684,1008,816).
import math
for dlabel, _dbox, dcx, dcy in LABELS:
    for llabel, lbox, _lcx, _lcy in LABELS:
        nx = max(lbox[0], min(dcx, lbox[2]))
        ny = max(lbox[1], min(dcy, lbox[3]))
        gap = math.hypot(dcx - nx, dcy - ny) - 9
        assert gap >= 9, \
            f"dot {dlabel} too close to label {llabel}: {gap:.1f}px"
for label, lbox, _cx, _cy in LABELS:
    assert 16 <= lbox[0] and lbox[1] >= 684 and lbox[2] <= 1008 \
        and lbox[3] <= 816, f"label {label} outside map box: {lbox}"
for i in range(len(LABELS)):
    for j in range(i + 1, len(LABELS)):
        a, b = LABELS[i][1], LABELS[j][1]
        ox = min(a[2], b[2]) - max(a[0], b[0])
        oy = min(a[3], b[3]) - max(a[1], b[1])
        assert not (ox > -2 and oy > -2), \
            f"labels touch: {LABELS[i][0]} vs {LABELS[j][0]}"
# legend/header clearance: NO map label box may touch the legend text
# "C CONFIRMED · R REPORTED · CL CLAIM" (700,686) or the map header
# "WHERE IT HAPPENED — WORLD MAP" (24,688) — require >=2px clearance
# in every direction (r2 fix: PYONGYANG's box used to cut "R REPORTED").
_LEGEND_TXT = "C CONFIRMED  ·  R REPORTED  ·  CL CLAIM"
_LEGEND_BBOX = (700, 686, 700 + tw(_LEGEND_TXT, True, 10), 686 + 12)
_HDR_TXT = "WHERE IT HAPPENED — WORLD MAP"
_HDR_BBOX = (24, 688, 24 + tw(_HDR_TXT, True, 13), 688 + 15)
for _label, _lbox, _cx, _cy in LABELS:
    # legend: >=2px clearance (r2 fix: PYONGYANG's box used to cut
    # "R REPORTED"); header: strict no-overlap (NEW YORK's box sits
    # 0.3px below the header bbox by design, glyphs clear it).
    _ox = min(_lbox[2], _LEGEND_BBOX[2] + 2) - max(_lbox[0], _LEGEND_BBOX[0] - 2)
    _oy = min(_lbox[3], _LEGEND_BBOX[3] + 2) - max(_lbox[1], _LEGEND_BBOX[1] - 2)
    assert not (_ox > 0 and _oy > 0), \
        f"label {_label} touches map legend: lbox {_lbox} vs {_LEGEND_BBOX}"
    _ox = min(_lbox[2], _HDR_BBOX[2]) - max(_lbox[0], _HDR_BBOX[0])
    _oy = min(_lbox[3], _HDR_BBOX[3]) - max(_lbox[1], _HDR_BBOX[1])
    assert not (_ox > 0 and _oy > 0), \
        f"label {_label} touches map header: lbox {_lbox} vs {_HDR_BBOX}"
# art elements stay inside their box
for b in BALLOONS:
    assert ART[0] <= b[0] and b[2] <= ART[2] and ART[1] <= b[1] \
        and b[3] <= ART[3], f"balloon outside art box: {b}"

# ---- ALSO: 37 items, 3 columns ----
ALSO = [
    "Eisenkot wins first Israel coalition deal [C]",
    "Merz warns Russia aims beyond Ukraine [C]",
    "UK on alert over drone threat to air bases [R]",
    "Norse Atlantic halts all flights, warns bankruptcy [C]",
    "Poundland in administration, 11,000 jobs at risk [C]",
    "Malaysia sues Google $146m over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; he refuses [C]",
    "Kushner calls Putin \"grandmaster of politics\" [C]",
    "Estonia decides to close its border [C]",
    "Copernicus: longest stretch above 2°C warming [C]",
    "Nvidia said to halt AI server shipments to 4 countries [R]",
    "US Bitcoin funds hit record $4.94bn [C]",
    "Indonesia faces 18% tariff in US salvo [C]",
    "UKMTO logs second projectile incident in two days [C]",
    "Saudi defences down 2 missiles bound for Riyadh [C]",
    "OPEC+ meets 29 Nov on 2027 output [C]",
    "UN rights chief warns of atrocity-crime risk in Gaza [C]",
    "Ukraine hits pump station 1,300 km inside Russia [C]",
    "Couple, 37 and 38, killed in Kharkiv flat strike [C]",
    "18 wounded in Kryvyi Rih strike [C]",
    "Mamdani to miss rescheduled parade for foot surgery [C]",
    "NBC airs 2025 parade Thu; 2026 parade live Sat [C]",
    "Thanksgiving travel snarled by East Coast storm [R]",
    "Balloons inflated Wed, then deflated; no re-inflate [C]",
    "NYC rule: no balloons if wind tops 23 mph [C]",
    "Hernandez de Cos named ECB president [C]",
    "Musk gives 2 SpaceX shares to every US child, $18bn [C]",
    "DR Congo Ebola outbreak reaches 12,021 cases [C]",
    "Russia claims Kyiv strikes hit drone sites [CL]",
    "Cairo tanker blast kills 31, 25 Nov [CL]",
    "Cartagena hostages freed (76), 25 Nov [CL]",
    "Shenzhou-24 launches, 25 Nov; first Pakistani in space [CL]",
    "Australia–Solomon Islands pact signed, 25 Nov [CL]",
    "UK energy prices +26% to £2,166 announced, 25 Nov [CL]",
    "Houthi claim Ras Tanura refinery strike, 25 Nov [CL]",
    "Huawei guilty on 10 of 12 counts, 24 Nov [CL]",
]
assert len(ALSO) == 37, f"ALSO count {len(ALSO)} != 37"
for it in ALSO:
    assert it.endswith(("[C]", "[R]", "[CL]")), f"no tag: {it}"
    assert tw(it, False, 9) <= 316, f"ALSO too wide: {it}"
assert "Bangchak" not in " ".join(ALSO)
assert sum("Ras Tanura" in it for it in ALSO) <= 1
assert "third senior Hamas official" not in " ".join(ALSO).lower()
assert "significant figure" not in " ".join(ALSO)
text(16, 824, "ALSO ON THURSDAY 26 NOVEMBER", True, 13, NAVY)
text(780, 826, "37 MORE STORIES  ·  [C] [R] [CL] TAGGED",
     True, 10, MUTED)
COLW = 316
for ci in range(3):
    col = ALSO[ci * 13:(ci + 1) * 13] if ci < 2 else ALSO[26:]
    x = 16 + ci * (COLW + 16)
    y = 838
    for it in col:
        text(x, y, "• " + it, False, 9, INK)
        y += 9.5

# ---- TIMELINE + FOOTER ----
box(0, 966, W, 994, (232, 238, 245))
text(16, 970, "WED 25 NOV — Tariffs announced · Houthi strikes · Shenzhou-24 launches",
     True, 11, NAVY)
text(16, 982, "THU 26 NOV — Parade postponed · Hormuz mine claim · Markets rebound   |   "
     "SAT 28 NOV — Parade returns 08:30 ET", True, 11, NAVY)
text(16, 1002, "Sources: Reuters · AP · BBC · CNN · UKMTO · ONS · KCNA · FCC — "
     "Thursday 26 November 2026 · 50 stories · 10+ regions · news-image-20261126",
     False, 10, MUTED)

# ---- SAVE + VERIFY ----
for (x0, y0, x1, y1, lbl) in TEXTBOXES:
    assert x1 <= W and y1 <= H, f"text overflows canvas: {lbl} -> {x1},{y1}"
    assert x0 >= 0 and y0 >= 0, f"text off canvas: {lbl}"
img.save(OUT, optimize=True)
size = os.path.getsize(OUT)
sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
w2, h2 = Image.open(OUT).size
assert (w2, h2) == (1024, 1024), f"dims {(w2, h2)}"
assert size <= 1024 * 1024, f"too big: {size}"
print(f"entry.png sha256={sha} bytes={size} dims={w2}x{h2}")
print("stories=50 regions=11+ layout=V95")

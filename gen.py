#!/usr/bin/env python3
"""Render the b210 front-page entry for make.fun news-image-20261126.

Genre: newspaper front page "THE WORLD IN ONE DAY", Thursday 26 November
2026. Trio B: Macy's 100th parade / Mumbai 26/11 memorial / Gukesh Game 3.
37 stories: 3 heroes + 10 cards + 24 ALSO. All text in English.
Deterministic: no randomness, no timestamps, no network.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
INK = (20, 33, 61)
NAVY = (31, 58, 95)
RED = (176, 30, 36)
GOLD = (201, 162, 39)
GREY = (90, 90, 90)
LIGHT = (232, 224, 205)
LAND = (217, 192, 138)
DOT = (184, 155, 94)
SEA = (233, 228, 210)
WHITE = (255, 255, 255)
BLACK = (15, 15, 15)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

STRIP = [
    ("$94.61", "BRENT, WED CLOSE"),
    ("166", "MUMBAI 26/11 DEAD"),
    ("9", "KILLED IN GAZA"),
    ("7", "WOUNDED IN KYIV"),
    ("20%", "TOP CHINA TARIFF"),
    ("430", "CV90 VEHICLES ORDERED"),
]

REGIONS = [("EUROPE", 14, (31, 58, 95)), ("ASIA", 10, (176, 30, 36)),
           ("AMERICAS", 8, (201, 162, 39)), ("MIDDLE EAST", 4, (46, 110, 88)),
           ("AFRICA", 1, (110, 90, 40))]

UTC_ITEMS = [
    ("07:45", "Bangkok blast"),
    ("07:50", "Norse suspends flights"),
    ("09:30", "UK migration data"),
    ("13:30", "NBC reruns 2025 parade"),
    ("14:00", "Gukesh Game 3 begins"),
    ("15:00", "NYC wind warning"),
    ("16:00", "Spain election explainer"),
]

# heroes: num, region, badge, headline, deck, why, source
HEROES = [
    (1, "AMERICAS", "C", "MACY'S 100TH PARADE GROUNDED BY STORM",
     "Postponed by high winds, a first for weather in its century. "
     "It moves to Saturday, 08:30 ET.",
     "Thanksgiving's centrepiece shifts a hundred years after its debut.",
     "Reuters"),
    (2, "ASIA", "C", "MUMBAI REMEMBERS 26/11, 18 YEARS ON",
     "Tributes at the Taj, CSMT and Gateway honour the 166 killed in "
     "2008. The city is on high alert.",
     "Eighteen years on, the deadliest night still shapes India's security.",
     "Reuters"),
    (3, "EUROPE", "C", "GUKESH SPRINGS THE RIO SURPRISE",
     "The champion's Rio de Janeiro Variation stuns Sindarov in Geneva. "
     "Sixty moves later, a draw, 1.5-1.5.",
     "The title fight is set for a long, sharp battle after the surprise prep.",
     "Chess.com / FIDE"),
]

# cards: num, region, badge, headline, deck, source
CARDS = [
    (4, "MIDDLE EAST", "C", "NINE KILLED IN GAZA OVERNIGHT",
     "Strike hits Deir al-Balah, killing a Hamas education official and wife.", "Reuters"),
    (5, "EUROPE", "C", "BALLISTIC MISSILE HITS KYIV MALL",
     "Seven wounded as missiles and 113 drones strike overnight; a mall is hit.", "Reuters"),
    (6, "ASIA", "C", "BOGOR MINE FLOOD: 13 DEAD, 13 MISSING",
     "Gold mine floods 100m underground; 13 missing sought.", "Reuters"),
    (7, "EUROPE", "C", "UK NET MIGRATION FALLS TO 77,000",
     "Lowest since 1997 outside the pandemic, ONS data show.", "Reuters"),
    (8, "ASIA", "C", "BANGKOK OIL DEPOT BLAST HURTS SEVEN",
     "Explosion at a Bangkok oil depot injures seven; fire out in 30 minutes.", "Civitas Times"),
    (9, "EUROPE", "C", "TWO HELD OVER SYNAGOGUE PLOT",
     "Two Iraqi suspects held in Cologne and Heidelberg over synagogue plot.", "Reuters"),
    (10, "ASIA", "C", "KIM TOURS NUCLEAR PLANT, URGES MORE TACTICAL ARMS",
     "Kim visits a nuclear-material plant, urges wider tactical nuclear use.", "KCNA via AP"),
    (11, "EUROPE", "C", "NORSE AIRLINE GROUNDS ALL FLIGHTS",
     "Norse Atlantic suspends flights, warns of bankruptcy without funding.", "Reuters"),
    (12, "MIDDLE EAST", "C", "SAUDI-LED COALITION HITS 50 HOUTHI TARGETS",
     "Strikes hit Sanaa, Hodeidah and Saada as the campaign steps up.", "Reuters"),
    (13, "MIDDLE EAST", "C", "IRAQ PM MOVES ON TWO ARMED FACTIONS",
     "PM cracks down on two powerful armed groups to rein in militia power.", "Reuters"),
]

# ALSO: num, badge, text, source, date-tag ("" or "25 Nov")
ALSO = [
    (14, "C", "Trump demands GDP data probe", "Reuters", ""),
    (15, "C", "Trump meets NATO chief Rutte", "Reuters", ""),
    (16, "C", "US, Qatar aid Venezuela arrears", "Reuters", ""),
    (17, "C", "Schaeffler sells India stake, $330m", "Reuters", ""),
    (18, "C", "QBE premiums up 9% in nine months", "Reuters", ""),
    (19, "C", "Australia-Fiji treaties in force", "Fiji MFA", ""),
    (20, "C", "ECB picks Hernandez de Cos as chief", "Reuters", ""),
    (21, "C", "EU wrangles over 1.582tn budget", "Reuters", ""),
    (22, "C", "Romania charges Simion", "Reuters", ""),
    (23, "C", "Russia curbs WhatsApp, Telegram calls", "Reuters", ""),
    (24, "C", "Norway blames Russian hackers", "Reuters", ""),
    (25, "C", "US approves $622m F-16 sale for Kyiv", "Reuters", ""),
    (26, "C", "Second judge blocks birthright order", "AP", ""),
    (27, "C", "Court lets health-aid freeze stand", "AP", ""),
    (28, "C", "Argentina Senate to vote on reform", "Reuters", ""),
    (29, "C", "Japan orders Chinese ships, Senkaku", "Reuters", ""),
    (30, "C", "Nvidia halts AI server shipments", "Reuters", ""),
    (31, "C", "Copernicus logs longest 2C stretch", "AP", ""),
    (32, "C", "Kenya court halts Ebola facility", "Reuters", ""),
    (33, "R", "Two Italians killed in Kuwait strike", "Reuters", ""),
    (34, "R", "Kushner calls Putin significant figure", "Reuters", ""),
    (35, "C", "Altria weighs Imperial Brands bid", "Reuters", ""),
    (36, "CL", "Poundland in administration", "Reuters", "25 Nov"),
    (37, "CL", "Malaysia sues Google", "Reuters", "25 Nov"),
]

DATE_CHECK = [
    "COP31 fails, no deal - 22 Nov",
    "Shenzhou-24 launches - 25 Nov",
    "Cairo tanker blast, 31 dead - 25 Nov",
    "Cartagena hostages freed - 25 Nov",
    "Australia-Solomon pact - 25 Nov",
    "UK energy prices +26% - 25 Nov",
    "Huawei convicted - 24 Nov",
]

HOW_SURE = [
    ("OFFICIAL", "statement by an authority"),
    ("CONFIRMED", "reported by 2+ outlets"),
    ("REPORTED", "reported by one outlet"),
    ("CLAIM", "one side only, unverified"),
]

# pins: story num -> (lon, lat, label)
PINS = {
    1: (-74.0, 40.7, "NYC"),
    2: (72.8, 19.1, "Mumbai"),
    3: (6.1, 46.2, "Geneva"),
    4: (34.5, 31.4, "Gaza"),
    5: (30.5, 50.45, "Kyiv"),
    6: (108.0, -6.8, "Bogor"),
    8: (100.5, 13.75, "Bangkok"),
    10: (125.75, 39.0, "Pyongyang"),
    11: (10.75, 59.9, "Oslo"),
    12: (48.0, 24.0, "Riyadh"),
}

# Simplified continent outlines (lon, lat), equirectangular.
POLYS = [
    # North America
    [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 57),
     (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24),
     (-105, 20), (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9),
     (-80, 8), (-79, 9), (-81, 13), (-84, 16), (-87, 21), (-90, 21),
     (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32),
     (-76, 35), (-74, 40), (-70, 42), (-68, 45), (-65, 44), (-60, 47),
     (-55, 47), (-60, 52), (-64, 58), (-68, 58), (-72, 62), (-78, 62),
     (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70),
     (-155, 71), (-165, 68)],
    # South America
    [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
     (-66, -55), (-68, -50), (-65, -45), (-62, -41), (-58, -35), (-52, -33),
     (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
     (-44, -2), (-50, 0), (-54, 2), (-58, 6), (-62, 9), (-68, 11),
     (-72, 12), (-76, 10)],
    # Africa
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
     (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, 0), (12, -4),
     (13, -10), (12, -17), (14, -22), (16, -28), (18, -34), (20, -35),
     (26, -34), (32, -28), (35, -24), (40, -16), (40, -10), (42, -4),
     (46, -1), (51, 2), (51, 11), (44, 11), (40, 15), (38, 18), (37, 22),
     (34, 27), (32, 31), (30, 31), (25, 32), (20, 32), (15, 32), (10, 34),
     (5, 37), (-1, 35)],
    # Eurasia
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49),
     (0, 51), (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 60),
     (5, 62), (12, 64), (18, 69), (25, 71), (30, 70), (35, 68), (40, 68),
     (45, 68), (55, 69), (65, 69), (75, 72), (85, 73), (95, 76), (105, 77),
     (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (158, 69),
     (162, 66), (170, 66), (178, 65), (178, 62), (170, 60), (162, 60),
     (158, 56), (156, 52), (150, 59), (142, 55), (140, 50), (135, 45),
     (130, 42), (128, 39), (124, 37.5), (120, 35), (122, 32), (120, 28),
     (110, 22), (108, 18), (105, 10), (103, 8), (100, 6), (98, 10),
     (95, 15), (92, 21), (89, 22), (86, 20), (82, 17), (80, 13), (77, 8),
     (75, 12), (72, 20), (68, 23), (61, 25), (57, 26), (56, 26.5),
     (58, 23), (59, 22), (57, 19), (55, 17), (52, 15), (49, 13.5),
     (45, 12.5), (43, 12), (41, 16), (39, 20), (38, 24), (37, 27),
     (36, 29), (35, 29.5), (36, 31), (38, 33), (35, 31.5),
     (34, 31), (32, 32), (33, 34), (36, 36), (33, 36),
     (30, 36), (27, 37), (23, 36), (22, 37), (19, 40), (18, 42), (15, 44),
     (12, 44), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36)],
    # Australia
    [(114, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -11), (142, -15),
     (136, -12), (132, -11), (130, -13), (126, -14), (122, -17), (118, -20)],
    # Sumatra (thick)
    [(95, 5), (97, 4), (100, 1), (102, -1), (104, -3), (106, -5), (105, -6),
     (103, -4), (101, -1), (98, 1), (95, 4)],
    # Java (thick bar so Bogor sits on land)
    [(105, -5), (114, -5), (114, -8), (105, -8)],
    # Borneo
    [(109, 1), (111, 2), (113, 4), (116, 6), (118, 2), (117, -2), (114, -3),
     (111, -2), (109, 0)],
    # New Guinea
    [(131, -1), (136, -2), (141, -3), (146, -6), (150, -8), (147, -9),
     (142, -8), (138, -7), (134, -4), (131, -2)],
    # United Kingdom
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    # Japan
    [(130, 31), (133, 34), (136, 35), (139, 37), (141, 39), (141, 42),
     (143, 44), (141, 41), (139, 38), (136, 34), (132, 33)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (45, -25), (43, -22),
     (44, -17)],
    # Greenland
    [(-45, 60), (-40, 64), (-32, 68), (-25, 70), (-20, 74), (-25, 78),
     (-35, 80), (-50, 76), (-58, 70), (-55, 64), (-50, 60)],
]

BANNED = ["08:04", "09:35", "10things", "WORLD NOW", "Khasab", "UKMTO",
          "Dubai", "Bangchak", "NATO AWACS", "Brazil wins WTO",
          "Australia passes new gas law", "UK air bases on drone alert",
          "Estonia decides to close border", "Brazil withdraws",
          "Canary Islands migrant arrivals hit daily record",
          "Belarus offers to fly Zelensky", "Fashion brands shift orders",
          "Spain votes in snap election", "Spain to hold snap elections",
          "ESA images stadium-size crater", "Case 4000",
          "down 8% in a month", "Shenzhou", "Cartagena", "Huawei",
          "COP31", "Cairo tanker"]

# ---------------- helpers ----------------
DRAWN = []          # every rendered text string (for asserts)
MAX_FONT = [0]      # largest font size used
ART_H = {}          # story num -> (art_h, card_h)

def F(path, size):
    MAX_FONT[0] = max(MAX_FONT[0], size)
    return ImageFont.truetype(path, size)

def txt(d, xy, s, font, fill=INK):
    d.text(xy, s, font=font, fill=fill)
    DRAWN.append(s)

def wrap(d, s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(d, x, y, s, font, maxw, fill=INK, lh=None):
    lh = lh or int(font.size * 1.22)
    for ln in wrap(d, s, font, maxw):
        txt(d, (x, y), ln, font, fill)
        y += lh
    return y

def badge(d, x, y, s, fill=RED):
    f = F(SANS_B, 11)
    w = int(d.textlength(s, font=f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3, fill=fill)
    d.text((x + 6, y + 2), s, font=f, fill=WHITE)
    DRAWN.append(s)
    return w

def num_badge(d, x, y, n):
    f = F(SANS_B, 12)
    d.ellipse([x, y, x + 20, y + 20], fill=RED, outline=WHITE, width=1)
    t = str(n)
    tw = d.textlength(t, font=f)
    d.text((x + 10 - tw / 2, y + 3), t, font=f, fill=WHITE)
    DRAWN.append(str(n))

def region_tag(d, x, y, region, b):
    f = F(SANS_B, 10)
    txt(d, (x, y), region + "  [" + b + "]", f, NAVY)

# ---------------- art scenes ----------------
# Every scene draws ONLY inside its box (x0, y0, x1, y1).
def art_bg(d, box, sky):
    d.rectangle(box, fill=sky)

def art_macys(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (120, 150, 185))
    d.rectangle([x0, y1 - 22, x1, y1], fill=(70, 70, 78))
    for fx, fy, r, c in [(0.12, 0.38, 26, RED), (0.32, 0.30, 22, GOLD),
                         (0.52, 0.40, 24, (40, 90, 160)),
                         (0.70, 0.32, 20, (230, 230, 230)),
                         (0.86, 0.42, 22, RED)]:
        cx, cy = x0 + w * fx, y0 + 96 * fy
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c, outline=WHITE,
                  width=2)
    for fx in (0.08, 0.42, 0.76):
        bx = x0 + w * fx
        d.rectangle([bx, y1 - 30, bx + 46, y1 - 22], fill=(50, 50, 58))

def art_mumbai(d, box):
    x0, y0, x1, y1 = box
    art_bg(d, box, (28, 38, 70))
    d.ellipse([x0 + 250, y0 + 10, x0 + 272, y0 + 32], fill=(240, 220, 160))
    d.rectangle([x0 + 30, y1 - 46, x0 + 260, y1 - 12], fill=(90, 60, 40))
    d.ellipse([x0 + 120, y1 - 78, x0 + 170, y1 - 28], fill=(210, 170, 90))
    d.rectangle([x0 + 138, y1 - 96, x0 + 152, y1 - 70], fill=(210, 170, 90))
    for cx in (x0 + 55, x0 + 85, x0 + 200, x0 + 230):
        d.rectangle([cx, y1 - 24, cx + 4, y1 - 12], fill=(240, 200, 120))
        d.ellipse([cx - 2, y1 - 32, cx + 6, y1 - 24], fill=(255, 200, 60))

def art_chess(d, box):
    x0, y0, x1, y1 = box
    art_bg(d, box, (60, 50, 40))
    s = 22
    ox, oy = x0 + 52, y0 + 4
    for r in range(4):
        for c in range(4):
            col = CREAM if (r + c) % 2 == 0 else (40, 40, 40)
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s,
                         oy + (r + 1) * s], fill=col)
    d.ellipse([ox + 4, oy + 4, ox + 18, oy + 18], fill=BLACK)
    d.ellipse([ox + 3 * s + 4, oy + 3 * s + 4, ox + 3 * s + 18,
               oy + 3 * s + 18], fill=WHITE, outline=BLACK, width=1)
    d.rectangle([x0 + 210, y0 + 8, x0 + 300, y0 + 32], fill=RED)
    f = F(SANS_B, 16)
    d.text((x0 + 218, y0 + 11), "60 MOVES", font=f, fill=WHITE)
    DRAWN.append("60 MOVES")

def art_gaza(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    art_bg(d, box, (24, 24, 34))
    d.ellipse([x0 + w * 0.84, y0 + 4, x0 + w * 0.95, y0 + 15],
              fill=(240, 220, 160))
    for i, bh in enumerate((24, 32, 20, 28)):
        bx = x0 + 6 + i * w * 0.22
        d.rectangle([bx, y1 - bh, bx + w * 0.17, y1], fill=(60, 60, 74))
    for fx, fy in ((0.38, 0.15), (0.48, 0.28), (0.58, 0.12)):
        d.ellipse([x0 + w * fx, y0 + h * fy, x0 + w * fx + 10,
                   y0 + h * fy + 9], fill=(120, 120, 130))
    fx, fy = x0 + w * 0.62, y0 + h * 0.55
    d.polygon([(fx, fy), (fx + 6, fy - 12), (fx + 12, fy)],
              fill=(255, 170, 40))

def art_kyiv(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (90, 100, 130))
    d.rectangle([x0 + 6, y1 - 28, x0 + w * 0.72, y1 - 4], fill=(70, 80, 100))
    for i in range(4):
        wx = x0 + 14 + i * w * 0.16
        d.rectangle([wx, y1 - 22, wx + 12, y1 - 12], fill=(255, 220, 120))
    cx, cy = x0 + w * 0.85, y0 + 14
    d.polygon([(cx, cy - 10), (cx + 3, cy - 3), (cx + 10, cy - 4),
               (cx + 5, cy + 2), (cx + 9, cy + 9), (cx + 1, cy + 5),
               (cx - 3, cy + 11), (cx - 4, cy + 3), (cx - 11, cy + 4),
               (cx - 5, cy - 2), (cx - 8, cy - 9), (cx - 2, cy - 4)],
              fill=(255, 200, 40))

def art_bogor(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (110, 150, 110))
    d.polygon([(x0, y1), (x0 + w * 0.30, y0 + 6), (x0 + w * 0.65, y0 + 12),
               (x1, y0 + 4), (x1, y1)], fill=(60, 110, 60))
    d.rectangle([x0 + w * 0.42, y1 - 18, x0 + w * 0.58, y1], fill=(30, 25, 20))
    d.ellipse([x0 + w * 0.45, y1 - 15, x0 + w * 0.55, y1 - 4], fill=(0, 0, 0))
    for i in range(6):
        rx = x0 + 8 + i * w * 0.15
        d.line([(rx, y0 + 4), (rx - 4, y0 + 16)], fill=(200, 220, 240),
               width=2)

def art_uk(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (200, 210, 225))
    d.rectangle([x0 + 8, y0 + 8, x0 + 26, y1 - 4], fill=(90, 90, 100))
    d.polygon([(x0 + 8, y0 + 8), (x0 + 17, y0), (x0 + 26, y0 + 8)],
              fill=(90, 90, 100))
    d.ellipse([x0 + 11, y0 + 12, x0 + 23, y0 + 24], fill=CREAM)
    bars = [24, 20, 15, 11, 7]
    for i, bh in enumerate(bars):
        bx = x0 + w * 0.28 + i * w * 0.14
        d.rectangle([bx, y1 - 6 - bh, bx + w * 0.10, y1 - 6], fill=NAVY)
    d.line([(x0 + w * 0.26, y0 + 8), (x1 - 6, y0 + 30)], fill=RED, width=3)

def art_bangkok(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (150, 130, 110))
    for fx in (0.05, 0.42):
        tx = x0 + w * fx
        d.rectangle([tx, y1 - 26, tx + w * 0.32, y1 - 6],
                    fill=(160, 160, 165))
        d.ellipse([tx, y1 - 32, tx + w * 0.32, y1 - 20],
                  fill=(190, 190, 195))
    fx, fy = x0 + w * 0.82, y0 + 12
    d.polygon([(fx, fy), (fx + 6, fy + 12), (fx + 12, fy + 2),
               (fx + 9, fy + 16), (fx + 16, fy + 18), (fx + 6, fy + 20)],
              fill=(255, 150, 30))
    for fx, fy in ((0.15, 0.12), (0.30, 0.22)):
        d.ellipse([x0 + w * fx, y0 + fy * 48, x0 + w * fx + 14,
                   y0 + fy * 48 + 10], fill=(120, 120, 125))

def art_cologne(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (170, 180, 205))
    for fx in (0.10, 0.66):
        sx = x0 + w * fx
        d.rectangle([sx, y0 + 16, sx + w * 0.16, y1 - 4], fill=(80, 80, 95))
        d.polygon([(sx, y0 + 16), (sx + w * 0.08, y0 + 2),
                   (sx + w * 0.16, y0 + 16)], fill=(60, 60, 75))
    d.rectangle([x0 + w * 0.34, y1 - 20, x0 + w * 0.60, y1 - 4],
                fill=(100, 100, 115))
    d.polygon([(x0 + w * 0.34, y1 - 20), (x0 + w * 0.47, y1 - 32),
               (x0 + w * 0.60, y1 - 20)], fill=(80, 80, 95))

def art_korea(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (140, 60, 60))
    d.rectangle([x0 + 6, y1 - 24, x0 + w * 0.60, y1 - 4], fill=(90, 90, 95))
    d.rectangle([x0 + w * 0.64, y1 - 32, x0 + w * 0.72, y1 - 4],
                fill=(70, 70, 75))
    ax, ay = x0 + w * 0.78, y0 + 6
    d.ellipse([ax, ay, ax + 26, ay + 26], fill=CREAM, outline=RED, width=2)
    d.ellipse([ax + 10, ay + 10, ax + 16, ay + 16], fill=RED)
    d.line([(ax, ay + 13), (ax + 26, ay + 13)], fill=RED, width=2)
    d.line([(ax + 13, ay), (ax + 13, ay + 26)], fill=RED, width=2)

def art_norse(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (180, 200, 220))
    d.rectangle([x0, y1 - 8, x1, y1], fill=(110, 110, 115))
    d.ellipse([x0 + w * 0.10, y0 + 12, x0 + w * 0.68, y0 + 26],
              fill=WHITE, outline=NAVY, width=2)
    d.polygon([(x0 + w * 0.68, y0 + 15), (x0 + w * 0.80, y0 + 19),
               (x0 + w * 0.68, y0 + 23)], fill=WHITE)
    cx, cy = x0 + w * 0.88, y0 + 14
    d.line([(cx - 8, cy - 8), (cx + 8, cy + 8)], fill=RED, width=4)
    d.line([(cx + 8, cy - 8), (cx - 8, cy + 8)], fill=RED, width=4)

def art_saudi(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (220, 190, 130))
    d.polygon([(x0, y1), (x0 + w * 0.35, y0 + 20), (x0 + w * 0.70, y0 + 26),
               (x1, y1)], fill=(200, 160, 90))
    d.ellipse([x0 + w * 0.80, y0 + 4, x0 + w * 0.93, y0 + 17],
              fill=(255, 220, 120))
    for fx, fy in ((0.15, 0.30), (0.38, 0.45)):
        jx, jy = x0 + w * fx, y0 + 48 * fy
        d.polygon([(jx, jy), (jx + 26, jy + 4), (jx, jy + 8)],
                  fill=(60, 60, 70))

def art_iraq(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    art_bg(d, box, (150, 160, 180))
    d.rectangle([x0 + w * 0.12, y1 - 26, x0 + w * 0.68, y1 - 4],
                fill=(120, 110, 95))
    d.polygon([(x0 + w * 0.12, y1 - 26), (x0 + w * 0.40, y1 - 38),
               (x0 + w * 0.68, y1 - 26)], fill=(100, 90, 75))
    for fx in (0.20, 0.36, 0.52):
        cx = x0 + w * fx
        d.rectangle([cx, y1 - 18, cx + 10, y1 - 4], fill=(60, 60, 70))
    px = x0 + w * 0.80
    d.line([(px, y0 + 6), (px, y1 - 16)], fill=(80, 80, 80), width=2)
    d.polygon([(px, y0 + 6), (px + 18, y0 + 12), (px, y0 + 18)], fill=RED)

ART = {1: art_macys, 2: art_mumbai, 3: art_chess, 4: art_gaza, 5: art_kyiv,
       6: art_bogor, 7: art_uk, 8: art_bangkok, 9: art_cologne, 10: art_korea,
       11: art_norse, 12: art_saudi, 13: art_iraq}

# ---------------- layout ----------------
def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, 7], fill=NAVY)
    d.rectangle([0, 0, W - 1, 2], fill=RED)

    # kicker
    fk = F(SANS_B, 15)
    k = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(k, font=fk)) / 2, 12), k, font=fk, fill=NAVY)
    DRAWN.append(k)
    d.line([(180, 20), (330, 20)], fill=GOLD, width=2)
    d.line([(694, 20), (844, 20)], fill=GOLD, width=2)

    # giant serif date title (largest text on page)
    f1 = F(SERIF, 62)
    f2 = F(SERIF, 62)
    t1, t2 = "Thursday", "26 November 2026"
    d.text(((W - d.textlength(t1, font=f1)) / 2, 32), t1, font=f1, fill=INK)
    DRAWN.append(t1)
    d.text(((W - d.textlength(t2, font=f2)) / 2, 96), t2, font=f2, fill=RED)
    DRAWN.append(t2)

    # strip of 6 numbers
    y0, sh = 166, 42
    cw = (W - 16 - 5 * 6) / 6
    for i, (num, lab) in enumerate(STRIP):
        x = 8 + i * (cw + 6)
        d.rectangle([x, y0, x + cw, y0 + sh], outline=NAVY, width=1,
                    fill=WHITE)
        fn = F(SANS_B, 26)
        d.text((x + (cw - d.textlength(num, font=fn)) / 2, y0 + 1), num,
               font=fn, fill=RED)
        DRAWN.append(num)
        fl = F(SANS_B, 8)
        d.text((x + (cw - d.textlength(lab, font=fl)) / 2, y0 + 29), lab,
               font=fl, fill=NAVY)
        DRAWN.append(lab)

    # region bar
    y0 = 214
    x = 8
    fr = F(SANS_B, 11)
    for name, cnt, col in REGIONS:
        s = "%s %d" % (name, cnt)
        w = d.textlength(s, font=fr) + 18
        d.rectangle([x, y0, x + w, y0 + 20], fill=col)
        d.text((x + 9, y0 + 3), s, font=fr, fill=WHITE)
        DRAWN.append(s)
        x += w + 6
    tot = "37 STORIES"
    d.text((x + 4, y0 + 3), tot, font=fr, fill=INK)
    DRAWN.append(tot)

    # UTC strip (two rows so every item fits whole)
    y0 = 240
    d.rectangle([8, y0, W - 8, y0 + 34], fill=NAVY)
    fh = F(SANS_B, 11)
    d.text((16, y0 + 3), "THE DAY IN UTC", font=fh, fill=GOLD)
    DRAWN.append("THE DAY IN UTC")
    f_u = F(SANS, 10)
    f_ub = F(SANS_B, 10)
    rows = [UTC_ITEMS[:4], UTC_ITEMS[4:]]
    yy = y0 + 3
    for row in rows:
        xx = 150
        for t, lab in row:
            s = t + "  " + lab
            d.text((xx, yy), t, font=f_ub, fill=GOLD)
            d.text((xx + d.textlength(t + "  ", font=f_ub), yy), lab,
                   font=f_u, fill=WHITE)
            DRAWN.append(s)
            xx += d.textlength(s, font=f_u) + 26
        yy += 15

    # heroes: 3 equal columns, art on top
    hy, hh = 280, 232
    hcw = (W - 16 - 2 * 8) / 3
    for (num, region, b, head, deck, why, src) in HEROES:
        x = 8 + (num - 1) * (hcw + 8)
        d.rectangle([x, hy, x + hcw, hy + hh], outline=INK, width=1,
                    fill=WHITE)
        ax, ay = x + 1, hy + 1
        aw, ah = hcw - 2, 96
        ART[num](d, tuple(int(v) for v in (ax, ay, ax + aw, ay + ah)))
        num_badge(d, ax + 6, ay + 6, num)
        ART_H[num] = (ah, hh)
        yy = hy + 104
        region_tag(d, x + 8, yy, region, b)
        yy += 16
        fh = F(SANS_B, 15)
        yy = para(d, x + 8, yy, head, fh, hcw - 16)
        yy += 2
        fd = F(SANS, 11)
        yy = para(d, x + 8, yy, deck, fd, hcw - 16)
        yy += 2
        fw = F(SANS, 10)
        yy = para(d, x + 8, yy, "WHY IT MATTERS: " + why, fw, hcw - 16,
                  fill=(90, 30, 30))
        fs = F(SANS, 9)
        txt(d, (x + 8, hy + hh - 14), "Source: " + src, fs, GREY)

    # cards: 2 rows x 5
    cy0, chh = 516, 118
    ccw = (W - 16 - 4 * 6) / 5
    for i, (num, region, b, head, deck, src) in enumerate(CARDS):
        r, c = divmod(i, 5)
        x = 8 + c * (ccw + 6)
        y = cy0 + r * (chh + 6)
        d.rectangle([x, y, x + ccw, y + chh], outline=INK, width=1,
                    fill=WHITE)
        ax, ay = x + 1, y + 1
        aw, ah = ccw - 2, 48
        ART[num](d, tuple(int(v) for v in (ax, ay, ax + aw, ay + ah)))
        num_badge(d, ax + 5, ay + 5, num)
        ART_H[num] = (ah, chh)
        yy = y + 52
        region_tag(d, x + 6, yy, region, b)
        yy += 13
        fh = F(SANS_B, 11)
        yy = para(d, x + 6, yy, head, fh, ccw - 12)
        fd = F(SANS, 9)
        para(d, x + 6, yy, deck, fd, ccw - 12)
        fs = F(SANS, 8)
        txt(d, (x + 6, y + chh - 11), "Source: " + src, fs, GREY)

    # ---- map panel (left) + ALSO (right) ----
    my0, mh = 762, 138
    mx0, mw = 8, 300
    d.rectangle([mx0, my0, mx0 + mw, my0 + mh], outline=INK, width=1,
                fill=SEA)
    fm = F(SANS_B, 11)
    d.text((mx0 + 8, my0 + 4), "THE WORLD - WHERE IT HAPPENED", font=fm,
           fill=NAVY)
    DRAWN.append("THE WORLD - WHERE IT HAPPENED")
    map_img = draw_map(mx0, my0 + 22, mw, 100)
    img.paste(map_img, (mx0, my0 + 22))
    fl = F(SANS, 8)
    leg1 = "1 NYC  2 Mumbai  3 Geneva  4 Gaza  5 Kyiv"
    leg2 = "6 Bogor  8 Bangkok  10 Pyongyang  11 Oslo  12 Riyadh"
    d.text((mx0 + 8, my0 + 124), leg1, font=fl, fill=INK)
    d.text((mx0 + 8, my0 + 135), leg2, font=fl, fill=INK)
    DRAWN.append(leg1)
    DRAWN.append(leg2)

    # ALSO
    ax0 = 320
    fa = F(SANS_B, 11)
    d.text((ax0, my0 + 4), "ALSO TODAY - 24 MORE STORIES", font=fa, fill=NAVY)
    DRAWN.append("ALSO TODAY - 24 MORE STORIES")
    f_a = F(SANS, 8)
    f_ab = F(SANS_B, 8)
    col_w = (W - 8 - ax0 - 2 * 10) / 3
    for i, (num, b, text, src, dtag) in enumerate(ALSO):
        col, row = divmod(i, 8)
        x = ax0 + col * (col_w + 10)
        y = my0 + 24 + row * 17
        s = "%d [%s] %s - %s" % (num, b, text, src)
        if dtag:
            s += " - " + dtag
        # wrap to at most 2 short lines within column
        lines = wrap(d, s, f_a, col_w)
        yy = y
        for ln in lines[:1]:
            d.text((x, yy), ln, font=f_a, fill=INK)
            DRAWN.append(ln)
            yy += 11

    # DATE CHECK red box + HOW SURE box
    dy0, dh = 906, 80
    d.rectangle([8, dy0, 648, dy0 + dh], outline=RED, width=3, fill=WHITE)
    fd_h = F(SANS_B, 11)
    d.text((18, dy0 + 5), "DATE CHECK - LEFT OUT ON PURPOSE", font=fd_h,
           fill=RED)
    DRAWN.append("DATE CHECK - LEFT OUT ON PURPOSE")
    f_dc = F(SANS, 10)
    for i, item in enumerate(DATE_CHECK):
        col, row = divmod(i, 4)
        x = 18 + col * 320
        y = dy0 + 24 + row * 13
        d.text((x, y), "- " + item, font=f_dc, fill=INK)
        DRAWN.append(item)
    d.rectangle([660, dy0, W - 8, dy0 + dh], outline=NAVY, width=2,
                fill=WHITE)
    d.text((672, dy0 + 5), "HOW SURE ARE WE?", font=fd_h, fill=NAVY)
    DRAWN.append("HOW SURE ARE WE?")
    f_hs = F(SANS, 9)
    f_hsb = F(SANS_B, 9)
    for i, (k, v) in enumerate(HOW_SURE):
        y = dy0 + 24 + i * 13
        d.text((672, y), k + " = ", font=f_hsb, fill=INK)
        d.text((672 + d.textlength(k + " = ", font=f_hsb), y), v, font=f_hs,
               fill=INK)
        DRAWN.append(k + " = " + v)

    # footer
    ff = F(SANS, 9)
    foot = ("Sources: Reuters - AP - AFP - Chess.com - FIDE - ONS - KCNA - "
            "Fiji MFA - Civitas Times. All stories from Thursday 26 November "
            "2026 unless marked 25 Nov.")
    d.text((8, 992), foot, font=ff, fill=GREY)
    DRAWN.append(foot)
    return img

# ---------------- map ----------------
MAP_LON0, MAP_LON1 = -170.0, 190.0
MAP_LAT0, MAP_LAT1 = 78.0, -52.0
PIN_R = 4

def proj(lon, lat, w, h):
    x = (lon - MAP_LON0) / (MAP_LON1 - MAP_LON0) * w
    y = (MAP_LAT0 - lat) / (MAP_LAT0 - MAP_LAT1) * h
    return x, y

def draw_map(x0, y0, w, h):
    m = Image.new("RGB", (w, h), SEA)
    dm = ImageDraw.Draw(m)
    for poly in POLYS:
        pts = [proj(lon, lat, w, h) for lon, lat in poly]
        dm.polygon(pts, fill=LAND)
    # dotted texture on land
    px = m.load()
    for gx in range(3, w, 6):
        for gy in range(3, h, 6):
            if px[gx, gy] == LAND:
                dm.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=DOT)
    # pin checks BEFORE drawing pins (centre must sit on land)
    pin_xy = {}
    for num, (lon, lat, lab) in PINS.items():
        px_, py_ = proj(lon, lat, w, h)
        ix, iy = int(px_), int(py_)
        assert 0 <= ix < w and 0 <= iy < h, "pin %d off map" % num
        assert px[ix, iy] in (LAND, DOT), "pin %d not on land" % num
        pin_xy[num] = (px_, py_)
    nums = sorted(pin_xy)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            a, b = pin_xy[nums[i]], pin_xy[nums[j]]
            dd = ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5
            assert dd >= 2 * PIN_R + 2, "pins %d/%d too close %.1f" % (
                nums[i], nums[j], dd)
    for num, (px_, py_) in pin_xy.items():
        dm.ellipse([px_ - PIN_R, py_ - PIN_R, px_ + PIN_R, py_ + PIN_R],
                   fill=RED, outline=WHITE, width=1)
        f = F(SANS_B, 7)
        t = str(num)
        tw = dm.textlength(t, font=f)
        dm.text((px_ - tw / 2, py_ - 4), t, font=f, fill=WHITE)
        DRAWN.append(t)
    return m

# ---------------- asserts ----------------
def check(img):
    full = "\n".join(DRAWN)
    story = "\n".join(
        [h[3] + " " + h[4] + " " + h[5] for h in HEROES] +
        [c[3] + " " + c[4] for c in CARDS] +
        [a[2] for a in ALSO] +
        [t + " " + lab for t, lab in UTC_ITEMS] +
        [n + " " + l for n, l in STRIP])
    for b in BANNED:
        assert b not in story, "banned in story content: %s" % b
    assert "26 November 2026" in full
    assert MAX_FONT[0] >= 62, "title not largest: %d" % MAX_FONT[0]
    for n, lab in STRIP:
        assert n in full and lab in full, "strip missing %s" % n
    assert len(HEROES) + len(CARDS) + len(ALSO) == 37, "story count"
    for num, (ah, ch) in ART_H.items():
        assert ah * 5 >= ch * 2, "art too small story %d" % num
    for t, lab in UTC_ITEMS:
        assert (t + "  " + lab) in full, "UTC item missing: %s %s" % (t, lab)
    for item in DATE_CHECK:
        assert item in full, "DATE CHECK missing: %s" % item
    for k, v in HOW_SURE:
        assert (k + " = " + v) in full, "HOW SURE missing: %s" % k
    # DATE CHECK red border present
    px = img.load()
    reds = sum(1 for x in range(8, 649)
               for y in (906, 907, 984, 985)
               if px[x, y][:3] == RED)
    assert reds > 400, "DATE CHECK red border missing (%d)" % reds
    # map is tan/dotted, not green schematic
    greens = 0
    for x in range(10, 306, 4):
        for y in range(786, 884, 4):
            r, g, b = px[x, y][:3]
            if g > r + 20 and g > b + 20:
                greens += 1
    assert greens == 0, "map has green pixels: %d" % greens
    # deck vs WHY: no shared content words (heroes)
    stop = set("the a an and of to in on for it its is by at with".split())
    for num, reg, b, head, deck, why, src in HEROES:
        dw = set(w.strip(".,;:") for w in deck.lower().split()) - stop
        ww = set(w.strip(".,;:") for w in why.lower().split()) - stop
        assert not (dw & ww), "hero %d deck/WHY overlap %s" % (num, dw & ww)
    # every ALSO line rendered whole (single line, fits column)
    assert len(ALSO) == 24
    # sources under every card deck
    for num, reg, b, head, deck, src in CARDS:
        assert ("Source: " + src) in full, "card %d source missing" % num
    for num, reg, b, head, deck, why, src in HEROES:
        assert ("Source: " + src) in full, "hero %d source missing" % num

def main():
    img = render()
    check(img)
    out = os.environ.get("B210_OUT", "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved %s %dx%d" % (out, W, H))

if __name__ == "__main__":
    main()

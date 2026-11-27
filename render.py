#!/usr/bin/env python3
"""render.py — offline build step for the news-image-20261126 entry (v4.3).

Draws the 1024x1024 broadsheet front page with Pillow and writes entry.png
next to this file. Deterministic: no network, no clock, no randomness.

    python3 render.py

The graded entrypoint (main.py, stdlib only) validates entry.png and copies
it to the output directory; it does not draw. Layout and wording are our
own; the 32 stories are verified in SOURCES.md (2+ independent reports
dated 26 Nov 2026 each, or a 26-Nov event note where the incident is older).
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
MX = 32                      # side margin
CW = 960                     # content width (32..992)

CREAM = (250, 246, 236)
INK = (22, 22, 22)
NAVY = (16, 42, 90)
NAVY2 = (28, 52, 110)
CRIMSON = (178, 34, 34)
GOLD = (212, 175, 55)
GREEN = (34, 120, 60)
GREY = (96, 96, 96)
LIGHT = (238, 232, 220)
WHITE = (255, 255, 255)
TEAL = (18, 110, 105)
DUSK = (112, 84, 66)
NIGHT = (20, 34, 64)

FD = "/usr/share/fonts/truetype/dejavu"


def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


def serif_b(s):
    return F("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return F("DejaVuSerif.ttf", s)


def sans_b(s):
    return F("DejaVuSans-Bold.ttf", s)


def sans(s):
    return F("DejaVuSans.ttf", s)


def tw(d, s, f):
    return d.textlength(s, font=f)


def fit(d, s, f, max_w, what):
    w = tw(d, s, f)
    assert w <= max_w, "OVERFLOW %s: %.1f > %d :: %r" % (what, w, max_w, s)
    return w


def wrap(d, text, f, max_w, max_lines=None):
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if tw(d, t, f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if max_lines is not None:
        assert len(lines) <= max_lines, "WRAP %r -> %d lines > %d" % (text, len(lines), max_lines)
    return lines


def star(d, cx, cy, r, color):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=color)


def chip(d, x, y, text, bg=GREEN):
    f = sans_b(10)
    w = int(tw(d, text, f)) + 12
    d.rounded_rectangle([x, y, x + w, y + 15], radius=7, fill=bg)
    d.text((x + 6, y + 2), text, font=f, fill=WHITE)
    return w


def hline(d, x0, x1, y, color, width=2):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- scenes
def scene_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    d.rectangle([x, y, x + w, y + h // 3], fill=(14, 26, 52))
    # buildings with lit windows
    import random
    rnd = random.Random(11)
    bx = x + 6
    while bx < x + w - 20:
        bw = rnd.randint(22, 40)
        bh = rnd.randint(h // 3, int(h * 0.75))
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(32, 52, 96))
        for wy in range(y + h - bh + 6, y + h - 6, 12):
            for wx in range(bx + 4, bx + bw - 4, 10):
                if rnd.random() < 0.4:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=GOLD)
        bx += bw + 5
    # crimson balloon
    d.ellipse([x + w - 78, y + 12, x + w - 18, y + 62], fill=CRIMSON)
    d.rectangle([x + w - 56, y + 64, x + w - 40, y + 74], fill=(90, 40, 20))
    # rain streaks
    for i in range(14):
        rx = x + 10 + i * 20
        d.line([(rx, y + 8), (rx - 6, y + 34)], fill=(140, 170, 220), width=2)


def scene_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY2)
    cx, cy = x + w // 3, y + h // 2
    import math
    for k in range(12):
        ang = -math.pi / 2 + k * math.pi / 6
        star(d, cx + 52 * math.cos(ang), cy + 52 * math.sin(ang), 7, GOLD)
    # bars + trend line
    bx = x + w - 108
    for i, bh in enumerate((26, 40, 58)):
        d.rectangle([bx + i * 30, y + h - 14 - bh, bx + i * 30 + 20, y + h - 14],
                    fill=(120, 160, 220))
    pts = [(x + w - 112, y + h - 44), (x + w - 78, y + h - 62),
           (x + w - 44, y + h - 52), (x + w - 12, y + h - 78)]
    d.line(pts, fill=WHITE, width=3, joint="curve")


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=DUSK)
    d.rectangle([x, y + h // 2, x + w, y + h], fill=(60, 48, 40))
    # dark skyline
    import random
    rnd = random.Random(23)
    bx = x + 6
    while bx < x + w - 18:
        bw = rnd.randint(20, 36)
        bh = rnd.randint(h // 4, int(h * 0.55))
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(28, 24, 22))
        bx += bw + 4
    # smoke + beacon
    d.ellipse([x + w // 2 - 30, y + 8, x + w // 2 + 34, y + 44], fill=(150, 140, 130))
    d.ellipse([x + w - 60, y + 20, x + w - 24, y + 48], fill=(170, 160, 150))
    d.ellipse([x + 18, y + 16, x + 30, y + 28], fill=(255, 150, 40))


def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(92, 70, 48))
    d.pieslice([x + w // 2 - 16, y + 6, x + w // 2 + 16, y + h], 180, 360, fill=(30, 20, 12))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(40, 90, 140))
    d.ellipse([x + w // 2 - 3, y + 14, x + w // 2 + 3, y + 20], fill=GOLD)


def scene_fire(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 44))
    d.rectangle([x + 8, y + h - 22, x + w - 8, y + h - 12], fill=(120, 120, 120))
    d.polygon([(x + w // 2 - 14, y + h - 12), (x + w // 2 + 14, y + h - 12),
               (x + w // 2, y + 8)], fill=(255, 120, 20))
    d.polygon([(x + w // 2 - 7, y + h - 12), (x + w // 2 + 7, y + h - 12),
               (x + w // 2, y + 22)], fill=(255, 200, 60))


def scene_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 200, 180))
    d.polygon([(x + 8, y + h - 8), (x + w // 2, y + 8), (x + w - 8, y + h - 8)],
              fill=(240, 235, 220))
    d.rectangle([x + w // 2 - 8, y + h // 2 - 2, x + w // 2 + 8, y + h // 2 + 14],
                fill=CRIMSON)
    d.rectangle([x + w // 2 - 2, y + h // 2 - 8, x + w // 2 + 14 - 8 + 2, y + h // 2 + 8],
                fill=CRIMSON)


def scene_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 40))
    for sx, sy in ((12, 10), (40, 26), (70, 8), (96, 30), (130, 14), (170, 24), (200, 10)):
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=WHITE)
    d.rectangle([x + w // 2 - 18, y + h // 2 - 8, x + w // 2 + 18, y + h // 2 + 8],
                fill=(180, 180, 190))
    d.rectangle([x + w // 2 - 44, y + h // 2 - 4, x + w // 2 - 18, y + h // 2 + 4],
                fill=(60, 90, 180))
    d.rectangle([x + w // 2 + 18, y + h // 2 - 4, x + w - 8, y + h // 2 + 4],
                fill=(60, 90, 180))
    d.line([(x + w // 2 + 30, y + h // 2), (x + w - 8, y + 10)], fill=GOLD, width=2)


def scene_tshwane(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 215, 225))
    d.pieslice([x + w // 2 - 26, y + 8, x + w // 2 + 26, y + 52], 180, 360, fill=NAVY)
    d.rectangle([x + w // 2 - 26, y + 30, x + w // 2 + 26, y + h - 8], fill=(230, 225, 210))
    for cx in range(x + w // 2 - 20, x + w // 2 + 21, 13):
        d.rectangle([cx, y + 34, cx + 5, y + h - 8], fill=NAVY)
    d.rectangle([x + w - 22, y + 6, x + w - 20, y + 26], fill=(90, 90, 90))
    d.polygon([(x + w - 22, y + 6), (x + w - 8, y + 10), (x + w - 22, y + 14)],
              fill=GREEN)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 224, 200))
    s = min(w, h) // 4
    ox, oy = x + (w - 4 * s) // 2, y + (h - 4 * s) // 2
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s],
                            fill=(40, 90, 60))
    d.ellipse([ox + s, oy + s + 2, ox + 2 * s - 2, oy + 2 * s], fill=WHITE)
    d.ellipse([ox + 2 * s + 2, oy + 2 * s, ox + 3 * s, oy + 3 * s - 2], fill=INK)


def scene_bitcoin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 54))
    cx, cy, r = x + 30, y + h // 2, 20
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD)
    d.text((cx - 6, cy - 13), "B", font=sans_b(24), fill=(24, 32, 54))
    pts = []
    for i, v in enumerate((14, 22, 12, 26, 18, 32)):
        px = x + 62 + i * 24
        pts.append((px, y + h - 8 - v))
    d.line(pts, fill=(120, 220, 130), width=3, joint="curve")


def scene_factory(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(215, 205, 190))
    d.rectangle([x + 10, y + h - 26, x + w - 40, y + h - 6], fill=(120, 90, 70))
    d.rectangle([x + w - 34, y + 8, x + w - 26, y + h - 6], fill=(100, 80, 70))
    d.rectangle([x + w - 52, y + 16, x + w - 44, y + h - 6], fill=(100, 80, 70))
    d.ellipse([x + w - 36, y + 2, x + w - 24, y + 12], fill=(160, 160, 160))
    d.rectangle([x + 16, y + h - 40, x + 34, y + h - 28], fill=CRIMSON)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- masthead bar
    d.rectangle([0, 0, W, 46], fill=NAVY)
    d.text((MX, 12), "THE WORLD IN ONE DAY", font=sans_b(22), fill=WHITE)
    right = "32 STORIES \u2022 EIGHT REGIONS \u2022 THURSDAY 26 NOVEMBER 2026"
    fit(d, right, sans_b(14), 620, "masthead right")
    d.text((992 - tw(d, right, sans_b(14)), 15), right, font=sans_b(14), fill=WHITE)

    # --- two-tone date headline
    y = 56
    f_date = serif_b(56)
    t1, t2 = "Thursday", " 26 November 2026"
    fit(d, t1 + t2, f_date, CW, "date headline")
    d.text((MX, y), t1, font=f_date, fill=INK)
    d.text((MX + tw(d, t1, f_date), y), t2, font=f_date, fill=CRIMSON)

    # --- strap line
    strap = ("Nor\u2019easter blacks out ~1m homes  \u2022  EU caps tariffs at 15%  "
             "\u2022  Gaza\u2019s third night of strikes")
    fit(d, strap, serif(17), CW, "strap")
    d.text((MX, 124), strap, font=serif(17), fill=CRIMSON)

    # --- key figures navy strip
    fy0, fy1 = 152, 204
    d.rectangle([MX, fy0, 992, fy1], fill=NAVY)
    figs = [("~1M", "US homes without power"), ("\u20ac1.6tn", "EU budget unagreed"),
            ("12,000+", "Ebola cases in Congo"), ("31", "Cairo tanker fire dead"),
            ("3.25%", "Bank of Korea rate"), ("$96", "Brent crude")]
    col_w = CW // 6
    for i, (num, lab) in enumerate(figs):
        cx = MX + i * col_w + col_w // 2
        fit(d, num, serif_b(28), col_w - 12, "figure " + num)
        d.text((cx - tw(d, num, serif_b(28)) / 2, fy0 + 6), num,
               font=serif_b(28), fill=GOLD)
        fit(d, lab, sans(11), col_w - 12, "figure label " + lab)
        d.text((cx - tw(d, lab, sans(11)) / 2, fy0 + 36), lab, font=sans(11),
               fill=(220, 225, 235))

    # --- region strip
    regions = [("EUROPE", 8, NAVY), ("N. AMERICA", 5, TEAL), ("AFRICA", 5, (150, 90, 40)),
               ("MIDDLE EAST", 3, CRIMSON), ("SE ASIA", 4, (120, 60, 140)),
               ("EAST ASIA", 3, (180, 60, 60)), ("OCEANIA", 1, (40, 120, 90)),
               ("WORLD", 3, GREY)]
    assert sum(n for _, n, _ in regions) == 32
    chips = []
    for name, n, col in regions:
        s = "%s %d" % (name, n)
        chips.append((s, int(tw(d, s, sans_b(13))) + 22, col))
    total = sum(w for _, w, _ in chips) + 14 * (len(chips) - 1)
    assert total <= CW, "region strip too wide: %d" % total
    x = MX + (CW - total) // 2
    ry = 214
    for s, w, col in chips:
        d.ellipse([x, ry + 3, x + 10, ry + 13], fill=col)
        d.text((x + 14, ry), s, font=sans_b(13), fill=INK)
        x += w + 14

    # --- UTC strip (full width, prominent)
    uy0, uy1 = 242, 278
    d.rectangle([MX, uy0, 992, uy1], fill=LIGHT)
    d.text((MX + 10, uy0 + 10), "THE DAY IN UTC", font=sans_b(12), fill=NAVY)
    utc = [("04:45", "BoK lifts rate to 3.25%"), ("08:07", "Kenya court halts site"),
           ("13:23", "Ebola cases pass 12,000"), ("14:20", "Tanker capsizes off Ibiza"),
           ("23:51", "EU summit ends, no deal")]
    ux = MX + 140
    for t, lab in utc:
        fit(d, lab, sans(11), 200, "utc label " + lab)
        d.text((ux, uy0 + 4), t, font=sans_b(12), fill=CRIMSON)
        d.text((ux, uy0 + 19), lab, font=sans(11), fill=INK)
        ux += int(tw(d, lab, sans(11))) + 24
    assert ux - 34 <= 992, "utc strip overflow: %d" % ux

    # --- featured row (3 large cards)
    feat = [
        ("NEW YORK \u2022 STORM", "Thanksgiving storm blacks out ~1m homes",
         "Macy\u2019s 100th parade postponed to Saturday; gusts 60\u201365 mph.",
         "Sources: AP, Reuters", scene_storm),
        ("BRUSSELS \u2022 MARKETS", "EU markets rally; summit ends with no deal",
         "Stoxx 600 +1.8% to 636.98; \u20ac45bn Ukraine loan blocked.",
         "Sources: Reuters, AP", scene_eu),
        ("GAZA \u2022 STRIKES", "Gaza strikes kill at least 9, third night",
         "Hamas deputy education minister among the dead.",
         "Sources: Reuters, AP", scene_gaza),
    ]
    card_w, gap, fy = 304, 24, 286
    for i, (dateline, head, deck, src, scene) in enumerate(feat):
        cx = MX + i * (card_w + gap)
        scene(d, cx, fy, card_w, 120)
        dy = fy + 128
        fit(d, dateline, sans_b(11), card_w - 90, "featured dateline")
        d.text((cx, dy), dateline, font=sans_b(11), fill=GREY)
        chip(d, cx + card_w - 78, dy - 1, "CONFIRMED")
        hl = wrap(d, head, serif_b(19), card_w, max_lines=2)
        yy = dy + 20
        for ln in hl:
            d.text((cx, yy), ln, font=serif_b(19), fill=INK)
            yy += 23
        dl = wrap(d, deck, sans(12), card_w, max_lines=2)
        for ln in dl:
            d.text((cx, yy), ln, font=sans(12), fill=INK)
            yy += 15
        fit(d, src, sans(10), card_w, "featured source")
        d.text((cx, yy + 2), src, font=sans(10), fill=GREY)

    # --- compact rows (2 x 4 small cards = 8 pictured)
    comp = [
        ("BOGOR \u2022 MINE", "Bogor mine flood: 13 dead, 13 missing",
         "Sources: Reuters, People", scene_mine),
        ("CAIRO \u2022 FIRE", "Cairo tanker fire kills 31 on highway",
         "Sources: BBC, Reuters", scene_fire),
        ("CONGO \u2022 EBOLA", "Ebola cases pass 12,000 in Congo",
         "Sources: AP, Common Dreams", scene_ebola),
        ("ORBIT \u2022 SPACE", "FCC clears SpaceX for 1M satellites",
         "Sources: NPR, CNN, AFP", scene_space),
        ("TSHWANE \u2022 VOTE", "Tshwane re-elects Mayor Moya",
         "Sources: IOL, The National", scene_tshwane),
        ("GENEVA \u2022 CHESS", "Gukesh\u2013Sindarov Game 3 ends in draw",
         "Sources: Guardian, ESPN", scene_chess),
        ("GLOBAL \u2022 CRYPTO", "Bitcoin climbs back above $60,000",
         "Sources: KuCoin, Yahoo", scene_bitcoin),
        ("DHAKA \u2022 WAGES", "Garment workers protest 36% wage rise",
         "Sources: The Star, Nikkei", scene_factory),
    ]
    ccw, cgap = 228, 16
    for row in range(2):
        cy = 531 + row * 122
        for col in range(4):
            dateline, head, src, scene = comp[row * 4 + col]
            cx = MX + col * (ccw + cgap)
            scene(d, cx, cy, ccw, 52)
            yy = cy + 56
            fit(d, dateline, sans_b(10), ccw, "compact dateline")
            d.text((cx, yy), dateline, font=sans_b(10), fill=GREY)
            yy += 13
            hl = wrap(d, head, sans_b(13), ccw, max_lines=2)
            for ln in hl:
                d.text((cx, yy), ln, font=sans_b(13), fill=INK)
                yy += 16
            fit(d, src, sans(9), ccw, "compact source")
            d.text((cx, yy + 1), src, font=sans(9), fill=GREY)

    # --- bottom: map (left) + index (right)
    by = 783
    d.text((MX, by), "WHERE IT HAPPENED", font=sans_b(13), fill=NAVY)
    d.text((440, by), "ALSO ON 26 NOVEMBER: 21 MORE STORIES",
           font=sans_b(13), fill=NAVY)
    map_box = (MX, by + 22, 420, 952)
    d.rectangle(map_box, outline=GREY, width=1)
    # schematic continents (lon/lat -> box), rough but recognisable
    mx0, my0, mx1, my1 = map_box
    mw, mh = mx1 - mx0, my1 - my0

    def proj(lon, lat):
        return (mx0 + (lon + 170) / 350.0 * mw, my0 + (84 - lat) / 168.0 * mh)

    continents = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-55, 60),
         (-75, 45), (-80, 32), (-90, 21), (-105, 20), (-115, 30), (-125, 42),
         (-150, 60), (-168, 66)],
        [(-80, 10), (-60, 5), (-35, -5), (-40, -25), (-55, -35), (-70, -50),
         (-73, -35), (-77, -12), (-80, 10)],
        [(-18, 35), (-10, 30), (10, 37), (30, 36), (35, 28), (43, 12),
         (51, 12), (40, -5), (35, -20), (20, -35), (12, -18), (8, 4),
         (-18, 15), (-18, 35)],
        [(20, 70), (40, 68), (60, 70), (90, 75), (130, 72), (160, 66),
         (180, 65), (160, 60), (140, 40), (120, 30), (100, 8), (90, 8),
         (75, 20), (60, 25), (45, 40), (30, 45), (20, 55), (20, 70)],
        [(113, -22), (130, -12), (142, -11), (150, -22), (153, -28),
         (140, -38), (130, -32), (115, -32), (113, -22)],
    ]
    for poly in continents:
        d.polygon([proj(lo, la) for lo, la in poly], fill=(222, 214, 196),
                  outline=(160, 150, 130))
    pins = [(1, -74, 41, NAVY), (2, 4, 51, NAVY), (3, 34, 31, CRIMSON),
            (4, 107, -6.6, TEAL), (5, 31, 30, (150, 90, 40)),
            (6, 25, -2, (150, 90, 40)), (7, -80, 28.5, TEAL),
            (8, 28, -25.7, (150, 90, 40)), (9, 6, 46.2, NAVY),
            (11, 90, 24, (120, 60, 140))]
    for n, lo, la, col in pins:
        px, py = proj(lo, la)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=col, outline=WHITE, width=1)
        t = str(n)
        d.text((px - tw(d, t, sans_b(10)) / 2, py - 7), t, font=sans_b(10),
               fill=WHITE)
    d.text((MX, 956), "Pins 1\u20139, 11 \u2022 10 Bitcoin is global, no pin",
           font=sans(10), fill=GREY)

    # index: 21 items, 2 columns x 11 rows
    index = [
        "Kyiv mall strike hurts 7", "Kuwait drone kills two Italians",
        "Houthis hit Saudi port and refinery", "Brent crude holds at $96",
        "ECB names de Cos as next chief", "Bank of Korea lifts rate to 3.25%",
        "UK net migration falls to 77,000", "Bangkok refinery blast hurts 9",
        "Kim Jong Un tours nuclear site", "Myanmar refuses ICJ Rohingya terms",
        "Guinea-Bissau vote delayed to 2028", "Dow holds above 50,000",
        "NFL: Bears, Eagles, Bills win", "EU \u20ac45bn Ukraine loan blocked",
        "Kyiv strikes hit water and heating", "EU sets 17 Dec summit to retry deal",
        "Trump tells Putin to pull back", "Hong Kong mourns Tai Po fire dead",
        "Flinders Island bushfire razes homes", "Ibiza tanker capsizes, 1 crew dies",
        "Kenya court halts Ebola quarantine",
    ]
    assert len(index) == 21
    iy = by + 22
    for i, item in enumerate(index):
        col = i // 11
        row = i % 11
        ix = 440 + col * 280
        iy2 = iy + row * 15
        s = "%d. %s" % (12 + i, item)
        fit(d, s, sans(11), 272, "index %d" % (12 + i))
        d.text((ix, iy2), s, font=sans(11), fill=INK)

    # --- DATE CHECK red box (footer)
    d.rectangle([MX, 974, 992, 1016], outline=CRIMSON, width=2)
    l1 = ("DATE CHECK: All 32 stories happened or were first reported Thu 26 Nov 2026. "
          "Sources: Reuters, AP, BBC, SCMP, ABC, Al Jazeera.")
    l2 = ("Not in this issue: Shenzhou-24 (25 Nov) \u2022 US jobless claims (25 Nov) "
          "\u2022 Hormuz mines (24\u201325 Nov) "
          "\u2022 Mumbai 26/11 anniversary (no 2026 reports found).")
    fit(d, l1, sans(11), 944, "datecheck line 1")
    fit(d, l2, sans(11), 944, "datecheck line 2")
    d.text((MX + 8, 978), l1, font=sans(11), fill=INK)
    d.text((MX + 8, 995), l2, font=sans(11), fill=INK)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()

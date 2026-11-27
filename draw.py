#!/usr/bin/env python3
"""Draw the news-image-20261126 entry: one 1024x1024 PNG summing up
Thursday 26 November 2026 in a dense-atlas layout.

Layout, top to bottom (all original vector drawing, no photos):
  masthead  -> hero scene (Kuwait drone attack) -> world map with dated
  pins -> UTC timeline strip -> three flowing story columns -> footer.
Written fresh for this entry from the research notes in
research-20261126.md (41 verified 26-Nov stories, 30 used here).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "entry.png"

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

# ---- palette -------------------------------------------------------------
PAPER = (247, 243, 234)
INK = (24, 28, 38)
NAVY = (16, 28, 54)
NAVY2 = (28, 48, 92)
GOLD = (214, 164, 52)
CREAM = (245, 238, 220)
RUST = (178, 58, 38)
TEAL = (18, 110, 110)
SKY = (52, 110, 165)
LEAF = (74, 124, 52)
AMBER = (176, 118, 18)
SLATE = (88, 96, 110)
LIGHT = (233, 226, 210)
MAPSEA = (214, 228, 232)
MAPLAND = (232, 222, 196)

REGION = {
    "GULF": (178, 58, 38),
    "MIDEAST": (146, 44, 66),
    "US": (28, 48, 92),
    "EUROPE": (18, 110, 110),
    "AFRICA": (176, 118, 18),
    "ASIA": (52, 110, 165),
    "LATAM": (74, 124, 52),
    "MARKETS": (88, 96, 110),
}

# ---- story data: (pin number, region, one-line text) ----------------------
STORIES = [
    (1, "GULF", "Kuwait drone attack kills 2 Italian technicians; Iran denies role"),
    (2, "GULF", "Jazan refinery attack kills 1 Nepali worker, shuts part of plant"),
    (3, "GULF", "LNG carrier hits a mine in the Strait of Hormuz and catches fire"),
    (4, "GULF", "Blast reported near a tanker 50 nautical miles west of Dubai"),
    (6, "MIDEAST", "Israeli strikes kill 8 in Gaza, day's Mideast roundup says"),
    (7, "MIDEAST", "Iraq shuts two Kurdistan crossings; thousands protest in Irbil"),
    (8, "MIDEAST", "Two Libyan officers die after drone hit on Russian warship"),
    (9, "US", "China and Japan hit back at Trump's new tariff plans"),
    (10, "US", "Trump calls pre-election GDP figures \u201cfake\u201d, demands probe"),
    (11, "US", "Trump's Thanksgiving message attacks foes and immigrants"),
    (12, "US", "Macy's parade postponed \u2014 first time in 100 years"),
    (13, "US", "Thanksgiving storms knock out power to nearly a million"),
    (14, "US", "Army: Iowa lead-azide detonation a success, no toxic spread"),
    (15, "US", "Musk pledges two SpaceX shares for every American child"),
    (19, "EUROPE", "Hern\u00e1ndez de Cos picked as next ECB president"),
    (20, "EUROPE", "EU leaders split over budget and new Ukraine loan"),
    (22, "EUROPE", "Depardieu ordered to stand trial on rape charge"),
    (25, "AFRICA", "Guinea-Bissau delays elections to November 2028"),
    (27, "AFRICA", "Ebola outbreak in Congo reaches 12,000 cases"),
    (28, "AFRICA", "Egypt tanker crash kills 31 near Cairo; driver held"),
    (29, "ASIA", "Kim Jong Un calls for more tactical nuclear weapons"),
    (30, "ASIA", "Bank of Korea raises key rate to 3.25%"),
    (31, "ASIA", "Bangkok refinery blast injures at least nine"),
    (32, "ASIA", "Bangladesh garment workers protest minimum-wage hike"),
    (35, "LATAM", "US and Qatar to help Venezuela clear bank arrears"),
    (36, "LATAM", "Argentina bans central bank from printing money"),
    (38, "LATAM", "Record migrant arrivals in Spain's Canary Islands"),
    (39, "MARKETS", "S&P puts Nvidia on downgrade watch"),
    (40, "MARKETS", "Norse Atlantic flags bankruptcy risk; flights halted"),
    (41, "MARKETS", "Tokyo core inflation hits a 16-month high"),
]

# ---- world map: rough continent outlines in (lon, lat) -------------------
NORTH_AMERICA = [(-168, 66), (-150, 70), (-135, 70), (-125, 71), (-115, 73),
    (-100, 72), (-90, 74), (-85, 70), (-80, 73), (-75, 72), (-68, 58),
    (-60, 55), (-55, 52), (-60, 47), (-65, 44), (-70, 42), (-75, 35),
    (-80, 32), (-81, 26), (-84, 30), (-90, 29), (-97, 26), (-97, 16),
    (-94, 16), (-90, 14), (-86, 12), (-83, 9), (-79, 8), (-82, 10),
    (-86, 13), (-90, 14), (-93, 15), (-97, 16), (-105, 20), (-110, 23),
    (-114, 28), (-117, 33), (-122, 37), (-124, 42), (-125, 49), (-130, 55),
    (-140, 60), (-152, 58), (-158, 58), (-165, 60), (-168, 66)]
GREENLAND = [(-58, 64), (-55, 70), (-45, 76), (-32, 76), (-22, 70),
    (-25, 68), (-32, 60), (-44, 60), (-53, 60), (-58, 64)]
SOUTH_AMERICA = [(-80, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
    (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44),
    (-70, -52), (-66, -55), (-65, -50), (-62, -42), (-58, -38),
    (-52, -33), (-48, -28), (-41, -23), (-35, -9), (-35, -6),
    (-40, -3), (-44, -2), (-50, 0), (-54, 2), (-58, 6), (-62, 9),
    (-68, 11), (-72, 12), (-76, 10), (-80, 9)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
    (-13, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (9, -1),
    (12, -5), (13, -10), (12, -17), (15, -27), (18, -33), (20, -35),
    (26, -34), (32, -28), (35, -24), (40, -16), (40, -10), (41, -4),
    (40, 0), (46, 2), (51, 11), (48, 11), (44, 13), (43, 12), (40, 15),
    (38, 18), (37, 22), (34, 28), (32, 31), (30, 32), (25, 32),
    (20, 33), (15, 32), (10, 34), (5, 37), (0, 36), (-6, 35)]
EURASIA = [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (-2, 49),
    (0, 51), (3, 53), (8, 57), (10, 59), (5, 60), (5, 62), (10, 64),
    (12, 66), (18, 69), (25, 71), (30, 70), (35, 68), (42, 68),
    (50, 69), (58, 69), (68, 73), (75, 73), (82, 73), (92, 75),
    (100, 77), (110, 76), (120, 73), (130, 72), (140, 72), (150, 70),
    (160, 70), (170, 67), (178, 65), (178, 64), (170, 60), (162, 56),
    (158, 52), (152, 59), (142, 59), (142, 54), (140, 50), (135, 44),
    (130, 42), (127, 40), (122, 39), (120, 34), (122, 31), (121, 28),
    (118, 25), (110, 21), (108, 18), (105, 10), (103, 7), (100, 6),
    (98, 10), (97, 16), (94, 17), (92, 21), (89, 22), (86, 20),
    (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (66, 25),
    (61, 25), (57, 26), (56, 27), (52, 28), (50, 29), (48, 30),
    (50, 26), (54, 26), (56, 24), (58, 24), (59, 22), (57, 20),
    (55, 17), (52, 15), (48, 14), (44, 13), (42, 15), (40, 15),
    (39, 20), (38, 22), (37, 25), (35, 28), (34, 28), (36, 36),
    (30, 36), (27, 37), (26, 38), (23, 36), (22, 37), (20, 40),
    (19, 42), (15, 44), (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37),
    (-6, 36), (-9, 37), (-10, 36)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
    (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
    (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
    (146, -19), (142, -15), (142, -11), (137, -12), (135, -12),
    (132, -11), (130, -13), (126, -14), (122, -17), (118, -20), (113, -22)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
    (1, 51), (-5, 50)]
JAPAN = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 36), (140, 38),
    (141, 40), (142, 42), (143, 43), (141, 44), (140, 42), (139, 39),
    (137, 37), (135, 35), (133, 34), (131, 32), (130, 31)]

CONTINENTS = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA,
              AUSTRALIA, UK, JAPAN]

# pins: (story number, lon, lat) — only stories that appear in the list below
PINS = [
    (1, 47.5, 29.4), (2, 42.5, 16.9), (3, 56.5, 26.5), (4, 55.3, 25.2),
    (6, 34.5, 31.5), (7, 44.4, 33.3), (8, 20.1, 32.1), (11, -74.0, 40.7),
    (14, -93.6, 41.9), (20, 4.4, 50.8), (22, 2.4, 48.9),
    (25, -15.6, 11.9), (27, 15.3, -4.3), (28, 31.2, 30.0),
    (29, 125.8, 39.0), (30, 127.0, 37.5), (31, 100.5, 13.8),
    (32, 90.4, 23.8), (35, -66.9, 10.5), (36, -58.4, -34.6),
    (41, 139.7, 35.7),
]

# timeline events: (utc hour, short label) — kept short so labels never collide
TIMELINE = [
    (1.5, "TOKYO inflation"),
    (5.5, "SEOUL rate 3.25%"),
    (8.0, "KUWAIT drone attack"),
    (11.0, "GAZA strikes"),
    (13.0, "ECB pick"),
    (18.0, "MACY'S postponed"),
    (20.0, "US storms: ~1m out"),
]


def wrap(d, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_center(d, x, y, s, fnt, fill):
    d.text((x, y), s, font=fnt, fill=fill, anchor="ma")


def burst(d, cx, cy, r, fill, outline=None):
    """Jagged starburst (explosion) centred at cx, cy."""
    pts = []
    for i in range(24):
        ang = math.pi * 2 * i / 24
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill, outline=outline)


def draw_masthead(d):
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.rectangle([0, 84, W, 88], fill=GOLD)
    text_center(d, W // 2, 8, "THE WORLD IN ONE DAY", SERIF_B(46), CREAM)
    text_center(d, W // 2, 56, "T H U R S D A Y  \u2022  2 6  N O V E M B E R  2 0 2 6",
                SANS_B(19), GOLD)
    d.text((24, 30), "30 STORIES", font=SANS_B(14), fill=GOLD)
    d.text((W - 24, 30), "10 REGIONS", font=SANS_B(14), fill=GOLD, anchor="ra")


def draw_hero(d):
    x0, y0, x1, y1 = 0, 88, W, 280
    d.rectangle([x0, y0, x1, y1], fill=(30, 34, 48))
    # dusk sky gradient bands
    for i in range(60):
        yy = y0 + i
        t = i / 60
        col = (int(30 + 120 * t), int(34 + 60 * t), int(48 + 20 * t))
        d.line([(x0, yy), (x1, yy)], fill=col)
    # ground silhouette
    d.polygon([(560, y1), (560, 234), (640, 220), (720, 236), (820, 224),
               (900, 238), (1024, 228), (1024, y1)], fill=(18, 20, 30))
    # low skyline silhouettes along the horizon
    for bx, bw, bh in [(576, 26, 22), (606, 18, 30), (628, 22, 18),
                       (760, 24, 26), (788, 16, 20), (940, 30, 24)]:
        d.rectangle([bx, y1 - bh, bx + bw, y1], fill=(14, 16, 26))
        d.rectangle([bx + 5, y1 - bh + 5, bx + 9, y1 - bh + 9], fill=(255, 200, 90))
    # radar station: mast + rotating dish
    d.line([(700, 236), (700, 180)], fill=(200, 200, 210), width=5)
    d.line([(700, 180), (742, 152)], fill=(200, 200, 210), width=4)
    d.ellipse([726, 134, 760, 168], outline=(220, 220, 230), width=4)
    d.line([(700, 180), (742, 152)], fill=(220, 220, 230), width=2)
    d.rectangle([676, 232, 724, 242], fill=(120, 122, 134))
    # explosion burst right on the dish
    burst(d, 706, 168, 46, (255, 176, 32))
    burst(d, 706, 168, 30, (255, 226, 120))
    d.ellipse([696, 158, 716, 178], fill=(255, 244, 200))
    # smoke rising in a tight column above the burst
    for cx, cy, r in [(706, 128, 16), (696, 112, 13), (716, 104, 11),
                      (706, 94, 9)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(110, 106, 102))
    # quadcopter drone, larger, upper right
    d.ellipse([856, 128, 906, 146], fill=(12, 12, 18))
    d.line([(846, 124), (916, 124)], fill=(170, 170, 185), width=4)
    d.line([(856, 150), (906, 150)], fill=(170, 170, 185), width=4)
    for rx, ry in [(838, 118), (916, 118), (838, 146), (916, 146)]:
        d.ellipse([rx - 9, ry - 5, rx + 9, ry + 5], outline=(210, 210, 220),
                  width=2)
    d.line([(881, 146), (881, 158)], fill=(170, 170, 185), width=3)
    d.ellipse([874, 156, 888, 164], fill=(255, 80, 60))
    # headline block, left side
    d.text((24, 100), "DRONE STRIKE IN", font=SERIF_B(40), fill=CREAM)
    d.text((24, 144), "KUWAIT KILLS TWO", font=SERIF_B(40), fill=CREAM)
    d.rectangle([24, 192, 300, 196], fill=RUST)
    d.text((24, 206), "Italian technicians dead as Gulf", font=SANS(20),
           fill=(226, 222, 210))
    d.text((24, 232), "attacks widen \u2014 Iran denies role", font=SANS(20),
           fill=(226, 222, 210))
    d.rounded_rectangle([24, 252, 210, 274], radius=11, fill=RUST)
    d.text((117, 256), "LEAD  \u2022  26 NOV", font=SANS_B(13), fill=(255, 255, 255),
           anchor="ma")


def draw_map(d, y0, y1):
    d.rectangle([0, y0, W, y1], fill=MAPSEA)
    text_center(d, W // 2, y0 + 6, "THE DAY ON THE MAP \u2014 EVERY PIN IS A DATED STORY",
                SANS_B(14), NAVY)
    mx0, mx1 = 20, 1004
    my0, my1 = y0 + 28, y1 - 6
    def proj(lon, lat):
        x = mx0 + (lon + 180) / 360 * (mx1 - mx0)
        y = my0 + (78 - lat) / (78 + 58) * (my1 - my0)
        return (x, y)
    # faint graticule
    for lon in range(-150, 181, 30):
        x = mx0 + (lon + 180) / 360 * (mx1 - mx0)
        d.line([(x, my0), (x, my1)], fill=(196, 210, 214), width=1)
    for lat in (-30, 0, 30, 60):
        x0y, x1y = proj(-180, lat)[1], proj(180, lat)[1]
        d.line([(mx0, x0y), (mx1, x1y)], fill=(196, 210, 214), width=1)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=MAPLAND, outline=(150, 138, 108))
    # pins, numbered to match the story list
    for num, lon, lat in PINS:
        x, y = proj(lon, lat)
        r = 11
        d.ellipse([x - r, y - r, x + r, y + r], fill=RUST,
                  outline=(255, 255, 255), width=2)
        d.text((x, y - 1), str(num), font=SANS_B(12), fill=(255, 255, 255),
               anchor="mm")
    d.text((24, y1 - 20), "Pins match the numbered stories below",
           font=SANS(11), fill=(70, 78, 92))


def draw_timeline(d, y0, y1):
    d.rectangle([0, y0, W, y1], fill=(236, 230, 216))
    text_center(d, W // 2, y0 + 4, "26 NOVEMBER IN UTC \u2014 ASIA WAKES, THE GULF BURNS, AMERICA SLEEPS IN",
                SANS_B(13), NAVY)
    tx0, tx1 = 40, W - 40
    ty = y0 + 26
    d.line([(tx0, ty), (tx1, ty)], fill=NAVY, width=3)
    for h in (0, 4, 8, 12, 16, 20, 24):
        x = tx0 + h / 24 * (tx1 - tx0)
        d.line([(x, ty - 6), (x, ty + 6)], fill=NAVY, width=2)
    for hour, label in TIMELINE:
        x = tx0 + hour / 24 * (tx1 - tx0)
        d.ellipse([x - 5, ty - 5, x + 5, ty + 5], fill=GOLD,
                  outline=NAVY, width=2)
    # event labels in two rows under the line, alternating, so none collide
    for i, (hour, label) in enumerate(TIMELINE):
        x = tx0 + hour / 24 * (tx1 - tx0)
        ly = ty + 12 if i % 2 == 0 else ty + 24
        d.text((x, ly), label, font=SANS_B(10), fill=INK, anchor="ma")


def wrap_hanging(d, text, fnt, first_w, rest_w):
    """Wrap text where the first line is narrower (tag + number sit on it)
    and later lines use the full width. Returns the wrapped lines."""
    words = text.split()
    lines, cur, w = [], "", first_w
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur, w = word, rest_w
    if cur:
        lines.append(cur)
    return lines


def draw_stories(d, y0, y1):
    d.rectangle([0, y0, W, y1], fill=PAPER)
    cols = [STORIES[i::3] for i in range(3)]
    col_w = 304
    xs = [24, 360, 696]
    f_body = SANS(13)
    f_tag = SANS_B(10)
    f_num = SANS_B(13)
    for ci, col in enumerate(cols):
        x = xs[ci]
        y = y0 + 10
        for num, region, text in col:
            colr = REGION[region]
            # region tag chip + story number share the first line
            tag = region
            tw = d.textlength(tag, font=f_tag) + 12
            d.rounded_rectangle([x, y, x + tw, y + 16], radius=8, fill=colr)
            d.text((x + tw / 2, y + 2), tag, font=f_tag, fill=(255, 255, 255),
                   anchor="ma")
            d.text((x + tw + 6, y + 1), str(num), font=f_num, fill=RUST)
            # body: first line starts after chip+number, rest full width
            first_x = x + tw + 30
            lines = wrap_hanging(d, text, f_body, x + col_w - first_x, col_w)
            ly = y - 1
            for ln in lines[:2]:
                lx = first_x if ln is lines[0] else x
                d.text((lx, ly), ln, font=f_body, fill=INK)
                ly += 16
            y = max(y + 36, ly + 3)
    # divider rules between columns
    for x in (344, 680):
        d.line([(x, y0 + 10), (x, y1 - 8)], fill=(210, 202, 184), width=1)


def draw_footer(d):
    d.rectangle([0, 992, W, H], fill=NAVY)
    d.rectangle([0, 992, W, 996], fill=GOLD)
    text_center(d, W // 2, 1002,
                "26 NOVEMBER 2026  \u2022  30 STORIES  \u2022  10 REGIONS  \u2022  SOURCES: REUTERS / AP / NEWSWIRES",
                SANS_B(13), CREAM)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_hero(d)
    draw_map(d, 280, 496)
    draw_timeline(d, 496, 566)
    draw_stories(d, 566, 992)
    draw_footer(d)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()

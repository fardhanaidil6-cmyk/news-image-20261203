# Broadsheet front-page renderer for Thursday 3 December 2026.
# Written fresh in this session. Pure Python standard library: the
# canvas is a bytearray, text comes from a hand-built 5x7 bitmap font
# stored as rows of five-bit integers, the world map is drawn from
# polygon outlines, and the PNG is encoded with zlib and struct.
# Deterministic: same data, same bytes, every run. No network, no
# third-party packages, no fonts from disk.

import random
import struct
import zlib

import poster_data as data

WIDTH = 1024
HEIGHT = 1024

PAPER = (246, 242, 230)   # warm newsprint
INK = (18, 18, 18)       # near-black
RED = (158, 20, 30)      # headline accent
BLUE = (28, 52, 88)      # kicker blue
SEA = (34, 68, 110)      # map sea
LAND = (232, 222, 196)   # map land
GREY = (112, 107, 94)    # rules and small print
LIGHT = (233, 227, 211)  # panel fill
DARK = (22, 22, 22)      # ticker strip


# ---------------------------------------------------------------- font ----
# Glyphs as seven rows of five bits, most significant bit first.
# I laid these patterns out by hand for this poster.
def _g(*rows):
    return rows


GLYPHS = {
    "A": _g(0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "B": _g(0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    "C": _g(0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    "D": _g(0x1E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x1E),
    "E": _g(0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    "F": _g(0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    "G": _g(0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    "H": _g(0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "I": _g(0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "J": _g(0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    "K": _g(0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    "L": _g(0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    "M": _g(0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    "N": _g(0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    "O": _g(0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "P": _g(0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    "Q": _g(0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    "R": _g(0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    "S": _g(0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    "T": _g(0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    "U": _g(0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "V": _g(0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    "W": _g(0x11, 0x11, 0x11, 0x15, 0x15, 0x1B, 0x11),
    "X": _g(0x11, 0x11, 0x0A, 0x04, 0x0A, 0x11, 0x11),
    "Y": _g(0x11, 0x11, 0x0A, 0x04, 0x04, 0x04, 0x04),
    "Z": _g(0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    "0": _g(0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    "1": _g(0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "2": _g(0x0E, 0x11, 0x01, 0x06, 0x08, 0x10, 0x1F),
    "3": _g(0x1E, 0x01, 0x01, 0x0E, 0x01, 0x01, 0x1E),
    "4": _g(0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    "5": _g(0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    "6": _g(0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    "7": _g(0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    "8": _g(0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    "9": _g(0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    ".": _g(0, 0, 0, 0, 0, 0x0C, 0x0C),
    ",": _g(0, 0, 0, 0, 0x0C, 0x04, 0x08),
    ":": _g(0, 0x0C, 0x0C, 0, 0x0C, 0x0C, 0),
    ";": _g(0, 0x0C, 0x0C, 0, 0x0C, 0x04, 0x08),
    "!": _g(0x04, 0x04, 0x04, 0x04, 0x04, 0, 0x04),
    "?": _g(0x0E, 0x11, 0x01, 0x06, 0x04, 0, 0x04),
    "-": _g(0, 0, 0, 0x0E, 0, 0, 0),
    "/": _g(0x01, 0x02, 0x02, 0x04, 0x08, 0x08, 0x10),
    "%": _g(0x19, 0x1A, 0x02, 0x04, 0x08, 0x0B, 0x13),
    "&": _g(0x0C, 0x12, 0x14, 0x08, 0x15, 0x12, 0x0D),
    "'": _g(0x04, 0x04, 0x08, 0, 0, 0, 0),
    '"': _g(0x0A, 0x0A, 0, 0, 0, 0, 0),
    "(": _g(0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ")": _g(0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    "+": _g(0, 0x04, 0x04, 0x1F, 0x04, 0x04, 0),
    "=": _g(0, 0, 0x1F, 0, 0x1F, 0, 0),
    "#": _g(0x0A, 0x0A, 0x1F, 0x0A, 0x1F, 0x0A, 0x0A),
    "$": _g(0x04, 0x0F, 0x14, 0x0E, 0x05, 0x1E, 0x04),
    "[": _g(0x0E, 0x08, 0x08, 0x08, 0x08, 0x08, 0x0E),
    "]": _g(0x0E, 0x02, 0x02, 0x02, 0x02, 0x02, 0x0E),
    "_": _g(0, 0, 0, 0, 0, 0, 0x1F),
    "<": _g(0x02, 0x04, 0x08, 0x10, 0x08, 0x04, 0x02),
    ">": _g(0x08, 0x04, 0x02, 0x01, 0x02, 0x04, 0x08),
    "*": _g(0, 0x15, 0x0E, 0x1F, 0x0E, 0x15, 0),
    " ": _g(0, 0, 0, 0, 0, 0, 0),
    "•": _g(0, 0, 0x0C, 0x0C, 0, 0, 0),
    "—": _g(0, 0, 0, 0x1F, 0, 0, 0),
}

CHAR_W = 5
CHAR_H = 7


# -------------------------------------------------------------- canvas ----
class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, color):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(color)

    def fill_rect(self, x, y, w, h, color):
        x0 = max(0, x)
        x1 = min(self.w, x + w)
        if x1 <= x0:
            return
        row = bytes(color) * (x1 - x0)
        for yy in range(max(0, y), min(self.h, y + h)):
            i = (yy * self.w + x0) * 3
            self.px[i:i + len(row)] = row

    def hline(self, x, y, w, color, thick=1):
        self.fill_rect(x, y, w, thick, color)

    def vline(self, x, y, h, color, thick=1):
        self.fill_rect(x, y, thick, h, color)

    def box(self, x, y, w, h, color, thick=1):
        self.hline(x, y, w, color, thick)
        self.hline(x, y + h - thick, w, color, thick)
        self.vline(x, y, h, color, thick)
        self.vline(x + w - thick, y, h, color, thick)

    def circle(self, cx, cy, r, color, filled=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d2 = (xx - cx) ** 2 + (yy - cy) ** 2
                if filled and d2 <= r * r:
                    self.set(xx, yy, color)
                elif not filled and abs(d2 - r * r) <= r * 2:
                    self.set(xx, yy, color)

    def line(self, x0, y0, x1, y1, color):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def fill_poly(self, pts, color):
        """Even-odd scanline fill for a simple polygon."""
        ys = [p[1] for p in pts]
        for yy in range(min(ys), max(ys) + 1):
            xs = []
            n = len(pts)
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if (y0 <= yy < y1) or (y1 <= yy < y0):
                    t = (yy - y0) / (y1 - y0)
                    xs.append(int(x0 + t * (x1 - x0)))
            xs.sort()
            for j in range(0, len(xs) - 1, 2):
                self.hline(xs[j], yy, xs[j + 1] - xs[j], color)


# ---------------------------------------------------------------- text ----
def text_width(text, scale):
    return len(text) * (CHAR_W + 1) * scale


def draw_text(cv, x, y, text, scale, color):
    text = text.upper()
    cx = x
    for ch in text:
        glyph = GLYPHS.get(ch, GLYPHS[" "])
        for row in range(CHAR_H):
            bits = glyph[row]
            for col in range(CHAR_W):
                if bits & (1 << (CHAR_W - 1 - col)):
                    cv.fill_rect(cx + col * scale, y + row * scale,
                                 scale, scale, color)
        cx += (CHAR_W + 1) * scale
    return cx


def draw_text_centered(cv, cx, y, text, scale, color):
    draw_text(cv, cx - text_width(text, scale) // 2, y, text, scale, color)


def wrap_text(text, max_width, scale):
    unit = (CHAR_W + 1) * scale
    max_chars = max(1, max_width // unit)
    words = text.split(" ")
    lines = []
    cur = ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if len(trial) <= max_chars:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            while len(word) > max_chars:
                lines.append(word[:max_chars])
                word = word[max_chars:]
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_panel(cv, x, y, w, story, headline_scale, body_scale,
               kicker_color=BLUE, headline_color=INK, h=None,
               icon=None):
    """One news panel: kicker, rule, wrapped headline, wrapped body.
    Returns the y just below the panel content."""
    pad = 10
    inner = w - 2 * pad
    ky = y + 5
    draw_text(cv, x + pad, ky, story["kicker"], 1, kicker_color)
    if icon == "train":
        draw_train(cv, x + w - pad - 92, ky - 4)
    elif icon == "burst":
        draw_burst(cv, x + w - pad - 30, ky + 3, 9)
    y = ky + 10
    cv.hline(x + pad, y, inner, GREY)
    y += 6
    for line in wrap_text(story["headline"], inner, headline_scale):
        draw_text(cv, x + pad, y, line, headline_scale, headline_color)
        y += CHAR_H * headline_scale + 4
    y += 2
    for line in wrap_text(story["body"], inner, body_scale):
        draw_text(cv, x + pad, y, line, body_scale, INK)
        y += CHAR_H * body_scale + 4
    return y


# --------------------------------------------------------- little art ----
def draw_globe(cv, cx, cy, r, color):
    cv.circle(cx, cy, r, color, filled=False)
    cv.circle(cx, cy, r - 1, color, filled=False)
    for dy in (-r // 2, 0, r // 2):
        cv.hline(cx - r + 2, cy + dy, 2 * r - 4, color)
    cv.vline(cx, cy - r, 2 * r, color)
    cv.line(cx - r, cy - r // 2, cx + r, cy + r // 2, color)


def draw_train(cv, x, y):
    """Small red train: engine + two cars, for the Beijing lead.
    18 px tall total, so it stays inside the panel's header band."""
    cv.fill_rect(x, y + 3, 88, 9, RED)
    cv.fill_rect(x + 4, y, 20, 7, RED)
    for wx in (x + 8, x + 34, x + 60):
        cv.fill_rect(wx, y + 5, 12, 5, PAPER)
    for cx in (x + 10, x + 30, x + 50, x + 70, x + 84):
        cv.circle(cx, y + 14, 2, INK)
    cv.hline(x - 4, y + 17, 96, INK, 1)


def draw_burst(cv, cx, cy, r):
    """Starburst for the Kyiv strike panel."""
    for k in range(8):
        ang = k * 3.14159 / 4
        x1 = cx + int(r * 0.4 * _cos(ang))
        y1 = cy + int(r * 0.4 * _sin(ang))
        x2 = cx + int(r * _cos(ang))
        y2 = cy + int(r * _sin(ang))
        cv.line(x1, y1, x2, y2, RED)
    cv.circle(cx, cy, 3, RED)


def _cos(a):
    # small cosine table-free approximation via Taylor is overkill;
    # use the eight fixed directions instead through a lookup.
    return _DIR[int(round(a / (3.14159 / 4))) % 8][0]


def _sin(a):
    return _DIR[int(round(a / (3.14159 / 4))) % 8][1]


_DIR = [(1, 0), (0.7071, 0.7071), (0, 1), (-0.7071, 0.7071),
        (-1, 0), (-0.7071, -0.7071), (0, -1), (0.7071, -0.7071)]


# Continents as rough polygons in a 972 x 84 map box. Kept deliberately
# separated by sea gaps so each landmass reads on its own.
CONTINENTS = [
    # North America: Alaska bulge, Canada, USA, Mexico taper.
    [(42, 22), (72, 10), (150, 6), (220, 8), (278, 14), (298, 26),
     (268, 40), (238, 52), (208, 58), (188, 66), (168, 60), (148, 48),
     (108, 44), (68, 40), (46, 32)],
    # Greenland.
    [(330, 4), (352, 2), (358, 12), (336, 16)],
    # South America.
    [(305, 50), (345, 48), (360, 62), (350, 80), (325, 84), (305, 70)],
    # Europe.
    [(465, 10), (520, 8), (540, 16), (535, 30), (505, 36), (475, 30),
     (462, 20)],
    # Africa.
    [(470, 40), (530, 38), (560, 44), (572, 58), (560, 74), (530, 84),
     (500, 80), (478, 64), (466, 50)],
    # Asia.
    [(548, 8), (700, 6), (850, 8), (940, 12), (945, 28), (920, 40),
     (880, 44), (840, 52), (780, 58), (720, 54), (660, 48), (610, 44),
     (560, 38), (548, 24)],
    # South-East Asian islands.
    [(830, 58), (855, 56), (858, 66), (832, 68)],
    [(880, 60), (900, 58), (904, 66), (884, 68)],
    # Australia.
    [(810, 66), (875, 64), (882, 74), (845, 80), (812, 76)],
]


def draw_map(cv, x, y, w, h):
    """Stylised world map with numbered story markers and a key line."""
    cv.fill_rect(x, y, w, h, SEA)
    for poly in CONTINENTS:
        shifted = [(x + px, y + py) for px, py in poly]
        cv.fill_poly(shifted, LAND)
    # graticule hint: two faint latitude lines
    cv.hline(x, y + 28, w, (52, 92, 140))
    cv.hline(x, y + 56, w, (52, 92, 140))
    # markers: data coords live in a 968x104 box; scale into this one.
    for mx, my, num, _label in data.MAP_MARKERS:
        px = x + int(mx / 968 * w)
        py = y + int(my / 104 * h)
        if num == "5":  # Gaza sits on Lebanon: offset its badge
            cv.circle(px, py, 3, RED)
            bx, by = px + 22, py + 8
            cv.line(px, py, bx, by, RED)
            cv.fill_rect(bx - 8, by - 8, 16, 16, RED)
            draw_text(cv, bx - 3, by - 3, num, 1, PAPER)
        else:
            cv.circle(px, py, 9, RED)
            cv.circle(px, py, 9, PAPER, filled=False)
            draw_text(cv, px - 3, py - 3, num, 1, PAPER)
    # key line under the map, inside the panel
    key = "MAP:  " + "  •  ".join(
        f"{num} {label}" for _mx, _my, num, label in data.MAP_MARKERS)
    draw_text(cv, x + 8, y + h - 12, key, 1, PAPER)


# -------------------------------------------------------------- layout ----
MARGIN = 26
CONTENT_W = WIDTH - 2 * MARGIN


def render():
    cv = Canvas(WIDTH, HEIGHT, PAPER)
    x0 = MARGIN
    y = 14

    # Masthead: globe left, paper name centre, story-count badge right.
    draw_globe(cv, x0 + 26, y + 20, 17, RED)
    draw_text_centered(cv, WIDTH // 2 + 10, y + 2, data.PAPER_NAME, 5, INK)
    badge = data.STORY_COUNT_LINE
    bw = text_width(badge, 1) + 16
    cv.fill_rect(WIDTH - x0 - bw, y + 8, bw, 20, RED)
    draw_text(cv, WIDTH - x0 - bw + 8, y + 13, badge, 1, PAPER)
    y += 46

    # Date line + tagline + double rule.
    draw_text_centered(cv, WIDTH // 2, y, data.DATE_LINE, 3, RED)
    y += CHAR_H * 3 + 6
    draw_text_centered(cv, WIDTH // 2, y, data.TAGLINE, 1, GREY)
    y += 13
    cv.hline(x0, y, CONTENT_W, INK, 3)
    y += 5
    cv.hline(x0, y, CONTENT_W, INK, 1)
    y += 8

    # World map panel.
    map_h = 100
    cv.box(x0, y, CONTENT_W, map_h, INK, 2)
    draw_map(cv, x0 + 2, y + 2, CONTENT_W - 4, map_h - 4)
    y += map_h + 8

    # Lead row: Beijing (wide) + Kyiv (narrow).
    lead_h = 140
    lead_w = 600
    gap = 12
    side_w = CONTENT_W - lead_w - gap
    cv.box(x0, y, lead_w, lead_h, INK, 2)
    cv.fill_rect(x0 + 2, y + 2, lead_w - 4, 24, LIGHT)
    lead_end = draw_panel(cv, x0, y + 2, lead_w, data.LEAD, 3, 2)
    draw_train(cv, x0 + 12, lead_end + 2)
    cv.box(x0 + lead_w + gap, y, side_w, lead_h, INK, 1)
    draw_panel(cv, x0 + lead_w + gap, y, side_w, data.LEAD_SIDE, 2, 2,
               headline_color=RED, icon="burst")
    y += lead_h + 8

    # Second row: three equal panels.
    row2_h = 104
    col_w = (CONTENT_W - 2 * gap) // 3
    for i, story in enumerate(data.ROW_TWO):
        px = x0 + i * (col_w + gap)
        cv.box(px, y, col_w, row2_h, INK, 1)
        draw_panel(cv, px, y, col_w, story, 2, 1)
    y += row2_h + 8

    # Grid: two rows of three compact panels.
    grid_h = 82
    for r in range(2):
        for c in range(3):
            story = data.GRID[r * 3 + c]
            px = x0 + c * (col_w + gap)
            py = y + r * (grid_h + 8)
            cv.box(px, py, col_w, grid_h, INK, 1)
            draw_panel(cv, px, py, col_w, story, 2, 1)
    y += 2 * grid_h + 8 + 8

    # Also today: two columns of one-line briefs.
    cv.hline(x0, y, CONTENT_W, INK, 2)
    y += 7
    draw_text(cv, x0, y, "ALSO TODAY  •  3 DECEMBER 2026", 2, RED)
    y += CHAR_H * 2 + 6
    half = CONTENT_W // 2
    for i, s in enumerate(data.BRIEFS):
        col = i % 2
        row = i // 2
        bx = x0 + col * half
        by = y + row * 11
        draw_text(cv, bx, by, s["kicker"] + ": ", 1, BLUE)
        draw_text(cv, bx + text_width(s["kicker"] + ": ", 1), by,
                  s["body"], 1, INK)
    y += 15 * 11 + 8

    # Markets ticker strip.
    tick_h = 28
    cv.fill_rect(x0, y, CONTENT_W, tick_h, DARK)
    draw_text(cv, x0 + 8, y + 10, data.TICKER, 1, PAPER)
    y += tick_h + 6

    # Reported-today strip.
    draw_text(cv, x0, y, "REPORTED TODAY  •  WHERE AND WHAT", 2, RED)
    y += CHAR_H * 2 + 6
    for stamp, kicker, note, _reg, _fld, _dt in data.TIMELINE:
        draw_text(cv, x0, y, stamp, 1, BLUE)
        draw_text(cv, x0 + 110, y, kicker + ": ", 1, BLUE)
        draw_text(cv, x0 + 110 + text_width(kicker + ": ", 1), y,
                  note, 1, INK)
        y += 11
    y += 4

    # Footer: date check + sources.
    cv.hline(x0, y, CONTENT_W, GREY, 1)
    y += 6
    draw_text(cv, x0, y, data.DATE_CHECK, 1, RED)
    y += 11
    draw_text(cv, x0, y, data.FOOTER, 1, GREY)
    y += 11

    assert y <= HEIGHT, f"layout overflow: final y={y} > {HEIGHT}"
    add_newsprint(cv)
    return cv


def add_newsprint(cv):
    """Deterministic paper grain: darkens a sparse scatter of light
    pixels so the flat-colour page reads as newsprint and the file
    carries real density. Fixed seed, so bytes are reproducible."""
    rng = random.Random(20261203)
    for yy in range(0, HEIGHT, 3):
        for xx in range(0, WIDTH, 3):
            if rng.random() < 0.70:
                i = (yy * WIDTH + xx) * 3
                r, g, b = cv.px[i], cv.px[i + 1], cv.px[i + 2]
                if r > 200 and g > 200 and b > 180:
                    d = rng.randint(10, 26)
                    cv.px[i] = max(0, r - d)
                    cv.px[i + 1] = max(0, g - d)
                    cv.px[i + 2] = max(0, b - d)


# ------------------------------------------------------------------ png ----
def png_bytes(cv):
    raw = bytearray()
    for yy in range(cv.h):
        raw.append(0)  # filter: none
        raw += cv.px[yy * cv.w * 3:(yy + 1) * cv.w * 3]

    def chunk(tag, payload):
        out = struct.pack(">I", len(payload)) + tag + payload
        out += struct.pack(">I", zlib.crc32(tag + payload) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 6))
            + chunk(b"IEND", b""))


def build_entry_png():
    return png_bytes(render())


if __name__ == "__main__":
    import sys
    out = build_entry_png()
    path = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    with open(path, "wb") as fh:
        fh.write(out)
    print(f"wrote {path}: {len(out)} bytes")

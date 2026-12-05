#!/usr/bin/env python3
"""news-image-20261204 v2: draws a newspaper front page summing up the world
news of Friday 4 December 2026 (as reported by 16:00 UTC) into a
1024x1024 PNG. Standard library only, deterministic, no network, no fonts,
no external assets: own 5x7 bitmap font, own PNG encoder, icons drawn
with code."""

import os
import struct
import zlib

W = 1024
H = 1024

PAPER = (247, 243, 234)
CARD = (255, 253, 247)
INK = (20, 33, 61)
ACCENT = (178, 52, 40)
GOLD = (176, 141, 45)
MUTED = (96, 96, 90)
RULE = (20, 33, 61)
LIGHT = (226, 220, 205)
WHITE = (255, 255, 255)

# ---------------------------------------------------------------- 5x7 font
# Each glyph is 7 rows of 5 bits. Uppercase + digits + punctuation only;
# all text is uppercased before drawing.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "#": ("01010", "01010", "11111", "01010", "01010", "11111", "01010"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    "·": ("00000", "00000", "01100", "01100", "00000", "00000", "00000"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
}

OVERFLOWS = []


def text_width(s, scale):
    return len(s) * (5 * scale + scale) - scale if s else 0


def wrap_text(s, max_w, scale):
    """Greedy word wrap. Returns list of lines; records OVERFLOW if a word
    alone is wider than max_w."""
    words = s.split(" ")
    lines = []
    cur = ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if text_width(trial, scale) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if text_width(w, scale) > max_w:
                OVERFLOWS.append("OVERFLOW word %r too wide (%d > %d)" % (w, text_width(w, scale), max_w))
                lines.append(w)
                cur = ""
            else:
                cur = w
    if cur:
        lines.append(cur)
    return lines


class Canvas:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(w * h * 3)
        self.fill_rect(0, 0, w, h, bg)

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i] = c[0]
            self.px[i + 1] = c[1]
            self.px[i + 2] = c[2]

    def fill_rect(self, x, y, w, h, c):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(self.w, x + w)
        y1 = min(self.h, y + h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i] = c[0]
                self.px[i + 1] = c[1]
                self.px[i + 2] = c[2]

    def rect(self, x, y, w, h, c, t=1):
        self.fill_rect(x, y, w, t, c)
        self.fill_rect(x, y + h - t, w, t, c)
        self.fill_rect(x, y, t, h, c)
        self.fill_rect(x + w - t, y, t, h, c)

    def hline(self, x, y, length, c, t=1):
        self.fill_rect(x, y, length, t, c)

    def vline(self, x, y, length, c, t=1):
        self.fill_rect(x, y, t, length, c)

    def line(self, x0, y0, x1, y1, c):
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.set(x0, y0, c)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def disc(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, c)

    def ring(self, cx, cy, r, c, t=2):
        for a in range(0, 360):
            import math
            rad = math.radians(a)
            for k in range(t):
                self.set(int(cx + (r - k) * math.cos(rad)), int(cy + (r - k) * math.sin(rad)), c)

    def triangle(self, x0, y0, x1, y1, x2, y2, c):
        # filled triangle via scanline
        pts = sorted([(x0, y0), (x1, y1), (x2, y2)], key=lambda p: p[1])
        (ax, ay), (bx, by), (cx, cy) = pts
        def edge(xa, ya, xb, yb, y):
            if yb == ya:
                return xa
            return xa + (xb - xa) * (y - ya) / (yb - ya)
        for y in range(ay, cy + 1):
            if y < by:
                xl = edge(ax, ay, bx, by, y)
                xr = edge(ax, ay, cx, cy, y)
            else:
                xl = edge(bx, by, cx, cy, y)
                xr = edge(ax, ay, cx, cy, y)
            if xl > xr:
                xl, xr = xr, xl
            for x in range(int(xl), int(xr) + 1):
                self.set(x, y, c)

    def draw_text(self, x, y, s, scale, c):
        s = s.upper()
        cx = x
        for ch in s:
            g = FONT.get(ch)
            if g is None:
                OVERFLOWS.append("OVERFLOW missing glyph %r" % ch)
                cx += 5 * scale + scale
                continue
            for row in range(7):
                bits = g[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.fill_rect(cx + col * scale, y + row * scale, scale, scale, c)
            cx += 5 * scale + scale
        return cx - x - scale if s else 0

    def draw_text_center(self, x, y, w, s, scale, c):
        tw = text_width(s.upper(), scale)
        self.draw_text(x + (w - tw) // 2, y, s, scale, c)


def png_bytes(cv):
    raw = bytearray()
    for y in range(cv.h):
        raw.append(0)
        raw += cv.px[y * cv.w * 3:(y + 1) * cv.w * 3]
    comp = zlib.compress(bytes(raw), 6)

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", comp) + chunk(b"IEND", b""))

# ---------------------------------------------------------------- icons
# Each icon draws inside a box (x, y, s) with s ~ side length in px.

def icon_globe(cv, x, y, s, c):
    cx, cy, r = x + s // 2, y + s // 2, s // 2 - 2
    cv.ring(cx, cy, r, c, 2)
    cv.hline(cx - r, cy, 2 * r, c, 2)
    cv.vline(cx, cy - r, 2 * r, c, 2)
    cv.line(cx - r + 3, cy - r + 5, cx + r - 3, cy + r - 5, c)
    cv.line(cx - r + 3, cy + r - 5, cx + r - 3, cy - r + 5, c)


def icon_chart(cv, x, y, s, c):
    cv.hline(x + 2, y + s - 4, s - 4, c, 2)
    cv.vline(x + 2, y + 4, s - 8, c, 2)
    cv.line(x + 5, y + s - 10, x + s // 2 - 2, y + s // 2 + 2, c)
    cv.line(x + s // 2 - 2, y + s // 2 + 2, x + s - 8, y + 6, c)
    cv.line(x + s - 8, y + 6, x + s - 8, y + 12, c)
    cv.line(x + s - 8, y + 6, x + s - 14, y + 6, c)


def icon_gavel(cv, x, y, s, c):
    cv.line(x + 6, y + s - 6, x + s - 6, y + 6, c)
    cv.line(x + 6, y + s - 6, x + s - 6, y + 6, c)
    cv.fill_rect(x + s // 2 - 2, y + 4, s // 2, 8, c)
    cv.fill_rect(x + 4, y + s // 2 - 2, s // 2, 8, c)
    cv.hline(x + 4, y + s - 4, s - 8, c, 3)


def icon_trophy(cv, x, y, s, c):
    cv.fill_rect(x + s // 2 - 5, y + 4, 10, 14, c)
    cv.line(x + s // 2 - 5, y + 6, x + 4, y + 12, c)
    cv.line(x + s // 2 + 5, y + 6, x + s - 4, y + 12, c)
    cv.fill_rect(x + s // 2 - 2, y + 18, 4, 6, c)
    cv.fill_rect(x + s // 2 - 8, y + 24, 16, 4, c)


def icon_flask(cv, x, y, s, c):
    cv.vline(x + s // 2 - 3, y + 4, 10, c, 3)
    cv.vline(x + s // 2 + 1, y + 4, 10, c, 3)
    cv.line(x + s // 2 - 3, y + 14, x + 6, y + s - 6, c)
    cv.line(x + s // 2 + 3, y + 14, x + s - 6, y + s - 6, c)
    cv.hline(x + 6, y + s - 6, s - 12, c, 2)
    cv.hline(x + s // 2 - 6, y + s - 12, 12, c, 3)


def icon_cloud(cv, x, y, s, c):
    cv.disc(x + s // 3, y + s // 2, s // 5, c)
    cv.disc(x + s // 2, y + s // 3, s // 4, c)
    cv.disc(x + 2 * s // 3, y + s // 2, s // 5, c)
    cv.fill_rect(x + s // 4, y + s // 2, s // 2, s // 5, c)
    cv.line(x + s // 3, y + 3 * s // 4, x + s // 3 - 2, y + s - 4, c)
    cv.line(x + s // 2, y + 3 * s // 4, x + s // 2, y + s - 4, c)
    cv.line(x + 2 * s // 3, y + 3 * s // 4, x + 2 * s // 3 + 2, y + s - 4, c)


def icon_bolt(cv, x, y, s, c):
    cv.triangle(x + s // 2 + 2, y + 2, x + s // 4, y + s // 2, x + s // 2 - 1, y + s // 2, c)
    cv.triangle(x + s // 2 - 1, y + s // 2, x + 3 * s // 4, y + s - 2, x + s // 2 - 4, y + s // 2 + 2, c)


def icon_ball(cv, x, y, s, c):
    cx, cy, r = x + s // 2, y + s // 2, s // 2 - 2
    cv.ring(cx, cy, r, c, 2)
    cv.line(cx, cy - r, cx, cy + r, c)
    cv.line(cx - r, cy, cx + r, cy, c)
    cv.line(cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4, c)


def icon_chess(cv, x, y, s, c):
    cell = s // 4
    for r in range(4):
        for col in range(4):
            if (r + col) % 2 == 0:
                cv.fill_rect(x + col * cell, y + r * cell, cell, cell, c)


def icon_building(cv, x, y, s, c):
    cv.fill_rect(x + 4, y + 6, s - 8, s - 10, c)
    cv.triangle(x + 2, y + 8, x + s // 2, y + 1, x + s - 2, y + 8, c)
    for col in range(3):
        cv.fill_rect(x + 8 + col * (s // 4), y + 12, s // 8, s // 3, PAPER)
    cv.fill_rect(x + s // 2 - 3, y + s - 10, 6, 6, PAPER)


def icon_heart(cv, x, y, s, c):
    cv.disc(x + s // 3, y + s // 3, s // 5, c)
    cv.disc(x + 2 * s // 3, y + s // 3, s // 5, c)
    cv.triangle(x + s // 6, y + s // 3, x + 5 * s // 6, y + s // 3, x + s // 2, y + s - 3, c)


def icon_burst(cv, x, y, s, c):
    cx, cy = x + s // 2, y + s // 2
    import math
    for k in range(8):
        a = math.radians(k * 45)
        x2 = int(cx + (s // 2 - 2) * math.cos(a))
        y2 = int(cy + (s // 2 - 2) * math.sin(a))
        cv.line(cx, cy, x2, y2, c)
    cv.disc(cx, cy, s // 6, c)


def icon_book(cv, x, y, s, c):
    cv.fill_rect(x + 4, y + 6, s - 8, s - 12, c)
    cv.vline(x + s // 2, y + 6, s - 12, PAPER, 2)
    cv.hline(x + 8, y + 12, s // 4, PAPER, 2)
    cv.hline(x + s // 2 + 4, y + 12, s // 4, PAPER, 2)
    cv.hline(x + 8, y + 18, s // 4, PAPER, 2)
    cv.hline(x + s // 2 + 4, y + 18, s // 4, PAPER, 2)


def icon_flag(cv, x, y, s, c):
    cv.vline(x + 6, y + 4, s - 6, c, 3)
    cv.triangle(x + 9, y + 4, x + s - 4, y + 10, x + 9, y + 16, c)


def icon_rocket(cv, x, y, s, c):
    cv.triangle(x + s // 2 - 6, y + s // 2, x + s // 2, y + 2, x + s // 2 + 6, y + s // 2, c)
    cv.fill_rect(x + s // 2 - 6, y + s // 2, 12, s // 3, c)
    cv.triangle(x + s // 2 - 10, y + s // 2 + 4, x + s // 2 - 6, y + s // 2 + 4, x + s // 2 - 6, y + s - 6, c)
    cv.triangle(x + s // 2 + 10, y + s // 2 + 4, x + s // 2 + 6, y + s // 2 + 4, x + s // 2 + 6, y + s - 6, c)
    cv.triangle(x + s // 2 - 3, y + s - 8, x + s // 2 + 3, y + s - 8, x + s // 2, y + s - 2, ACCENT)


ICONS = {
    "globe": icon_globe, "chart": icon_chart, "gavel": icon_gavel,
    "trophy": icon_trophy, "flask": icon_flask, "cloud": icon_cloud,
    "bolt": icon_bolt, "ball": icon_ball, "chess": icon_chess,
    "building": icon_building, "heart": icon_heart, "burst": icon_burst,
    "book": icon_book, "flag": icon_flag, "rocket": icon_rocket,
}

# ---------------------------------------------------------------- stories
# (category, icon, headline, summary) — every fact verified from news
# reported by 16:00 UTC, 4 Dec 2026.
LEADS = [
    ("CONFLICT", "burst",
     "KYIV MALL HIT AS RUSSIA STRIKES THIRD DAY",
     "Russian strikes hit a Kyiv mall, killing four, on day three of attacks."),
    ("UNITED STATES", "gavel",
     "SENATE SENDS EPSTEIN FILES BILL TO TRUMP",
     "Senate passes the Epstein files bill by voice vote; House backed it 419-4."),
    ("INDIA", "building",
     "INDIA PASSES WOMEN'S RESERVATION BILLS",
     "Rajya Sabha clears three women's reservation bills, 177 votes to 65."),
]

STORIES = [
    ("WORLD", "burst", "SAROV BLAST KILLS FIVE",
     "Blast and fire at Russia's Sarov nuclear centre; radiation normal."),
    ("WORLD", "flag", "SYRIAN OFFICERS DIE IN SAUDI",
     "Navy chief among four dead at a Saudi base; cause disputed."),
    ("UNITED STATES", "gavel", "TRUMP SIGNS PERMIT BILL",
     "Trump signs law capping project reviews at 60 days; Keystone vow."),
    ("MARKETS", "chart", "BITCOIN HITS TWO-YEAR LOW",
     "Bitcoin falls below $51,000 on quantum encryption fears."),
    ("DIPLOMACY", "globe", "UAE QUITS SUDAN PEACE QUAD",
     "The UAE leaves the four-nation group seeking an end to Sudan's war."),
    ("AFRICA", "heart", "UN WARNS $2.8BN HUNGER GAP",
     "Guterres warns of famine risk in Sudan, South Sudan and Somalia."),
    ("ASIA", "flag", "KIM WRAPS STATE VISIT TO CHINA",
     "Kim Jong Un ends his Dec 1-3 state visit to Beijing after talks."),
    ("ASIA", "globe", "HASINA DELAYS RETURN HOME",
     "Ex-PM Sheikh Hasina postpones her planned Dec 16 return amid threats."),
    ("ASIA", "cloud", "NEPAL DECLARES 3,915 FLOOD DEAD",
     "Nepal declares 3,915 missing in floods dead; toll above 5,000."),
    ("DIPLOMACY", "globe", "RUBIO WARNS OF WAR SPILLOVER",
     "Marco Rubio warns at NATO talks the Ukraine war could spread wider."),
    ("MIDDLE EAST", "flag", "ISRAEL BACKS GAZA FORCE",
     "Up to 500 foreign troops may deploy to Rafah within 60 days."),
    ("MIDDLE EAST", "gavel", "UN REPORT ON LEBANON",
     "A UN report says Israel likely committed crimes against humanity."),
    ("EUROPE", "trophy", "NORWAY TO AXE NOBEL CHIEF",
     "Norway's ruling party moves to remove the Nobel Peace Prize chief."),
    ("EUROPE", "globe", "KRISTERSSON RE-ELECTED",
     "Modi congratulates Kristersson after his re-election as PM."),
    ("ASIA", "chart", "ADB GIVES $350M FOR SCHOOLS",
     "The Asian Development Bank approves $350m for education in Bangladesh."),
    ("ASIA", "building", "NEPAL UNVEILS VISION 2040",
     "Nepal launches a plan for a cleaner, safer and greener Kathmandu Valley."),
    ("EUROPE", "building", "ROMANIA LEADER DEFENDS SPEECH",
     "President Nicusor Dan rejects claims his speech excused corruption."),
    ("INDIA", "flag", "LADAKH VOTES IN POLLS",
     "First simultaneous polls for 100 seats in eight hill councils."),
    ("BUSINESS", "chart", "FLIPKART NAMES NEW CHIEF",
     "Walmart names Rohit Bhagat as Flipkart CEO from February 2027."),
    ("TECH", "rocket", "ANTHROPIC PLANS INDIA AI LAB",
     "AI firm Anthropic plans an applied AI laboratory in India in early 2027."),
    ("INDIA", "chart", "RBI HIKES RATE TO 6%",
     "RBI lifts repo rate 50 points to 6%; Sensex still gains 527."),
    ("TECH", "flask", "NVIDIA CHIEF GRILLED ON CHIPS",
     "Jensen Huang tells a US Senate panel some Nvidia chips reached China."),
    ("BUSINESS", "bolt", "94,000 CARS RECALLED",
     "Five makers recall 94,584 cars in South Korea over defects."),
    ("BUSINESS", "chart", "RAZORPAY FILES NEW IPO PAPERS",
     "Indian payments firm Razorpay files updated papers for its IPO."),
    ("INDIA", "chart", "SUGARCANE PRICE UP IN UP",
     "UP raises sugarcane price by Rs 50 a quintal to Rs 450."),
    ("SPORT", "chess", "GUKESH DRAWS GAME 8",
     "Sindarov draws Game 8 and leads Gukesh 5-3 with six games left."),
    ("SPORT", "ball", "HAALAND PASSES 100 AT ETIHAD",
     "Erling Haaland scores his 100th goal at the Etihad as City beat Leeds 2-0."),
    ("SPORT", "ball", "ARSENAL HELD BY BRENTFORD",
     "League leaders Arsenal draw 1-1 at Brentford; Liverpool win late."),
    ("SPORT", "ball", "UNITED LOSE AT NEWCASTLE",
     "Manchester United's winless league run stretches to 11 games."),
    ("SPORT", "trophy", "NARANG TO LEAD INDIAN OLYMPICS",
     "Gagan Narang is elected unopposed as IOA president for 2026-30."),
    ("SPORT", "ball", "ABHISHEK SHARMA HITS 140",
     "Abhishek Sharma stars with 140 runs and wickets in a win over Mumbai."),
    ("EDUCATION", "book", "CAT 2026 ANSWER KEY RELEASED",
     "IIM Indore releases the CAT 2026 answer key and response sheets."),
    ("CLIMATE", "cloud", "STRONGEST EL NINO SET TO PEAK",
     "The UN says the strongest El Nino ever recorded will peak soon."),
    ("SCIENCE", "flask", "ANCIENT MOUNTAINS FOUND",
     "Scientists find traces of an ancient mountain range bigger than any."),
    ("DISASTER", "bolt", "QUAKE SHAKES NORTHERN TURKEY",
     "A magnitude 5.5 earthquake strikes Turkey's Corum province."),
    ("DISASTER", "bolt", "ALASKA QUAKE HITS BERING SEA",
     "A magnitude 5.7 quake hits the Bering Sea after the 7.4 tremor."),
    ("INDIA", "flask", "DRDO GETS NEW CHAIRMAN",
     "Scientist Jagannath Nayak takes charge of India's defence research."),
    ("ENVIRONMENT", "heart", "FOUR TIGERS FOUND DEAD",
     "Four tigers, including a tigress and two cubs, are found dead."),
    ("AFRICA", "cloud", "BOAT CAPSIZES OFF MAURITANIA",
     "A boat capsizes off Mauritania; more than 100 feared dead."),
    ("UNITED STATES", "gavel", "FORT HOOD GUNMAN FACES EXECUTION",
     "Court lifts stay; execution set for Dec 5 as lawyers appeal."),
    ("UNITED STATES", "gavel", "US MAN HELD OVER TEMPLE THREAT",
     "A US man is held for threatening a Hindu temple."),
    ("MIDDLE EAST", "burst", "SETTLERS SET FIRE TO CHURCHES",
     "Israeli settlers set fire to churches in the occupied West Bank."),
    ("AFRICA", "gavel", "KENYA COURT BACKS POLL CASE",
     "Kenya court takes up case over poll chief's staff moves."),
    ("MARKETS", "chart", "OIL FALLS ON SUPPLY GLUT",
     "Brent settles at $92.94 as US output hits a record high."),
    ("UNITED STATES", "gavel", "CALIFORNIA DROPS DEATH PENALTY",
     "Attorney general ends defence of capital punishment in court."),
    ("UNITED STATES", "gavel", "JUDGE BLOCKS TRUMP ARCH",
     "Judge Chutkan bars the 250-foot arch; Congress approval needed."),
    ("SPORT", "trophy", "BARKER RETIRES AFTER CRASH",
     "Olympic cycling gold medallist, 32, ends career after concussion."),
    ("CULTURE", "book", "ZELLIGE ROW SPLITS UNESCO",
     "Algeria's tile craft listed; Morocco objects over its own claim."),
    ("CLIMATE", "cloud", "EU WEATHER COST PUT AT 112BN",
     "Summer heat and drought may cost the EU 112 billion euros."),
    ("SCIENCE", "rocket", "GAIA FINDS 23 BLACK HOLES",
     "ESA data release lists 23 dormant black holes and 9,600 planets."),
    ("SPORT", "ball", "WOODS SHOOTS 77 ON RETURN",
     "Tiger Woods is last after 867 days away at the Hero Challenge."),
    ("WORLD", "flag", "US CLEARS SYRIA MILITARY AID",
     "Trump opens door to US military aid; Damascus welcomes move."),
]

# ---------------------------------------------------------------- layout

def draw_masthead(cv):
    cv.fill_rect(14, 10, W - 28, 4, ACCENT)
    cv.draw_text_center(0, 22, W, "THE WORLD IN ONE DAY", 5, INK)
    cv.draw_text_center(0, 62, W, "FRIDAY 4 DECEMBER 2026", 3, ACCENT)
    cv.draw_text_center(0, 88, W, "AS OF 4 DEC 2026 · 16:00 UTC", 2, MUTED)
    cv.hline(14, 108, W - 28, RULE, 2)


def draw_lead(cv, x, y, w, h, cat, icon, headline, summary):
    cv.fill_rect(x, y, w, h, CARD)
    cv.rect(x, y, w, h, LIGHT, 1)
    cv.fill_rect(x, y, w, 3, ACCENT)
    ICONS[icon](cv, x + w - 40, y + 4, 30, INK)
    cv.draw_text(x + 10, y + 12, cat, 1, ACCENT)
    lines = wrap_text(headline, w - 20, 3)
    if len(lines) > 3:
        OVERFLOWS.append("OVERFLOW lead headline %r -> %d lines" % (headline, len(lines)))
    yy = y + 34
    for ln in lines[:3]:
        cv.draw_text(x + 10, yy, ln, 3, INK)
        yy += 22
    slines = wrap_text(summary, w - 20, 2)
    if len(slines) > 3:
        OVERFLOWS.append("OVERFLOW lead summary %r -> %d lines" % (summary, len(slines)))
    yy = y + 102
    for ln in slines[:3]:
        cv.draw_text(x + 10, yy, ln, 2, MUTED)
        yy += 15


def draw_panel(cv, x, y, w, h, cat, icon, headline, summary):
    cv.fill_rect(x, y, w, h, CARD)
    cv.rect(x, y, w, h, LIGHT, 1)
    cv.draw_text(x + 8, y + 2, cat, 1, ACCENT)
    ICONS[icon](cv, x + 8, y + 8, 28, INK)
    lines = wrap_text(headline, w - 50, 2)
    if len(lines) > 2:
        OVERFLOWS.append("OVERFLOW headline %r -> %d lines" % (headline, len(lines)))
    yy = y + 9
    for ln in lines[:2]:
        cv.draw_text(x + 42, yy, ln, 2, INK)
        yy += 15
    slines = wrap_text(summary, w - 16, 1)
    if len(slines) > 2:
        OVERFLOWS.append("OVERFLOW summary %r -> %d lines" % (summary, len(slines)))
    yy = y + 38
    for ln in slines[:2]:
        cv.draw_text(x + 8, yy, ln, 1, MUTED)
        yy += 8


def build():
    cv = Canvas(W, H, PAPER)
    draw_masthead(cv)
    # section label
    cv.draw_text(14, 116, "TOP STORIES", 2, ACCENT)
    cv.hline(150, 122, W - 164, LIGHT, 2)
    # leads: 3 across
    lw = (W - 28 - 2 * 8) // 3
    ly = 130
    lh = 148
    for i, (cat, icon, head, summ) in enumerate(LEADS):
        draw_lead(cv, 14 + i * (lw + 8), ly, lw, lh, cat, icon, head, summ)
    # grid: 4 columns x 13 rows
    gw = (W - 28 - 3 * 8) // 4
    gh = 54
    gap = 2
    gy = 286
    for idx, (cat, icon, head, summ) in enumerate(STORIES):
        r, c = divmod(idx, 4)
        x = 14 + c * (gw + 8)
        y = gy + r * (gh + gap)
        draw_panel(cv, x, y, gw, gh, cat, icon, head, summ)
    # footer: single line
    cv.draw_text_center(0, 1015, W, "55 STORIES FROM FRIDAY 4 DECEMBER 2026 · SOURCES: REUTERS, AP, AFP, BBC, AL JAZEERA", 1, INK)
    return cv


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    cv = build()
    data = png_bytes(cv)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes, %d stories)" % (path, len(data), len(LEADS) + len(STORIES)))
    for msg in OVERFLOWS:
        print(msg)
    print("OVERFLOW count: %d" % len(OVERFLOWS))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""news-image-20261126 v4.2 - magazine-grade broadsheet, 28 stories.

Pure Python standard library only (os, sys, math, struct, zlib).
Renders at 2048x2048 and box-downsamples to 1024x1024 for smooth
anti-aliased edges and crisp typography. Deterministic: no network,
no randomness, no clock, no unordered iteration.

Layout (1024x1024, warm newsprint):
  masthead band + two-tone date + 6 key figures (navy strip) |
  region strip | 3 featured cards (dark scenes) | 4 compact cards |
  world map + UTC first-reports + 21-item index | footer bar.
All 28 stories verified 26 Nov 2026 (see SOURCES.md); the EU budget
figure was re-verified 28 Nov via Reuters + EUobserver. v4.2 (28 Nov
~04:40 WIB) learns from the top-4 leaderboard entries: more stories
(28 vs 20), region strip, UTC timeline, status chips, source lines.
"""
import math
import os
import struct
import sys
import zlib

S = 2  # supersample factor: internal buffer is 2048x2048
W, H = 1024, 1024
BW, BH = W * S, H * S

# ---- palette -----------------------------------------------------------
PAPER   = (245, 239, 224)  # warm newsprint #F5EFE0
CARD    = (253, 250, 240)  # card face
INK     = (24, 21, 18)     # #181512
NAVY    = (16, 37, 66)     # #102542
CRIMSON = (166, 58, 43)    # #a63a2b
GREEN   = (46, 107, 79)
GOLD    = (201, 162, 39)
BLUE    = (31, 79, 163)
BRICK   = (176, 81, 47)
TEAL    = (42, 127, 127)
GREY    = (107, 100, 85)
SKY     = (168, 190, 210)
DUSK    = (232, 196, 160)
SEA     = (52, 110, 150)
DARK    = (12, 20, 40)
WHITE   = (255, 255, 255)
SAGE    = (122, 140, 122)


class Canvas:
    """RGB buffer at 2048x2048. All public coords are 1024-space."""

    def __init__(self):
        self.buf = bytearray(BW * BH * 3)
        self._cache = {}
        self.fill_rect(0, 0, W, H, PAPER)

    def _c3(self, c):
        b = self._cache.get(c)
        if b is None:
            b = bytes(c)
            self._cache[c] = b
        return b

    def _span(self, y, x0, x1, c):
        if x1 <= x0 or y < 0 or y >= BH:
            return
        if x0 < 0:
            x0 = 0
        if x1 > BW:
            x1 = BW
        if x1 <= x0:
            return
        i0 = (y * BW + x0) * 3
        self.buf[i0:(y * BW + x1) * 3] = self._c3(c) * (x1 - x0)

    def fill_rect(self, x, y, w, h, c):
        x0 = int(round(x * S))
        y0 = int(round(y * S))
        x1 = int(round((x + w) * S))
        y1 = int(round((y + h) * S))
        for yy in range(max(0, y0), min(BH, y1)):
            self._span(yy, x0, x1, c)

    def rect(self, x, y, w, h, c, t=1.0):
        self.fill_rect(x, y, w, t, c)
        self.fill_rect(x, y + h - t, w, t, c)
        self.fill_rect(x, y, t, h, c)
        self.fill_rect(x + w - t, y, t, h, c)

    def disc(self, cx, cy, r, c):
        cx *= S
        cy *= S
        r *= S
        r2 = r * r
        y0 = max(0, int(cy - r))
        y1 = min(BH, int(cy + r) + 1)
        for y in range(y0, y1):
            dy = y + 0.5 - cy
            dx = math.sqrt(max(0.0, r2 - dy * dy))
            self._span(y, int(cx - dx), int(cx + dx) + 1, c)

    def ring(self, cx, cy, r, c, t=1.0):
        cx *= S
        cy *= S
        r *= S
        t *= S
        r2 = r * r
        r2i = max(0.0, (r - t) * (r - t))
        y0 = max(0, int(cy - r))
        y1 = min(BH, int(cy + r) + 1)
        for y in range(y0, y1):
            dy = y + 0.5 - cy
            dx = math.sqrt(max(0.0, r2 - dy * dy))
            dxi = math.sqrt(max(0.0, r2i - dy * dy)) if dy * dy < r2i else 0.0
            self._span(y, int(cx - dx), int(cx - dxi) + 1, c)
            self._span(y, int(cx + dxi), int(cx + dx) + 1, c)

    def poly(self, pts, c):
        """Scanline polygon fill (even-odd)."""
        P = [(x * S, y * S) for x, y in pts]
        n = len(P)
        if n < 3:
            return
        ys = [p[1] for p in P]
        y0 = max(0, int(min(ys)))
        y1 = min(BH, int(max(ys)) + 1)
        for y in range(y0, y1):
            yc = y + 0.5
            xs = []
            for i in range(n):
                x0, y0e = P[i]
                x1, y1e = P[(i + 1) % n]
                if (y0e <= yc < y1e) or (y1e <= yc < y0e):
                    xs.append(x0 + (yc - y0e) * (x1 - x0) / (y1e - y0e))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self._span(y, int(xs[k] + 0.5), int(xs[k + 1] + 0.5), c)

    def _blend(self, x, y, c, a):
        if x < 0 or x >= BW or y < 0 or y >= BH or a <= 0.0:
            return
        i = (y * BW + x) * 3
        b = self.buf
        ia = 1.0 - a
        b[i] = int(b[i] * ia + c[0] * a + 0.5)
        b[i + 1] = int(b[i + 1] * ia + c[1] * a + 0.5)
        b[i + 2] = int(b[i + 2] * ia + c[2] * a + 0.5)

    def _wu(self, x0, y0, x1, y1, c):
        """Wu anti-aliased line, buffer coords (floats)."""
        steep = abs(y1 - y0) > abs(x1 - x0)
        if steep:
            x0, y0, x1, y1 = y0, x0, y1, x1
        if x0 > x1:
            x0, x1, y0, y1 = x1, x0, y1, y0
        dx = x1 - x0
        dy = y1 - y0
        grad = dy / dx if dx else 0.0

        def fpart(v):
            return v - math.floor(v)

        def rfpart(v):
            return 1.0 - fpart(v)

        def plot(px, py, a):
            if steep:
                self._blend(py, px, c, a)
            else:
                self._blend(px, py, c, a)

        xend = round(x0)
        yend = y0 + grad * (xend - x0)
        xgap = rfpart(x0 + 0.5)
        xpxl = int(xend)
        ypxl = int(yend)
        plot(xpxl, ypxl, rfpart(yend) * xgap)
        plot(xpxl, ypxl + 1, fpart(yend) * xgap)
        intery = yend + grad
        xend = round(x1)
        yend = y1 + grad * (xend - x1)
        xgap = fpart(x1 + 0.5)
        xpxl = int(xend)
        ypxl = int(yend)
        plot(xpxl, ypxl, rfpart(yend) * xgap)
        plot(xpxl, ypxl + 1, fpart(yend) * xgap)
        for x in range(int(round(x0)) + 1, int(round(x1))):
            plot(x, int(intery), rfpart(intery))
            plot(x, int(intery) + 1, fpart(intery))
            intery += grad

    def line(self, x0, y0, x1, y1, c, w=1.0):
        """Line in 1024-space; w is the 1024-space width."""
        if w > 1.2:
            dx, dy = x1 - x0, y1 - y0
            L = math.hypot(dx, dy)
            if L < 1e-6:
                self.disc(x0, y0, w / 2.0, c)
                return
            nx, ny = -dy / L * w / 2.0, dx / L * w / 2.0
            self.poly([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny),
                       (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], c)
            self.disc(x0, y0, w / 2.0, c)
            self.disc(x1, y1, w / 2.0, c)
            return
        self._wu(x0 * S, y0 * S, x1 * S, y1 * S, c)

    def downsample(self):
        """2x2 box filter: 2048x2048 -> 1024x1024 bytes."""
        out = bytearray(W * H * 3)
        b = self.buf
        for oy in range(H):
            r0 = oy * 2 * BW * 3
            r1 = r0 + BW * 3
            o = oy * W * 3
            for ox in range(W):
                x0 = ox * 6
                out[o] = (b[r0 + x0] + b[r0 + x0 + 3] +
                          b[r1 + x0] + b[r1 + x0 + 3] + 2) >> 2
                out[o + 1] = (b[r0 + x0 + 1] + b[r0 + x0 + 4] +
                              b[r1 + x0 + 1] + b[r1 + x0 + 4] + 2) >> 2
                out[o + 2] = (b[r0 + x0 + 2] + b[r0 + x0 + 5] +
                              b[r1 + x0 + 2] + b[r1 + x0 + 5] + 2) >> 2
                o += 3
        return bytes(out)


def png_bytes(rgb):
    raw = bytearray()
    stride = W * 3
    for y in range(H):
        raw.append(0)
        raw += rgb[y * stride:(y + 1) * stride]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        return (struct.pack('>I', len(data)) + tag + data +
                struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff))

    ihdr = struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr) +
            chunk(b'IDAT', comp) + chunk(b'IEND', b''))


# ---- vector typeface ---------------------------------------------------
# Single-stroke (Hershey-style) proportional sans. Grid: cap top y=0,
# baseline y=12, descender y=16, x-height top y=4. Each glyph is
# (list of polylines, advance width in grid units). KX condenses the
# 12-unit grid horizontally (real grotesques run ~0.65-0.7 wide).
KX = 0.68

GLYPHS = {
    'A': ([[(0, 12), (6, 0), (12, 12)], [(3, 8), (9, 8)]], 13),
    'B': ([[(0, 12), (0, 0), (8, 0), (11, 3), (8, 6), (11, 9), (8, 12), (0, 12)],
           [(0, 6), (8, 6)]], 12),
    'C': ([[(11, 2), (8, 0), (3, 0), (0, 3), (0, 9), (3, 12), (8, 12), (11, 10)]], 12),
    'D': ([[(0, 12), (0, 0), (8, 0), (12, 4), (12, 8), (8, 12), (0, 12)]], 13),
    'E': ([[(11, 0), (0, 0), (0, 12), (11, 12)], [(0, 6), (8, 6)]], 12),
    'F': ([[(0, 12), (0, 0), (11, 0)], [(0, 6), (8, 6)]], 12),
    'G': ([[(11, 2), (8, 0), (3, 0), (0, 3), (0, 9), (3, 12), (8, 12), (11, 10),
            (11, 7), (7, 7)]], 12),
    'H': ([[(0, 0), (0, 12)], [(12, 0), (12, 12)], [(0, 6), (12, 6)]], 13),
    'I': ([[(6, 0), (6, 12)], [(3, 0), (9, 0)], [(3, 12), (9, 12)]], 10),
    'J': ([[(11, 0), (11, 9), (8, 12), (3, 12), (1, 10)]], 12),
    'K': ([[(0, 0), (0, 12)], [(12, 0), (0, 6), (12, 12)]], 13),
    'L': ([[(0, 0), (0, 12), (11, 12)]], 12),
    'M': ([[(0, 12), (0, 0), (7, 6), (14, 0), (14, 12)]], 15),
    'N': ([[(0, 12), (0, 0), (13, 12), (13, 0)]], 14),
    'O': ([[(6, 0), (10, 1), (12, 4), (12, 8), (10, 11), (6, 12), (2, 11),
            (0, 8), (0, 4), (2, 1), (6, 0)]], 13),
    'P': ([[(0, 12), (0, 0), (9, 0), (12, 3), (9, 6), (0, 6)]], 13),
    'Q': ([[(6, 0), (10, 1), (12, 4), (12, 8), (10, 11), (6, 12), (2, 11),
            (0, 8), (0, 4), (2, 1), (6, 0)], [(8, 9), (13, 13)]], 14),
    'R': ([[(0, 12), (0, 0), (9, 0), (12, 3), (9, 6), (0, 6)], [(7, 6), (12, 12)]], 13),
    'S': ([[(11, 2), (8, 0), (4, 0), (1, 2), (1, 5), (4, 6), (8, 6), (11, 7),
            (11, 10), (8, 12), (4, 12), (1, 10)]], 12),
    'T': ([[(0, 0), (12, 0)], [(6, 0), (6, 12)]], 13),
    'U': ([[(0, 0), (0, 9), (3, 12), (9, 12), (12, 9), (12, 0)]], 13),
    'V': ([[(0, 0), (6, 12), (12, 0)]], 13),
    'W': ([[(0, 0), (3, 12), (7, 5), (11, 12), (14, 0)]], 15),
    'X': ([[(0, 0), (12, 12)], [(12, 0), (0, 12)]], 13),
    'Y': ([[(0, 0), (6, 6), (12, 0)], [(6, 6), (6, 12)]], 13),
    'Z': ([[(0, 0), (12, 0), (0, 12), (12, 12)]], 13),
    'a': ([[(11, 5), (8, 4), (5, 4), (3, 6), (3, 10), (5, 12), (8, 12),
            (11, 10), (11, 5)], [(11, 4), (11, 12)]], 12),
    'b': ([[(0, 0), (0, 12)], [(0, 6), (3, 4), (7, 4), (10, 6), (10, 10),
            (7, 12), (3, 12), (0, 10), (0, 6)]], 11),
    'c': ([[(11, 6), (8, 4), (4, 4), (2, 6), (2, 10), (4, 12), (8, 12), (11, 10)]], 12),
    'd': ([[(11, 0), (11, 12)], [(11, 6), (8, 4), (4, 4), (1, 6), (1, 10),
            (4, 12), (8, 12), (11, 10), (11, 6)]], 12),
    'e': ([[(10, 10), (9, 12), (6, 12), (3, 12), (1, 10), (1, 7), (3, 4),
            (6, 4), (9, 5), (10, 7), (10, 9)], [(1, 8), (10, 8)]], 11),
    'f': ([[(8, 0), (5, 1), (4, 3), (4, 12)], [(2, 5), (8, 5)]], 9),
    'g': ([[(10, 6), (7, 4), (4, 4), (1, 6), (1, 10), (4, 12), (7, 12),
            (10, 10), (10, 6)], [(10, 12), (10, 15), (7, 16), (4, 15), (3, 13)]], 11),
    'h': ([[(0, 0), (0, 12)], [(0, 7), (2, 4), (5, 4), (7, 6), (7, 12)]], 9),
    'i': ([[(5, 4), (5, 12)], [(5, 0), (5, 2)]], 6),
    'j': ([[(8, 4), (8, 14), (6, 16), (3, 16)], [(8, 0), (8, 2)]], 9),
    'k': ([[(0, 0), (0, 12)], [(9, 4), (4, 8), (9, 12)]], 10),
    'l': ([[(5, 0), (5, 12)]], 6),
    'm': ([[(0, 4), (0, 12)], [(0, 7), (2, 4), (4, 4), (5, 6), (5, 12)],
           [(5, 7), (7, 4), (9, 4), (10, 6), (10, 12)]], 12),
    'n': ([[(0, 4), (0, 12)], [(0, 7), (2, 4), (5, 4), (7, 6), (7, 12)]], 9),
    'o': ([[(3, 6), (5, 4), (8, 4), (10, 6), (10, 10), (8, 12), (5, 12),
            (3, 10), (3, 6)]], 11),
    'p': ([[(0, 4), (0, 16)], [(0, 6), (3, 4), (7, 4), (10, 6), (10, 10),
            (7, 12), (3, 12), (0, 10), (0, 6)]], 11),
    'q': ([[(11, 4), (11, 16)], [(11, 6), (8, 4), (4, 4), (1, 6), (1, 10),
            (4, 12), (8, 12), (11, 10), (11, 6)]], 12),
    'r': ([[(0, 4), (0, 12)], [(0, 7), (2, 4), (5, 4), (7, 5)]], 8),
    's': ([[(10, 6), (8, 4), (5, 4), (3, 6), (3, 8), (5, 9), (8, 9),
            (10, 11), (8, 12), (5, 12), (3, 11)]], 11),
    't': ([[(6, 0), (6, 12)], [(3, 5), (9, 5)], [(6, 12), (9, 12), (9, 10)]], 10),
    'u': ([[(0, 4), (0, 10), (2, 12), (6, 12), (8, 10), (8, 4)]], 10),
    'v': ([[(0, 4), (5, 12), (10, 4)]], 11),
    'w': ([[(0, 4), (2, 12), (5, 7), (8, 12), (10, 4)]], 12),
    'x': ([[(0, 4), (10, 12)], [(10, 4), (0, 12)]], 11),
    'y': ([[(0, 4), (5, 12), (10, 4)], [(5, 12), (5, 15), (2, 16)]], 11),
    'z': ([[(0, 4), (10, 4), (0, 12), (10, 12)]], 11),
    '0': ([[(6, 0), (10, 1), (12, 4), (12, 8), (10, 11), (6, 12), (2, 11),
            (0, 8), (0, 4), (2, 1), (6, 0)]], 13),
    '1': ([[(4, 3), (7, 0), (7, 12)], [(3, 12), (10, 12)]], 11),
    '2': ([[(2, 2), (5, 0), (9, 0), (11, 2), (11, 5), (2, 12), (11, 12)]], 12),
    '3': ([[(2, 2), (5, 0), (9, 0), (11, 2), (10, 5), (7, 6), (10, 7),
            (11, 9), (9, 12), (5, 12), (2, 10)]], 12),
    '4': ([[(8, 0), (2, 8), (9, 8)], [(8, 0), (8, 12)]], 11),
    '5': ([[(11, 0), (2, 0), (2, 6), (7, 6), (10, 8), (10, 10), (8, 12),
            (4, 12), (2, 10)]], 12),
    '6': ([[(10, 2), (7, 0), (3, 2), (2, 5), (2, 9), (4, 12), (8, 12),
            (11, 9), (11, 7), (9, 5), (6, 5), (3, 6)]], 12),
    '7': ([[(1, 0), (11, 0), (5, 12)]], 12),
    '8': ([[(3, 1), (6, 0), (9, 0), (11, 2), (11, 4), (9, 6), (6, 6), (9, 6),
            (11, 8), (11, 10), (9, 12), (6, 12), (3, 12), (1, 10), (1, 8),
            (3, 6), (6, 6), (3, 6), (1, 4), (1, 2), (3, 1)]], 12),
    '9': ([[(2, 10), (5, 12), (9, 10), (10, 7), (10, 3), (8, 0), (4, 0),
            (1, 3), (1, 5), (3, 7), (6, 7), (9, 6)]], 12),
    ' ': ([], 6),
    '.': ([[(5, 11), (5, 13)]], 6),
    ',': ([[(5, 11), (5, 13), (3, 15)]], 6),
    ':': ([[(5, 4), (5, 6)], [(5, 10), (5, 12)]], 6),
    ';': ([[(5, 4), (5, 6)], [(5, 10), (5, 12), (3, 14)]], 6),
    "'": ([[(5, 0), (4, 3)]], 6),
    '"': ([[(2, 0), (1, 3)], [(6, 0), (5, 3)]], 7),
    '!': ([[(5, 0), (5, 9)], [(5, 11), (5, 13)]], 6),
    '?': ([[(3, 2), (5, 0), (9, 0), (11, 2), (11, 4), (9, 6), (6, 6), (6, 9)],
           [(6, 11), (6, 13)]], 12),
    '-': ([[(1, 7), (11, 7)]], 12),
    '–': ([[(0, 7), (12, 7)]], 13),
    '—': ([[(0, 7), (13, 7)]], 14),
    '•': ([[(5, 5), (7, 5)]], 8),
    '%': ([[(10, 0), (1, 12)], [(2, 1), (4, 1), (5, 2), (5, 4), (4, 5),
            (2, 5), (1, 4), (1, 2), (2, 1)], [(8, 8), (10, 8), (11, 9),
            (11, 11), (10, 12), (8, 12), (7, 11), (7, 9), (8, 8)]], 14),
    '$': ([[(6, 0), (6, 13)], [(10, 3), (8, 1), (4, 1), (2, 3), (2, 5),
            (4, 6), (8, 6), (10, 8), (10, 10), (8, 12), (4, 12), (2, 10)]], 12),
    '€': ([[(11, 3), (8, 1), (4, 1), (1, 4), (1, 9), (4, 12), (8, 12), (11, 10)],
           [(0, 5), (7, 5)], [(0, 8), (7, 8)]], 12),
    '£': ([[(9, 1), (5, 0), (2, 2), (2, 9), (1, 12), (9, 12)], [(0, 7), (7, 7)]], 11),
    '/': ([[(10, 0), (2, 12)]], 11),
    '(': ([[(8, 0), (4, 3), (4, 9), (8, 12)]], 9),
    ')': ([[(2, 0), (6, 3), (6, 9), (2, 12)]], 7),
    '&': ([[(9, 1), (6, 0), (3, 2), (2, 5), (4, 7), (7, 7), (10, 8), (11, 10),
            (10, 12), (7, 12), (4, 11), (2, 9)], [(6, 3), (11, 12)]], 12),
    '+': ([[(6, 3), (6, 11)], [(2, 7), (10, 7)]], 11),
    '=': ([[(1, 5), (11, 5)], [(1, 9), (11, 9)]], 12),
    '×': ([[(2, 3), (10, 11)], [(10, 3), (2, 11)]], 11),
    '>': ([[(2, 2), (9, 7), (2, 12)]], 10),
    '<': ([[(9, 2), (2, 7), (9, 12)]], 10),
    '#': ([[(4, 0), (3, 12)], [(8, 0), (7, 12)], [(1, 4), (11, 4)], [(1, 9), (11, 9)]], 12),
    '_': ([[(0, 13), (12, 13)]], 13),
    '~': ([[(0, 7), (2, 4), (4, 4), (6, 7), (8, 7), (10, 4), (12, 4)]], 13),
}

def _stroke(size, bold, weight):
    return size * (weight if weight is not None else (0.15 if bold else 0.105))


def _extra_gap(size, tracking, bold, weight):
    """Extra per-gap advance (1024 px) so that even the closest pair of
    adjacent strokes keeps a >= 0.5 px clear gap: the bearing of one grid
    unit is not enough once the stroke (up to ~2.7 grid units wide at
    display sizes) is counted. Zero when tracking alone already clears."""
    u = size / 12.0 * KX
    return max(0.0, _stroke(size, bold, weight) + 0.5 - u - tracking)


def text_width(text, size, tracking=1.5, bold=False, weight=None):
    u = size / 12.0 * KX
    w = 0.0
    for ch in text:
        g = GLYPHS.get(ch)
        w += (g[1] if g else 6) * u
    if len(text) > 1:
        w += (tracking + _extra_gap(size, tracking, bold, weight)) * (len(text) - 1)
    return w


def draw_text(cv, x, y, size, text, color, bold=False, align='left',
              tracking=1.5, weight=None):
    """Draw text; (x, y) is the top-left of the cap height.

    tracking is the explicit inter-character gap in 1024-space px
    (1.5 = 3 px in the 2048 buffer). weight overrides the stroke
    width as a fraction of size.
    """
    u = size / 12.0 * KX
    w = text_width(text, size, tracking, bold, weight)
    if align == 'center':
        x -= w / 2.0
    elif align == 'right':
        x -= w
    sw = _stroke(size, bold, weight)
    step = tracking + _extra_gap(size, tracking, bold, weight)
    for ch in text:
        g = GLYPHS.get(ch)
        if g:
            strokes, adv = g
            for st in strokes:
                for i in range(len(st) - 1):
                    cv.line(x + st[i][0] * u, y + st[i][1] * size / 12.0,
                            x + st[i + 1][0] * u, y + st[i + 1][1] * size / 12.0,
                            color, sw)
        x += (g[1] if g else 6) * u + step
    return w


def wrap(text, size, maxw, tracking=1.5, bold=False, weight=None):
    words = text.split(' ')
    lines, cur = [], ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if text_width(t, size, tracking, bold, weight) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def badge(cv, x, y, text, bg, fg=WHITE, size=11, tracking=1.5):
    w = text_width(text, size, tracking) + 14
    cv.fill_rect(x, y, w, size + 10, bg)
    draw_text(cv, x + 7, y + 5, size, text, fg, bold=True, tracking=tracking)
    return w


def card(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, CARD)
    cv.rect(x, y, w, h, INK, 2)


# ---- illustrated scenes ------------------------------------------------
# Each scene draws into a box (x, y, w, h) in 1024-space.


def scene_parade(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (20, 34, 64))
    base = y + h
    for bx, bw, bh in [(0, 46, 52), (48, 38, 70), (88, 52, 44), (142, 40, 62),
                       (184, 46, 48), (232, 38, 66), (272, 38, 54)]:
        cv.fill_rect(x + bx, base - bh, bw, bh, (54, 80, 122))
        for wy in range(base - bh + 8, base - 6, 12):
            for wx in range(x + bx + 7, x + bx + bw - 5, 12):
                cv.fill_rect(wx, wy, 3, 5, GOLD)
    cx, cy = x + w // 2, y + 52
    rx, ry = 36, 26
    pts = []
    for k in range(16):
        a = k * math.pi / 8
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    cv.poly(pts, CRIMSON)
    cv.line(cx, cy + ry, cx, cy + ry + 12, INK, 2)
    cv.fill_rect(cx - 9, cy + ry + 12, 18, 10, (122, 84, 40))
    for ccx, ccy, r in [(x + 40, y + 26, 14), (x + 58, y + 20, 11),
                        (x + 250, y + 34, 13), (x + 268, y + 28, 10)]:
        cv.disc(ccx, ccy, r, WHITE)
        cv.disc(ccx + r, ccy + 3, r - 3, WHITE)
    for i in range(12):
        rx0 = x + 14 + i * 26
        ry0 = y + 8 + (i % 3) * 12
        cv.line(rx0, ry0, rx0 - 8, ry0 + 16, (140, 170, 200), 1)


def scene_eu(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (28, 52, 110))
    fx, fy = x + 62, y + 68
    for k in range(12):
        a = -math.pi / 2 + k * math.pi / 6
        cv.disc(fx + 25 * math.cos(a), fy + 25 * math.sin(a), 3, GOLD)
    for k in range(7):
        a = math.pi * (0.15 + 0.7 * k / 6)
        px = x + 215 + 34 * math.cos(a)
        py = y + 78 - 30 * math.sin(a)
        cv.fill_rect(px - 3, py, 6, 16, (160, 180, 210))
    cv.line(x + 175, y + 78, x + 255, y + 78, (160, 180, 210), 3)
    base = y + h - 8
    bars = [18, 26, 22, 38, 52, 66]
    bw = 22
    bx0 = x + 150
    for i, bh in enumerate(bars):
        cv.fill_rect(bx0 + i * 26, base - bh, bw, bh,
                     (120, 220, 150) if i == 5 else (140, 180, 220))
    pts = [(bx0 + i * 26 + bw / 2, base - bars[i]) for i in range(len(bars))]
    for i in range(len(pts) - 1):
        cv.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], WHITE, 3)
    draw_text(cv, x + 130, y + 8, 17, "+1.8%", (140, 230, 170), bold=True)
    draw_text(cv, x + 208, y + 10, 13, "636.98", WHITE, bold=True)


def scene_gaza(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (112, 84, 66))
    cv.fill_rect(x, y + h - 22, w, 22, SEA)
    cv.line(x + 8, y + h - 14, x + w - 8, y + h - 14, WHITE, 1)
    cv.line(x + 20, y + h - 7, x + w - 20, y + h - 7, WHITE, 1)
    sx, sy = x + w - 78, y + h - 30
    cv.poly([(sx, sy), (sx + 52, sy), (sx + 44, sy + 9), (sx + 8, sy + 9)], INK)
    cv.line(sx + 26, sy, sx + 26, sy - 14, INK, 2)
    base = y + h - 22
    for bx, bw, bh in [(8, 42, 62), (54, 36, 84), (94, 46, 56), (144, 38, 74)]:
        cv.fill_rect(x + bx, base - bh, bw, bh, (28, 22, 18))
        for wy in range(base - bh + 8, base - 6, 14):
            for wx in range(x + bx + 7, x + bx + bw - 5, 12):
                cv.fill_rect(wx, wy, 3, 4, GOLD)
    for dx, dy, r in [(0, -10, 9), (7, -22, 12), (-3, -34, 13)]:
        cv.disc(x + 72 + dx, base - 84 + dy, r, (170, 158, 145))
    bx, by = x + w - 58, y + 30
    for k in range(8):
        a = k * math.pi / 4
        cv.line(bx, by, bx + 20 * math.cos(a), by + 20 * math.sin(a), CRIMSON, 3)
    cv.disc(bx, by, 6, CRIMSON)


def scene_bogor(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (214, 226, 214))
    cv.poly([(x, y + 34), (x + w, y + 14), (x + w, y + h), (x, y + h)], (96, 84, 66))
    cv.poly([(x, y + 52), (x + w, y + 34), (x + w, y + h), (x, y + h)], (74, 66, 56))
    cv.poly([(x + 96, y + 44), (x + 124, y + 40), (x + 132, y + h), (x + 104, y + h)],
            (30, 26, 22))
    cv.poly([(x + 106, y + h - 22), (x + 130, y + h - 22), (x + 132, y + h),
             (x + 104, y + h)], SEA)
    cv.disc(x + 110, y + 40, 5, GOLD)
    for tx in (26, 52, 168):
        sy = y + 34 - 20 * tx / w
        cv.poly([(x + tx, sy), (x + tx + 8, sy - 16), (x + tx + 16, sy)], GREEN)


def scene_cairo(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, (228, 216, 190))
    cv.fill_rect(x, y + 30, w, 9, GREY)
    cv.fill_rect(x + 26, y + 39, 10, h - 39, GREY)
    cv.fill_rect(x + w - 40, y + 39, 10, h - 39, GREY)
    cv.fill_rect(x, y + h - 16, w, 16, (90, 86, 80))
    cx, cy = x + 108, y + h - 34
    cv.poly([(cx - 52, cy - 6), (cx + 40, cy - 26), (cx + 52, cy - 12),
             (cx - 40, cy + 8)], BRICK)
    cv.poly([(cx + 40, cy - 26), (cx + 56, cy - 20), (cx + 52, cy - 12)],
            (140, 60, 40))
    cv.poly([(cx - 20, cy - 6), (cx - 8, cy - 34), (cx + 4, cy - 6)], (230, 120, 30))
    cv.poly([(cx - 12, cy - 6), (cx - 6, cy - 22), (cx + 2, cy - 6)], GOLD)
    cv.disc(cx - 6, cy - 40, 10, (110, 104, 94))
    cv.disc(cx + 4, cy - 52, 13, (110, 104, 94))


def scene_congo(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, CARD)
    af = [(52, 12), (76, 6), (98, 14), (104, 34), (96, 58), (88, 78), (78, 88),
          (66, 74), (58, 52), (46, 34), (44, 20)]
    cv.poly([(x + px, y + py) for px, py in af], (64, 120, 90))
    cx, cy = x + 72, y + 52
    cv.disc(cx, cy, 12, CRIMSON)
    cv.fill_rect(cx - 2, cy - 8, 4, 16, WHITE)
    cv.fill_rect(cx - 8, cy - 2, 16, 4, WHITE)
    base = y + h - 8
    for i, bh in enumerate([14, 24, 36]):
        cv.fill_rect(x + 150 + i * 22, base - bh, 16, bh,
                     CRIMSON if i == 2 else (190, 110, 95))


def scene_orbit(cv, x, y, w, h):
    cv.fill_rect(x, y, w, h, DARK)
    for sx, sy, r in [(20, 14, 2), (60, 30, 1), (110, 10, 2), (160, 22, 1),
                      (200, 12, 2), (36, 52, 1), (150, 48, 2), (196, 44, 1),
                      (90, 40, 1), (130, 26, 1)]:
        cv.disc(x + sx, y + sy, r, WHITE)
    ox, oy, R = x + w // 2, y + 175, 145
    a0 = math.radians(-133.6)
    a1 = math.radians(-46.4)
    n = 24
    for k in range(n):
        t0 = a0 + (a1 - a0) * k / n
        t1 = a0 + (a1 - a0) * (k + 1) / n
        cv.line(ox + R * math.cos(t0), oy + R * math.sin(t0),
                ox + R * math.cos(t1), oy + R * math.sin(t1), (140, 160, 200), 1)
    # Earth: circular segment clipped to the box (never paints below it)
    ecx, ecy, er = x + w // 2, y + 248, 170
    seg = [(x + 15, y + h), (x + w - 16, y + h)]
    for k in range(13):
        a = math.radians(234.4 + (305.6 - 234.4) * k / 12)
        seg.append((ecx + er * math.cos(a), ecy + er * math.sin(a)))
    cv.poly(seg, (46, 110, 160))
    cv.poly([(x + 70, y + 95), (x + 95, y + 82), (x + 130, y + 88),
             (x + 120, y + 104), (x + 85, y + 106)], (58, 130, 90))
    for ang in (-120, -90, -60):
        a = math.radians(ang)
        sx = ox + R * math.cos(a)
        sy = oy + R * math.sin(a)
        cv.fill_rect(sx - 3, sy - 3, 6, 6, WHITE)
        cv.fill_rect(sx - 10, sy - 1, 7, 2, GOLD)
        cv.fill_rect(sx + 3, sy - 1, 7, 2, GOLD)


# ---- world map ---------------------------------------------------------
MAP_POLYS = {
    'NA': [(28, 48), (52, 28), (86, 18), (118, 22), (140, 38), (132, 58),
           (118, 72), (104, 92), (88, 104), (66, 96), (48, 78), (34, 62)],
    'GL': [(128, 10), (146, 8), (150, 20), (136, 26)],
    'SA': [(108, 112), (126, 106), (140, 120), (138, 146), (124, 168),
           (112, 150), (104, 128)],
    'AF': [(176, 78), (200, 70), (220, 80), (226, 104), (218, 132), (204, 148),
           (192, 128), (182, 102)],
    'EU': [(176, 44), (192, 34), (212, 38), (218, 52), (206, 64), (190, 62),
           (178, 52)],
    'AS': [(218, 40), (252, 28), (292, 32), (314, 48), (306, 72), (288, 88),
           (268, 84), (252, 96), (234, 88), (222, 66)],
    'AU': [(286, 140), (312, 134), (326, 148), (312, 166), (290, 160)],
}
# (number, map-x, map-y, pin color)
PINS = [(1, 78, 58, BLUE), (2, 198, 52, GREEN), (3, 226, 68, CRIMSON),
        (4, 296, 128, BRICK), (5, 212, 92, (230, 120, 30)), (6, 206, 120, TEAL),
        (7, 62, 82, NAVY)]


# ---- layout ------------------------------------------------------------


def _num_chip(cv, x, y, n, r=11):
    cv.disc(x, y, r, NAVY)
    draw_text(cv, x, y - 6, 12, str(n), WHITE, bold=True, align='center')


def _featured(cv, x, y, w, h, num, scene, badge_text, badge_bg,
              dateline, dateline_color, headline):
    card(cv, x, y, w, h)
    scene(cv, x + 2, y + 2, w - 4, 146)
    badge(cv, x + 10, y + 10, badge_text, badge_bg, size=11)
    _num_chip(cv, x + w - 24, y + 24, num)
    draw_text(cv, x + 12, y + 156, 11, dateline, dateline_color, bold=True)
    chipw = text_width("CONFIRMED", 10, tracking=1.0, bold=True) + 14
    badge(cv, x + w - 12 - chipw, y + 152, "CONFIRMED", GREEN, size=10,
          tracking=1.0)
    lines = wrap(headline, 17, w - 24, bold=True, weight=0.15)
    for i, ln in enumerate(lines[:3]):
        draw_text(cv, x + 12, y + 172 + i * 26, 17, ln, INK, bold=True,
                  weight=0.15)


def _compact(cv, x, y, w, h, num, scene, badge_text, badge_bg,
             dateline, dateline_color, headline, sources):
    card(cv, x, y, w, h)
    scene(cv, x + 2, y + 2, w - 4, 108)
    badge(cv, x + 8, y + 8, badge_text, badge_bg, size=10)
    _num_chip(cv, x + w - 22, y + 22, num, r=10)
    draw_text(cv, x + 10, y + 116, 10, dateline, dateline_color, bold=True)
    chipw = text_width("CONFIRMED", 10, tracking=1.0, bold=True) + 14
    badge(cv, x + w - 10 - chipw, y + 112, "CONFIRMED", GREEN, size=10,
          tracking=1.0)
    lines = wrap(headline, 16, w - 20, bold=True, weight=0.17)
    for i, ln in enumerate(lines[:3]):
        draw_text(cv, x + 10, y + 130 + i * 24, 16, ln, INK, bold=True,
                  weight=0.17)
    draw_text(cv, x + 10, y + 204, 9, sources, GREY, tracking=1.0,
              weight=0.12)


def draw(cv):
    # ---- masthead band -------------------------------------------------
    cv.fill_rect(0, 0, W, 34, NAVY)
    draw_text(cv, 24, 7, 19, "THE WORLD IN ONE DAY", WHITE, bold=True)
    draw_text(cv, 1000, 10, 14,
              "28 STORIES \u2022 EIGHT REGIONS \u2022 THURSDAY 26 NOVEMBER 2026",
              WHITE, bold=True, align='right', tracking=1.0)
    d1, d2 = "Thursday ", "26 November 2026"
    w1 = text_width(d1, 52, tracking=1.5, bold=True, weight=0.15)
    w2 = text_width(d2, 52, tracking=1.5, bold=True, weight=0.15)
    dx = 512 - (w1 + w2) / 2
    draw_text(cv, dx, 33, 52, d1, INK, bold=True, tracking=1.5, weight=0.15)
    draw_text(cv, dx + w1, 33, 52, d2, CRIMSON, bold=True, tracking=1.5,
              weight=0.15)
    cv.fill_rect(24, 104, 976, 26, CRIMSON)
    draw_text(cv, 512, 110, 14,
              "Storm cuts power to ~1m Americans  \u2022  EU markets rally on "
              "tariff cap  \u2022  Gaza strikes enter third night",
              WHITE, bold=True, align='center', tracking=1.0)

    # ---- key figures strip (navy) --------------------------------------
    cv.fill_rect(24, 134, 976, 52, NAVY)
    figures = [
        ("~1M", "US homes without power"),
        ("\u20ac1.6tn", "EU budget unagreed"),
        ("12,000+", "Ebola cases in Congo"),
        ("31", "Cairo tanker fire"),
        ("3.25%", "Bank of Korea rate"),
        ("$96", "Brent crude"),
    ]
    colw = 976 / 6
    for i, (num, label) in enumerate(figures):
        cx = 24 + colw * (i + 0.5)
        draw_text(cv, cx, 138, 24, num, GOLD, bold=True, align='center',
                  tracking=1.0)
        draw_text(cv, cx, 168, 10.5, label, (198, 203, 212), align='center',
                  tracking=0.8, weight=0.12)
        if i:
            cv.fill_rect(24 + colw * i, 138, 1, 44, (70, 90, 120))

    # ---- region strip ----------------------------------------------------
    regions = [("EUROPE", 8, BLUE), ("N. AMERICA", 5, NAVY),
               ("AFRICA", 4, TEAL), ("MIDDLE EAST", 3, CRIMSON),
               ("SE ASIA", 3, GREEN), ("EAST ASIA", 3, GOLD),
               ("OCEANIA", 1, SAGE), ("WORLD", 1, GREY)]
    chips = []
    total = 0
    for name, n, col in regions:
        t = "%s %d" % (name, n)
        w = text_width(t, 10, tracking=1.0, bold=True) + 16
        chips.append((t, w, col))
        total += w + 6
    total -= 6
    rx = 512 - total / 2
    for t, w, col in chips:
        fg = INK if col == GOLD else WHITE
        cv.fill_rect(rx, 190, w, 18, col)
        draw_text(cv, rx + 8, 194, 10, t, fg, bold=True, tracking=1.0)
        rx += w + 6

    # ---- top row: 3 featured cards --------------------------------------
    _featured(cv, 24, 214, 314, 252, 1, scene_parade, "1M WITHOUT POWER",
              CRIMSON, "NEW YORK \u2022 WEATHER", BLUE,
              "Thanksgiving storm leaves nearly a million Americans "
              "without power")
    _featured(cv, 355, 214, 314, 252, 2, scene_eu, "15% TARIFF CAP",
              CRIMSON, "BRUSSELS \u2022 MARKETS", GREEN,
              "EU markets rally on tariff cap; leaders end summit "
              "with no deal")
    _featured(cv, 686, 214, 314, 252, 3, scene_gaza, "3RD NIGHT",
              CRIMSON, "GAZA \u2022 CONFLICT", CRIMSON,
              "Overnight strikes hit Gaza for third night; Kuwait & "
              "Red Sea tensions rise")

    # ---- middle row: 4 compact cards ------------------------------------
    _compact(cv, 24, 476, 232, 220, 4, scene_bogor, "100M DEEP", BRICK,
             "BOGOR \u2022 MINE", BRICK,
             "Bogor gold-mine flood kills 13; 13 missing",
             "Sources: Reuters, People")
    _compact(cv, 271, 476, 232, 220, 5, scene_cairo, "31 DEAD", CRIMSON,
             "CAIRO \u2022 FIRE", (230, 120, 30),
             "Fuel tanker fire on Cairo Ring Road kills 31",
             "Sources: BBC, Reuters")
    _compact(cv, 518, 476, 232, 220, 6, scene_congo, "12,000+ CASES", CRIMSON,
             "CONGO \u2022 EBOLA", TEAL,
             "Congo Ebola outbreak passes 12,000 cases",
             "Sources: AP, Common Dreams")
    _compact(cv, 765, 476, 232, 220, 7, scene_orbit, "1M SATELLITES", NAVY,
             "ORBIT \u2022 SPACE", NAVY,
             "FCC clears SpaceX for 1 million satellites",
             "Sources: NPR, CNN, AFP")

    # ---- bottom: world map + UTC + index ---------------------------------
    card(cv, 24, 706, 336, 274)
    draw_text(cv, 36, 718, 14, "WHERE IT HAPPENED", INK, bold=True)
    mx, my, ms = 40, 740, 0.85
    for pts in MAP_POLYS.values():
        cv.poly([(mx + px * ms, my + py * ms) for px, py in pts], SAGE)
    for n, px, py, col in PINS:
        cx, cy = mx + px * ms, my + py * ms
        cv.disc(cx, cy, 7, col)
        cv.ring(cx, cy, 7, WHITE, 1.5)
        draw_text(cv, cx, cy - 5, 10, str(n), WHITE, bold=True, align='center')
    draw_text(cv, 36, 890, 10, "THE DAY IN UTC \u2014 FIRST REPORTS", INK,
              bold=True)
    utc = [("04:45", "BoK lifts rate to 3.25%"),
           ("08:07", "Kenya court halts quarantine site"),
           ("13:23", "Ebola cases pass 12,000 in Congo"),
           ("14:20", "Diesel tanker capsizes off Ibiza"),
           ("23:51", "EU summit ends with no budget deal")]
    for i, (t, s) in enumerate(utc):
        draw_text(cv, 36, 906 + i * 13, 9.5, t, CRIMSON, bold=True,
                  tracking=1.0)
        draw_text(cv, 84, 906 + i * 13, 9.5, s, INK, tracking=1.0)

    card(cv, 372, 706, 628, 274)
    draw_text(cv, 384, 718, 14, "ALSO ON 26 NOVEMBER: 21 MORE STORIES", INK,
              bold=True)
    index = [
        ("08", "Kyiv mall strike injures seven"),
        ("09", "Kuwait drone kills two Italians"),
        ("10", "Houthis hit Saudi port and refinery"),
        ("11", "Brent crude holds near $96"),
        ("12", "ECB names de Cos as next chief"),
        ("13", "Bank of Korea lifts rate to 3.25%"),
        ("14", "UK net migration falls to 77,000"),
        ("15", "Bangkok refinery blast injures nine"),
        ("16", "Kim Jong Un tours nuclear site"),
        ("17", "Myanmar rejects ICJ Rohingya case"),
        ("18", "Guinea-Bissau delays vote to 2028"),
        ("19", "Dow closes above 50,000"),
        ("20", "NFL: Bears, Eagles and Bills win"),
        ("21", "EU fails to agree \u20ac45bn Ukraine loan"),
        ("22", "Kyiv strikes hit water and heating"),
        ("23", "EU sets 17 Dec summit to retry deal"),
        ("24", "Trump tells Putin to pull back"),
        ("25", "Hong Kong mourns Tai Po fire dead"),
        ("26", "Flinders Island bushfire razes homes"),
        ("27", "Ibiza tanker capsizes; one crew dies"),
        ("28", "Kenya court halts Ebola quarantine"),
    ]
    for i, (num, text) in enumerate(index):
        colx = 384 if i < 11 else 692
        rowy = 742 + (i % 11) * 22
        draw_text(cv, colx, rowy, 13, num, CRIMSON, bold=True)
        draw_text(cv, colx + 30, rowy + 1, 11, text, INK, tracking=1.0,
                  weight=0.13)

    # ---- footer -----------------------------------------------------------
    cv.fill_rect(0, 986, W, 38, NAVY)
    draw_text(cv, 512, 999, 11,
              "DATE CHECK: All 28 stories happened or were first reported "
              "Thu 26 Nov 2026 \u2022 Sources: Reuters, AP, BBC, SCMP, ABC, "
              "Al Jazeera",
              WHITE, align='center', tracking=0.8)


def main():
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(outdir, exist_ok=True)
    cv = Canvas()
    draw(cv)
    data = png_bytes(cv.downsample())
    path = os.path.join(outdir, 'entry.png')
    with open(path, 'wb') as f:
        f.write(data)
    print('wrote %s (%d bytes)' % (path, len(data)))
    return 0


if __name__ == '__main__':
    sys.exit(main())

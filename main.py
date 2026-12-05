"""World news picture for Saturday 5 December 2026.

Deterministic: no randomness, no network, standard library only.
The program draws the infographic at run time and writes it to
/output/entry.png (or $ENTRY_OUT). It uses a hand-written 5x7 bitmap
font (ASCII only, so GONZALEZ carries no accent) and a hand-written
PNG encoder: 8-bit RGB, no interlacing, zlib level 9, no timestamps,
so two runs write byte-identical output.

Every story below was checked against wire / major-outlet reports
(see README.md).
"""

import os
import struct
import zlib

W = H = 1024
OUT = os.environ.get("ENTRY_OUT", "/output/entry.png")

NAVY = (0x0E, 0x1A, 0x2B)
INK = (0x11, 0x11, 0x11)
PAPER = (0xF7, 0xF5, 0xF0)
PAPER2 = (0xEC, 0xE8, 0xDF)
LINE = (0xB9, 0x1C, 0x1C)
GOLD = (0xFF, 0xD4, 0x3B)
WHITE = (0xFF, 0xFF, 0xFF)
WAR = (0xB9, 0x1C, 0x1C)
DISASTER = (0xC2, 0x41, 0x0C)
POLITICS = (0x1D, 0x4E, 0xD8)
ECON = (0x15, 0x80, 0x3D)

# (stat, headline, region tag, colour)
# Domain: conflict / disaster / politics / economy.
STORIES = [
    ("5TH", "MISSILES HIT KYIV, 5TH DAY", "UKRAINE - DEC 5", WAR),
    ("ATTACK", "HOSTAGES SEIZED AT REKO DIQ", "PAKISTAN - DEC 5", WAR),
    ("26", "FUJIAN TUNNEL FIRE KILLS 26", "CHINA - DEC 4-5", DISASTER),
    ("VOTE", "GAMBIA VOTES: BARROW'S 3RD BID", "GAMBIA - DEC 5", POLITICS),
    ("HOME", "GONZALEZ DUE AT COROMOTO PILGRIMAGE", "VENEZUELA - DEC 5", POLITICS),
    ("F-16", "JET DOWN AT HORMUZ, PILOT SAVED", "GULF - DEC 4-5", WAR),
    ("6.00%", "RBI HIKES RATE BY 0.5 POINT", "INDIA - DEC 4", ECON),
    ("62", "PAPUA RIOTS: 62 DEAD", "INDONESIA - DEC 4", WAR),
]

# 5x7 bitmap font. Each glyph is 7 rows of 5 characters:
# '#' is ink, ' ' is blank. A-Z, 0-9, space and . , : % - '
FONT = {
    "A": (
        " ### ",
        "#   #",
        "#   #",
        "#####",
        "#   #",
        "#   #",
        "#   #",
    ),
    "B": (
        "#### ",
        "#   #",
        "#   #",
        "#### ",
        "#   #",
        "#   #",
        "#### ",
    ),
    "C": (
        " ### ",
        "#   #",
        "#    ",
        "#    ",
        "#    ",
        "#   #",
        " ### ",
    ),
    "D": (
        "#### ",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#### ",
    ),
    "E": (
        "#####",
        "#    ",
        "#    ",
        "#### ",
        "#    ",
        "#    ",
        "#####",
    ),
    "F": (
        "#####",
        "#    ",
        "#    ",
        "#### ",
        "#    ",
        "#    ",
        "#    ",
    ),
    "G": (
        " ### ",
        "#   #",
        "#    ",
        "#  ##",
        "#   #",
        "#   #",
        " ### ",
    ),
    "H": (
        "#   #",
        "#   #",
        "#   #",
        "#####",
        "#   #",
        "#   #",
        "#   #",
    ),
    "I": (
        " ### ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        " ### ",
    ),
    "J": (
        "  ###",
        "   # ",
        "   # ",
        "   # ",
        "   # ",
        "#  # ",
        " ##  ",
    ),
    "K": (
        "#   #",
        "#  # ",
        "# #  ",
        "##   ",
        "# #  ",
        "#  # ",
        "#   #",
    ),
    "L": (
        "#    ",
        "#    ",
        "#    ",
        "#    ",
        "#    ",
        "#    ",
        "#####",
    ),
    "M": (
        "#   #",
        "## ##",
        "# # #",
        "# # #",
        "#   #",
        "#   #",
        "#   #",
    ),
    "N": (
        "#   #",
        "##  #",
        "##  #",
        "# # #",
        "#  ##",
        "#  ##",
        "#   #",
    ),
    "O": (
        " ### ",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        " ### ",
    ),
    "P": (
        "#### ",
        "#   #",
        "#   #",
        "#### ",
        "#    ",
        "#    ",
        "#    ",
    ),
    "Q": (
        " ### ",
        "#   #",
        "#   #",
        "#   #",
        "# # #",
        "#  # ",
        " ## #",
    ),
    "R": (
        "#### ",
        "#   #",
        "#   #",
        "#### ",
        "# #  ",
        "#  # ",
        "#   #",
    ),
    "S": (
        " ####",
        "#    ",
        "#    ",
        " ### ",
        "    #",
        "    #",
        "#### ",
    ),
    "T": (
        "#####",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
    ),
    "U": (
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        " ### ",
    ),
    "V": (
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        "#   #",
        " # # ",
        "  #  ",
    ),
    "W": (
        "#   #",
        "#   #",
        "#   #",
        "# # #",
        "# # #",
        "## ##",
        "#   #",
    ),
    "X": (
        "#   #",
        "#   #",
        " # # ",
        "  #  ",
        " # # ",
        "#   #",
        "#   #",
    ),
    "Y": (
        "#   #",
        "#   #",
        " # # ",
        "  #  ",
        "  #  ",
        "  #  ",
        "  #  ",
    ),
    "Z": (
        "#####",
        "    #",
        "   # ",
        "  #  ",
        " #   ",
        "#    ",
        "#####",
    ),
    "0": (
        " ### ",
        "#   #",
        "#  ##",
        "# # #",
        "##  #",
        "#   #",
        " ### ",
    ),
    "1": (
        "  #  ",
        " ##  ",
        "# #  ",
        "  #  ",
        "  #  ",
        "  #  ",
        "#####",
    ),
    "2": (
        " ### ",
        "#   #",
        "    #",
        "   # ",
        "  #  ",
        " #   ",
        "#####",
    ),
    "3": (
        "#### ",
        "    #",
        "    #",
        " ### ",
        "    #",
        "    #",
        "#### ",
    ),
    "4": (
        "   # ",
        "  ## ",
        " # # ",
        "#  # ",
        "#####",
        "   # ",
        "   # ",
    ),
    "5": (
        "#####",
        "#    ",
        "#### ",
        "    #",
        "    #",
        "#   #",
        " ### ",
    ),
    "6": (
        " ### ",
        "#   #",
        "#    ",
        "#### ",
        "#   #",
        "#   #",
        " ### ",
    ),
    "7": (
        "#####",
        "    #",
        "   # ",
        "   # ",
        "  #  ",
        "  #  ",
        "  #  ",
    ),
    "8": (
        " ### ",
        "#   #",
        "#   #",
        " ### ",
        "#   #",
        "#   #",
        " ### ",
    ),
    "9": (
        " ### ",
        "#   #",
        "#   #",
        " ####",
        "    #",
        "#   #",
        " ### ",
    ),
    " ": (
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
    ),
    ".": (
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
        " ##  ",
        " ##  ",
    ),
    ",": (
        "     ",
        "     ",
        "     ",
        "     ",
        "     ",
        " ##  ",
        " #   ",
    ),
    ":": (
        "     ",
        " ##  ",
        " ##  ",
        "     ",
        " ##  ",
        " ##  ",
        "     ",
    ),
    "%": (
        "##  #",
        "## # ",
        "  #  ",
        " #   ",
        "#  ##",
        "   ##",
        "     ",
    ),
    "-": (
        "     ",
        "     ",
        "     ",
        "#####",
        "     ",
        "     ",
        "     ",
    ),
    "'": (
        "  #  ",
        "  #  ",
        " #   ",
        "     ",
        "     ",
        "     ",
        "     ",
    ),
}


def _chunk(kind, data):
    body = kind + data
    return (
        struct.pack(">I", len(data))
        + body
        + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)
    )


def write_png(path, img):
    # 8-bit RGB, no interlace, filter 0 (None) on every scanline.
    raw = bytearray()
    row_bytes = W * 3
    for y in range(H):
        raw.append(0)
        raw += img[y * row_bytes:(y + 1) * row_bytes]
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += _chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def fill_rect(img, x, y, w, h, colour):
    x0 = max(x, 0)
    y0 = max(y, 0)
    x1 = min(x + w, W)
    y1 = min(y + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    row = bytes(colour) * (x1 - x0)
    for yy in range(y0, y1):
        start = (yy * W + x0) * 3
        img[start:start + len(row)] = row


def text_width(text, scale):
    if not text:
        return 0
    return len(text) * 6 * scale - scale


def draw_text(img, x, y, text, scale, colour):
    for ci, ch in enumerate(text):
        glyph = FONT.get(ch, FONT[" "])
        base_x = x + ci * 6 * scale
        for r in range(7):
            row = glyph[r]
            for c in range(5):
                if row[c] == "#":
                    fill_rect(img, base_x + c * scale, y + r * scale,
                              scale, scale, colour)


def headline_lines(text):
    # One line at scale 4 when it fits in the right column (746 px).
    if text_width(text, 4) <= 746:
        return [text]
    # Otherwise split at a space into two balanced lines at scale 4.
    words = text.split(" ")
    best = None
    for i in range(1, len(words)):
        first = " ".join(words[:i])
        second = " ".join(words[i:])
        if text_width(first, 4) <= 746 and text_width(second, 4) <= 746:
            gap = abs(len(first) - len(second))
            if best is None or gap < best[0]:
                best = (gap, first, second)
    if best is not None:
        return [best[1], best[2]]
    # Last resort: one line at scale 3.
    return [text]


def main():
    img = bytearray(bytes(PAPER) * (W * H))

    # Header: navy bar, big title, gold date line, red rule.
    fill_rect(img, 0, 0, W, 150, NAVY)
    draw_text(img, 36, 16, "WORLD NEWS", 13, WHITE)
    draw_text(img, 38, 112, "SATURDAY 5 DECEMBER 2026", 4, GOLD)
    fill_rect(img, 0, 150, W, 8, LINE)

    top, row_h = 166, 104
    for i, (stat, head, tag, col) in enumerate(STORIES):
        y = top + i * row_h
        fill_rect(img, 0, y, W, row_h - 1, PAPER if i % 2 == 0 else PAPER2)
        # Stat block: 236 px wide, colour by domain.
        fill_rect(img, 0, y + 2, 236, row_h - 3, col)
        scale = min(9, 204 // (6 * len(stat)))
        sx = (236 - text_width(stat, scale)) // 2
        sy = y + 2 + (99 - 7 * scale) // 2
        draw_text(img, sx, sy, stat, scale, WHITE)
        # Region tag, then headline (one or two lines).
        draw_text(img, 258, y + 8, tag, 3, col)
        lines = headline_lines(head)
        if len(lines) == 1:
            draw_text(img, 258, y + 42, lines[0], 4, INK)
        else:
            draw_text(img, 258, y + 36, lines[0], 4, INK)
            draw_text(img, 258, y + 68, lines[1], 4, INK)

    parent = os.path.dirname(OUT)
    if parent:
        os.makedirs(parent, exist_ok=True)
    write_png(OUT, img)


if __name__ == "__main__":
    main()

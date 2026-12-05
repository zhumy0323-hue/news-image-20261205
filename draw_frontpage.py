#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Deterministic: no randomness, no clock, no network. Run:
    python3 draw_frontpage.py
writes entry.png next to this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 20, 24)
NAVY = (18, 33, 61)
RED = (178, 34, 34)
DARKRED = (122, 20, 20)
ORANGE = (214, 96, 20)
TEAL = (14, 92, 96)
GOLD = (201, 162, 39)
GREY = (90, 88, 82)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def block(draw, x, y, text, fnt, fill, width, leading):
    """Draw wrapped text starting at (x, y); return y just below the last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, color=INK, px=3):
    draw.rectangle([x, y, x + w, y + px - 1], fill=color)


def tag(draw, x, y, text, bg, fg=(255, 255, 255)):
    f = font(SANS_B, 26)
    tw = int(draw.textlength(text, font=f)) + 28
    draw.rectangle([x, y, x + tw, y + 40], fill=bg)
    draw.text((x + 14, y + 6), text, font=f, fill=fg)
    return y + 40


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((36, 14), "THE WORLD TODAY", font=font(SERIF_B, 64), fill=(255, 255, 255))
d.text((36, 84), "SATURDAY  •  5 DECEMBER 2026", font=font(SANS_B, 26), fill=GOLD)
d.text((700, 84), "ONE DAY — ONE PAGE", font=font(SANS_B, 26), fill=(255, 255, 255))
rule(d, 0, 118, W, GOLD, 6)

DIVIDER_Y = 636  # top section ends here; bottom row below

# ---- LEAD: Kim returns from China (left, big) ----
LX, LW = 36, 600
y = tag(d, LX, 148, "LEAD  •  ASIA", RED)
y += 12
y = block(d, LX, y, "KIM RETURNS HOME AFTER CHINA TRIP",
          font(SERIF_B, 52), INK, LW, 58)
y += 10
y = block(d, LX, y,
          "North Korea's leader ends a state visit to Beijing. Xi and Kim agree to tighten ties as the two neighbours put their alliance on show.",
          font(SERIF, 25), INK, LW, 32)
y += 12
# illustration: red panel, sun, mountains, train
PX, PY, PW = LX, y, LW
PH = DIVIDER_Y - 14 - PY
d.rectangle([PX, PY, PX + PW, PY + PH], fill=DARKRED)
d.ellipse([PX + 440, PY + 8, PX + 540, PY + 108], fill=GOLD)
d.polygon([(PX, PY + PH), (PX + 120, PY + PH - 70), (PX + 260, PY + PH)], fill=(90, 12, 12))
d.polygon([(PX + 230, PY + PH), (PX + 370, PY + PH - 90), (PX + 510, PY + PH)], fill=(90, 12, 12))
d.rectangle([PX + 40, PY + PH - 62, PX + 560, PY + PH - 14], fill=(20, 20, 20))
for wx in range(PX + 62, PX + 540, 52):
    d.rectangle([wx, PY + PH - 50, wx + 32, PY + PH - 26], fill=GOLD)
d.text((PX + 14, PY + PH - 12), "", font=font(SANS_B, 20), fill=(255, 255, 255))

# ---- SAROV blast (right column, top) ----
RX, RW = 668, 320
y = tag(d, RX, 148, "RUSSIA", ORANGE)
y += 12
y = block(d, RX, y, "BLAST AT NUCLEAR CENTRE KILLS FIVE",
          font(SERIF_B, 36), INK, RW, 42)
y += 10
y = block(d, RX, y,
          "An explosion and fire at the Sarov nuclear research centre. Officials say no radiation risk.",
          font(SERIF, 23), INK, RW, 30)
y += 12
BX, BY, BW = RX, y, RW
BH = DIVIDER_Y - 14 - BY
d.rectangle([BX, BY, BX + BW, BY + BH], fill=(30, 30, 30))
d.text((BX + 14, BY + 8), "SAROV", font=font(SANS_B, 24), fill=(255, 255, 255))
cx, cy = BX + BW // 2, BY + BH // 2 + 12
for r, col in ((50, ORANGE), (36, GOLD), (20, (255, 220, 120))):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)

# ---- divider ----
rule(d, 36, DIVIDER_Y, 952, INK, 4)

# ---- Bottom row: three stories ----
BY0 = DIVIDER_Y + 22
COLW = 300
GAP = 26


def bottom_col(x, tag_text, tag_bg, head, body, accent):
    y = tag(d, x, BY0, tag_text, tag_bg)
    y += 12
    y = block(d, x, y, head, font(SERIF_B, 30), INK, COLW, 36)
    y += 10
    y = block(d, x, y, body, font(SERIF, 21), INK, COLW, 28)
    y += 12
    rule(d, x, y, COLW, accent, 5)


bottom_col(36, "INDONESIA", TEAL,
           "62 DEAD IN PAPUA RIOTS",
           "Two days of unrest over Papua's independence drive. Police put the toll at 62 dead and 69 hurt; 11,000 flee.",
           TEAL)
bottom_col(36 + COLW + GAP, "USA", NAVY,
           "EPSTEIN FILES BILL GOES TO TRUMP",
           "The Senate passes a bill letting states and victims sue for the Epstein files. It now awaits the president.",
           NAVY)
bottom_col(36 + 2 * (COLW + GAP), "GAZA  •  ECONOMY", RED,
           "GAZA FLOODS; RBI RATE UP TO 6%",
           "Winter rain floods Gaza's displacement camps; India's central bank raises its key rate to 6%.",
           RED)

# ---- footer ----
rule(d, 36, 972, 952, INK, 3)
d.text((36, 984), "5 DECEMBER 2026  •  WORLD NEWS IN ONE IMAGE",
       font=font(SANS_B, 20), fill=GREY)
d.text((628, 984), "KIM  •  SAROV  •  PAPUA  •  GAZA",
       font=font(SANS_B, 20), fill=GREY)

img.save("entry.png", format="PNG", optimize=True)
print("wrote entry.png", img.size)

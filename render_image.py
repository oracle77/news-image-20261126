#!/usr/bin/env python3
"""Render the 26 November 2026 world-news front page (1024x1024 PNG).

All text is drawn with PIL from verified facts (see NEWS.md in this folder),
so no glyph is ever garbled by an image model. Layout is a newspaper front
page: masthead with the date, one hero story, four panels, one ALSO strip.
Pattern reused from news-image-20261125; only the date, content and hero
icon changed. 26 Nov 2026 is Thanksgiving Day in the US, so markets are
closed and there is no markets panel; the tariff story broke Wed 25 Nov in
Washington and leads the Thursday 26 Nov news cycle (Algenom daily
briefing, Thursday 26 Nov edition, top story).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 32, 46)
NAVY = (18, 38, 63)
RED = (179, 38, 30)
BLUE = (29, 78, 137)
TEAL = (15, 118, 110)
ORANGE = (242, 140, 40)
WHITE = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, label, color):
    draw.text((x, y), label, font=font(BOLD, 22), fill=color)
    return y + 30


# ---------- icons (flat, drawn) ----------
def icon_tariffs(d, x, y):
    # Three ascending tariff bars (China highest) with a % sign.
    bars = [(0, 90, (29, 78, 137)), (64, 130, (15, 118, 110)),
            (128, 170, (242, 140, 40))]
    base = y + 200
    for dx, h, color in bars:
        d.rectangle([x + dx, base - h, x + dx + 48, base], fill=color)
    d.text((x + 176, y + 8), "%", font=font(BOLD, 72), fill=(205, 216, 228))
    d.text((x + 6, base + 8), "15%  ·  20%  ·  35%", font=font(BOLD, 20),
           fill=(205, 216, 228))


# ---------- page ----------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 28  # margin

# Masthead
d.text((M, 18), "WORLD NEWS", font=font(BOLD, 92), fill=INK)
d.text((M, 118), "THURSDAY  ·  26 NOVEMBER 2026", font=font(BOLD, 36), fill=RED)
d.rectangle([M, 168, W - M, 172], fill=INK)
d.rectangle([M, 176, W - M, 178], fill=INK)

# Hero panel: US proposes tariffs on 14 economies
hy0, hy1 = 192, 474
d.rounded_rectangle([M, hy0, W - M, hy1], radius=10, fill=NAVY)
d.text((M + 24, hy0 + 20), "USA  ·  TRADE", font=font(BOLD, 23), fill=(242, 140, 40))
y = text_block(d, M + 24, hy0 + 56, "US PROPOSES TARIFFS ON 14 ECONOMIES",
               font(BOLD, 40), WHITE, 660, 48)
d.text((M + 24, y + 10), "China up to 20%; EU, Japan, South Korea 15%.",
       font=font(REG, 25), fill=(205, 216, 228))
d.text((M + 24, y + 44), "Vietnam 35%, India 25%; hearing set Jan 25.",
       font=font(REG, 25), fill=(205, 216, 228))
icon_tariffs(d, 748, hy0 + 40)


def panel(x0, y0, x1, y1, kicker_text, kicker_color, headline, deck):
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=WHITE,
                        outline=(200, 192, 178), width=2)
    d.rectangle([x0 + 8, y0, x1 - 8, y0 + 6], fill=kicker_color)
    tx = x0 + 20
    kicker(d, tx, y0 + 18, kicker_text, kicker_color)
    y = text_block(d, tx, y0 + 52, headline, font(BOLD, 31), INK, (x1 - x0) - 40, 38)
    text_block(d, tx, y + 6, deck, font(REG, 21), (60, 70, 84), (x1 - x0) - 40, 28)


# Row 2
panel(M, 488, 502, 692, "EGYPT  ·  CAIRO", RED,
      "TANKER BLAST KILLS 31 IN CAIRO",
      "Fuel truck blast on Ring Road; 27 vehicles charred.")
panel(522, 488, W - M, 692, "USA  ·  NEW YORK", BLUE,
      "MACY'S PARADE POSTPONED",
      "First delay in 100 years as storm hits East Coast.")

# Row 3
panel(M, 706, 502, 910, "ISRAEL  ·  JERUSALEM", TEAL,
      "JUDGES: DROP BRIBERY CHARGE",
      "Case 4000 is the only bribery count vs Netanyahu.")
panel(522, 706, W - M, 910, "PACIFIC  ·  CANBERRA", ORANGE,
      "SOLOMON ISLES PICK AUSTRALIA",
      "Treaty names Canberra top security partner; no foreign bases.")

# Bottom strip
d.rectangle([M, 924, W - M, 984], fill=INK)
d.text((M + 20, 940), "ALSO:", font=font(BOLD, 26), fill=(242, 140, 40))
d.text((M + 118, 940), "Kyiv mall strike wounds 7 · UK migration at 77,000",
       font=font(BOLD, 26), fill=WHITE)

img.save(OUT, optimize=True)
print("saved", img.size)
print("bytes:", os.path.getsize(OUT))

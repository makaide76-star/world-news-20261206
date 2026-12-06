#!/usr/bin/env python3
"""Render the 6 December 2026 front page as a 1024x1024 PNG.

Draws everything with Pillow primitives: masthead, a wide hero panel with a
beach scene, and eight supporting panels in a 4x2 grid, each with a small
pictogram, a headline and one or two lines of body text. All wording comes
from the double-source-checked slate in headlines-20261206.md; anything
unconfirmed is worded as reported, claimed or scheduled.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "..", "assets", "entry.png")

PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (24, 68, 120)
TEAL = (16, 110, 110)
GREY = (90, 90, 90)
RULE = (200, 192, 175)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, fnt, width, max_lines):
    """Wrap text and drop lines past max_lines, ellipsising the last kept."""
    lines = wrap(draw, text, fnt, width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "…", font=fnt) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1] + "…"
    return lines


def block(draw, lines, fnt, x, y, color, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def beach_scene(d, x, y, w, h):
    """Stylised beach: pale sky, sea band, sand, a surfboard, a fin."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 238))
    d.rectangle([x, y + int(h * 0.42), x + w, y + int(h * 0.66)],
                fill=(58, 128, 160))
    d.rectangle([x, y + int(h * 0.66), x + w, y + h], fill=(232, 205, 150))
    # sun
    d.ellipse([x + w - 90, y + 18, x + w - 30, y + 78], fill=(240, 196, 90))
    # shark fin in the sea band
    fx, fy = x + int(w * 0.62), y + int(h * 0.50)
    d.polygon([(fx, fy), (fx + 46, fy + 26), (fx - 8, fy + 26)], fill=(40, 60, 72))
    # surfboard on the sand
    bx, by = x + int(w * 0.16), y + int(h * 0.78)
    d.ellipse([bx, by, bx + 150, by + 22], fill=(178, 34, 34))
    d.rectangle([bx + 70, by - 26, bx + 80, by + 22], fill=(90, 40, 40))
    # closed-beach sign
    sx, sy = x + int(w * 0.62), y + int(h * 0.72)
    d.rectangle([sx, sy, sx + 150, sy + 40], outline=RED, width=4,
                fill=(255, 255, 255))
    d.text((sx + 10, sy + 10), "BEACH CLOSED", font=font(SANS, 13), fill=RED)


def pictogram(d, kind, x, y, w, h):
    """One small flat pictogram per supporting panel."""
    cx, cy = x + w // 2, y + h // 2
    if kind == "drone":
        d.line([cx - 52, cy - 18, cx + 52, cy + 18], fill=INK, width=4)
        d.line([cx - 52, cy + 18, cx + 52, cy - 18], fill=INK, width=4)
        d.ellipse([cx - 66, cy - 32, cx - 38, cy - 4], fill=BLUE)
        d.ellipse([cx + 38, cy - 32, cx + 66, cy - 4], fill=BLUE)
        d.ellipse([cx - 66, cy + 4, cx - 38, cy + 32], fill=BLUE)
        d.ellipse([cx + 38, cy + 4, cx + 66, cy + 32], fill=BLUE)
        d.rectangle([cx - 22, cy - 12, cx + 22, cy + 12], fill=BLUE)
    elif kind == "factory":
        d.rectangle([cx - 62, cy - 6, cx + 62, cy + 34], fill=TEAL)
        d.rectangle([cx + 30, cy - 44, cx + 48, cy - 6], fill=TEAL)
        d.ellipse([cx + 26, cy - 62, cx + 52, cy - 40], fill=GREY)
        d.polygon([(cx - 70, cy - 44), (cx - 52, cy - 22), (cx - 34, cy - 44),
                   (cx - 16, cy - 22), (cx + 2, cy - 44)], fill=(240, 170, 40))
    elif kind == "ballot":
        d.rectangle([cx - 52, cy - 10, cx + 52, cy + 36], fill=BLUE)
        d.rectangle([cx - 30, cy - 34, cx + 30, cy - 10], fill=INK)
        d.line([cx - 30, cy + 8, cx - 8, cy + 26, cx + 34, cy - 16],
               fill=(255, 255, 255), width=6)
    elif kind == "gavel":
        d.rectangle([cx - 52, cy + 22, cx + 52, cy + 34], fill=(150, 110, 60))
        d.rectangle([cx - 8, cy - 6, cx + 8, cy + 24], fill=(150, 110, 60))
        d.rectangle([cx - 46, cy - 30, cx + 46, cy - 6], fill=(120, 84, 44))
    elif kind == "temple":
        d.polygon([(cx - 62, cy + 34), (cx, cy - 44), (cx + 62, cy + 34)],
                  fill=RED)
        d.rectangle([cx - 44, cy + 10, cx + 44, cy + 34], fill=(120, 84, 44))
        d.ellipse([cx - 12, cy - 58, cx + 12, cy - 34], fill=(240, 170, 40))
    elif kind == "chart":
        d.line([(cx - 60, cy + 30), (cx - 20, cy + 2), (cx + 8, cy + 16),
                (cx + 58, cy - 34)], fill=TEAL, width=6)
        d.polygon([(cx + 58, cy - 34), (cx + 38, cy - 34), (cx + 58, cy - 14)],
                  fill=TEAL)
        d.line([cx - 60, cy + 40, cx + 66, cy + 40], fill=INK, width=3)
    elif kind == "hospital":
        d.rectangle([cx - 52, cy - 20, cx + 52, cy + 36], fill=(255, 255, 255),
                    outline=BLUE, width=4)
        d.rectangle([cx - 10, cy - 44, cx + 10, cy + 4], fill=RED)
        d.rectangle([cx - 26, cy - 28, cx + 26, cy - 12], fill=RED)
    elif kind == "storm":
        d.ellipse([cx - 58, cy - 30, cx - 6, cy + 6], fill=GREY)
        d.ellipse([cx - 30, cy - 44, cx + 30, cy + 2], fill=GREY)
        d.ellipse([cx + 6, cy - 30, cx + 58, cy + 6], fill=GREY)
        d.polygon([(cx - 52, cy + 10), (cx - 18, cy + 10), (cx, cy + 44),
                   (cx + 18, cy + 10), (cx + 52, cy + 10)], fill=TEAL)
        for dx in (-36, 0, 36):
            d.line([cx + dx, cy + 12, cx + dx - 8, cy + 30], fill=BLUE, width=4)


PANELS = [
    ("drone", "DRONE DOWN OVER RIYADH",
     "Saudi defences intercept a Houthi drone early Sunday."),
    ("factory", "STRIKE REPORTED AT RUSSIAN PLANT",
     "Ukraine missiles and drones reportedly hit the Redkino plant."),
    ("ballot", "BARROW AHEAD IN GAMBIA",
     "Early partial results put Barrow ahead on about 49%."),
    ("gavel", "ISRAEL DEADLINE AT MIDNIGHT",
     "Eisenkot's mandate to form a government expires tonight."),
    ("temple", "MODI VISITS DISPUTED TEMPLE",
     "The PM prays at the Thirupparankundram shrine in Madurai."),
    ("chart", "US STOCKS GO 23 HOURS A DAY",
     "Overnight trading opens from 9pm ET tonight on Nasdaq."),
    ("hospital", "ICE SHOOTING VICTIM STABLE",
     "José Marcos Izaguirre, shot on Friday, is critical but stable."),
    ("storm", "GAZA BRACES FOR NEW STORM",
     "More rain is coming for soaked tents; 103,000 were flooded."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((36, 14), "THE WORLD TODAY", font=font(SERIF, 64), fill=(255, 255, 255))
    d.text((700, 78), "WORLD NEWS IN ONE IMAGE",
           font=font(SANS, 20), fill=(220, 200, 170))
    d.text((36, 128), "SUNDAY  •  6 DECEMBER 2026",
           font=font(SANS, 26), fill=RED)
    d.line([36, 168, W - 36, 168], fill=RULE, width=2)

    # hero
    hx, hy, hw, hh = 36, 184, 952, 300
    d.rectangle([hx, hy, hx + hw, hy + hh], outline=INK, width=3)
    beach_scene(d, hx + 3, hy + 3, hw - 6, 150)
    d.rectangle([hx, hy + 150, hx + hw, hy + hh], fill=(255, 255, 255))
    d.text((hx + 18, hy + 162), "SHARK KILLS SURFER OFF AUSTRALIA",
           font=font(SANS, 40), fill=INK)
    sub = ("A man in his 20s was attacked on Sunday morning at Handkerchief "
           "Beach, NSW. Remains and part of a surfboard were found nearby; "
           "beaches are closed.")
    y = block(d, fit_text(d, sub, font(SANS_R, 22), hw - 36, 2),
              font(SANS_R, 22), hx + 18, hy + 214, INK, 29)

    # supporting grid: 4 columns x 2 rows
    gx, gy = 36, 508
    cw, ch, gap = 226, 214, 16
    for i, (kind, head, body) in enumerate(PANELS):
        px = gx + (i % 4) * (cw + gap)
        py = gy + (i // 4) * (ch + gap)
        d.rectangle([px, py, px + cw, py + ch], outline=INK, width=2,
                    fill=(255, 255, 255))
        pictogram(d, kind, px, py + 6, cw, 74)
        d.line([px + 12, py + 88, px + cw - 12, py + 88], fill=RULE, width=2)
        y = block(d, fit_text(d, head, font(SANS, 19), cw - 20, 2),
                  font(SANS, 19), px + 10, py + 96, INK, 24)
        block(d, fit_text(d, body, font(SANS_R, 16), cw - 20, 3),
              font(SANS_R, 16), px + 10, y + 4, (60, 60, 60), 21)

    # footer
    fy = 508 + 2 * ch + gap + 12
    d.line([36, fy, W - 36, fy], fill=RULE, width=2)
    d.text((36, fy + 10),
           "Sources: Reuters, AP, AFP, CNN, Al Jazeera, Gulf News and others.",
           font=font(SANS_R, 17), fill=GREY)
    d.text((36, fy + 34), "THE WORLD TODAY  •  6 DECEMBER 2026",
           font=font(SANS, 17), fill=GREY)

    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()

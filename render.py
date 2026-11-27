#!/usr/bin/env python3
"""Render the news-image-20261126 front page: one 1024x1024 PNG.

Deterministic: fixed palette, fixed fonts, fixed layout, no randomness,
no network, no timestamps. Re-running produces byte-identical output.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
DARK = (30, 30, 30)
GREY = (90, 88, 82)
RULE = (180, 175, 160)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, line = [], ""
    for word in text.split(" "):
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill, spacing=4):
    for ln in wrap(draw, text, fnt, width):
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def skyline(draw, x0, y0, x1, y1, color):
    """Simple city skyline silhouette with lit windows."""
    import random

    rng = random.Random(26)
    x = x0
    while x < x1:
        bw = rng.randint(28, 64)
        bh = rng.randint(30, y1 - y0 - 12)
        draw.rectangle([x, y1 - bh, min(x + bw, x1), y1], fill=color)
        for wy in range(y1 - bh + 8, y1 - 6, 14):
            for wx in range(x + 6, min(x + bw, x1) - 6, 12):
                if rng.random() < 0.35:
                    draw.rectangle([wx, wy, wx + 4, wy + 6], fill=(255, 214, 120))
        x += bw + 4


def burst(draw, cx, cy, r, color):
    """Starburst explosion."""
    import math

    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=color)
    draw.ellipse([cx - r * 0.35, cy - r * 0.35, cx + r * 0.35, cy + r * 0.35],
                 fill=(255, 220, 130))


def fit_font(draw, text, path, size, max_width):
    """Largest font size at or below `size` that fits max_width."""
    while size > 10:
        fnt = font(path, size)
        if draw.textlength(text, font=fnt) <= max_width:
            return fnt
        size -= 2
    return font(path, 10)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    title_fnt = fit_font(d, "THE WORLD IN ONE IMAGE", SERIF_B, 62, W - 48)
    d.text((512, 18), "THE WORLD IN ONE IMAGE",
           font=title_fnt, fill=(255, 255, 255), anchor="ma")
    d.text((512, 92), "T H U R S D A Y ,  2 6  N O V E M B E R  2 0 2 6",
           font=font(SANS_B, 30), fill=GOLD, anchor="ma")
    d.line([24, 148, W - 24, 148], fill=GOLD, width=4)

    # ---- Lead story: Ukraine war ----
    y = 168
    d.text((32, y), "UKRAINE WAR  —  LEAD STORY", font=font(SANS_B, 24), fill=RED)
    y += 36
    y = draw_wrapped(d, 32, y, "TRUMP AND NATO WARN RUSSIA:",
                     font(SERIF_B, 46), W - 64, INK, spacing=2)
    y = draw_wrapped(d, 32, y, "DO NOT WIDEN THE WAR",
                     font(SERIF_B, 46), W - 64, INK, spacing=2)
    y += 6
    y = draw_wrapped(
        d, 32, y,
        "Kremlin blames Kyiv as Russian missiles and 113 drones strike Kyiv "
        "overnight; 7 hurt in the capital, 10 killed across Ukraine in a day.",
        font(SANS, 24), W - 64, DARK, spacing=4)
    y += 10

    # Lead illustration: night sky over Kyiv skyline
    ix0, iy0, ix1, iy1 = 32, y, W - 32, y + 150
    d.rectangle([ix0, iy0, ix1, iy1], fill=(16, 24, 48))
    for sx, sy in [(90, iy0 + 22), (210, iy0 + 44), (330, iy0 + 18), (520, iy0 + 38),
                   (700, iy0 + 20), (880, iy0 + 42)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    skyline(d, ix0, iy1 - 78, ix1, iy1, (8, 12, 26))
    burst(d, 800, iy0 + 62, 34, (255, 120, 40))
    burst(d, 220, iy0 + 78, 24, (255, 150, 60))
    # drone dots with trails
    for dx, dy in [(420, iy0 + 30), (470, iy0 + 52), (600, iy0 + 26)]:
        d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=(255, 220, 130))
        d.line([dx - 26, dy + 8, dx - 6, dy + 2], fill=(255, 220, 130), width=2)
    d.text((ix0 + 10, iy0 + 10), "KYIV, OVERNIGHT",
           font=font(SANS_B, 20), fill=(255, 255, 255))

    # ---- 2x2 grid of stories ----
    gy = iy1 + 22
    gh = 168
    gw = (W - 64 - 24) // 2
    stories = [
        ("MIDDLE EAST", RED, "HOUTHIS CLAIM STRIKE ON RAS TANURA OIL HUB",
         "Saudi refinery hit; smoke seen, loadings halted. Oil climbs past $95 a barrel.",
         "refinery"),
        ("EUROPE", NAVY, "EU SPLIT OVER $49BN UKRAINE LOAN",
         "Leaders divided on funding Kyiv through 2027; 24 states back the plan.",
         "stars"),
        ("AFRICA", RED, "CAIRO TANKER FIRE KILLS 31",
         "Fuel tanker overturns on the ring road; 21 more injured in the blaze.",
         "tanker"),
        ("ASIA", NAVY, "KIM VOWS MORE NUCLEAR WEAPONS",
         "North Korea expands its arsenal and ignores the latest US overture.",
         "missile"),
    ]
    for i, (kicker, kc, head, body, icon) in enumerate(stories):
        x = 32 + (i % 2) * (gw + 24)
        yy = gy + (i // 2) * (gh + 18)
        d.rectangle([x, yy, x + gw, yy + gh], outline=RULE, width=2)
        d.rectangle([x, yy, x + gw, yy + 6], fill=kc)
        # small icon strip on the right of the kicker line
        ix, iy = x + gw - 66, yy + 16
        if icon == "refinery":
            d.rectangle([ix, iy + 18, ix + 12, iy + 44], fill=DARK)
            d.rectangle([ix + 16, iy + 8, ix + 28, iy + 44], fill=DARK)
            d.rectangle([ix + 32, iy + 26, ix + 58, iy + 44], fill=DARK)
            d.polygon([(ix + 46, iy), (ix + 40, iy + 12), (ix + 52, iy + 12)],
                      fill=(255, 120, 40))
        elif icon == "stars":
            import math
            for k in range(8):
                ang = 2 * math.pi * k / 8 - math.pi / 2
                sx = ix + 28 + 20 * math.cos(ang)
                sy = iy + 24 + 20 * math.sin(ang)
                d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=GOLD)
        elif icon == "tanker":
            d.ellipse([ix + 4, iy + 22, ix + 54, iy + 40], fill=DARK)
            d.rectangle([ix + 40, iy + 10, ix + 54, iy + 24], fill=DARK)
            d.polygon([(ix + 22, iy), (ix + 16, iy + 12), (ix + 28, iy + 12)],
                      fill=(255, 120, 40))
        else:  # missile
            d.polygon([(ix + 30, iy), (ix + 38, iy + 14), (ix + 22, iy + 14)],
                      fill=DARK)
            d.rectangle([ix + 24, iy + 14, ix + 36, iy + 44], fill=DARK)
            d.polygon([(ix + 30, iy + 44), (ix + 24, iy + 56), (ix + 36, iy + 56)],
                      fill=(255, 120, 40))
        d.text((x + 16, yy + 16), kicker, font=font(SANS_B, 20), fill=kc)
        hy = draw_wrapped(d, x + 16, yy + 48, head, font(SANS_B, 25),
                          gw - 110, INK, spacing=2)
        draw_wrapped(d, x + 16, hy + 4, body, font(SANS, 19),
                     gw - 32, GREY, spacing=2)

    # ---- Ribbon ----
    ry = gy + 2 * gh + 18 + 14
    d.rectangle([0, ry, W, ry + 62], fill=NAVY)
    ribbon = "ALSO TODAY:  THANKSGIVING IN THE US  ·  NEW ZEALAND ELECTION DEADLOCKED"
    ribbon_fnt = fit_font(d, ribbon, SANS_B, 22, W - 48)
    d.text((512, ry + 16), ribbon,
           font=ribbon_fnt, fill=(255, 255, 255), anchor="ma")
    d.line([24, H - 14, W - 24, H - 14], fill=RULE, width=2)
    return img


if __name__ == "__main__":
    import os
    import sys

    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render().save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")

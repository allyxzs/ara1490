#!/usr/bin/env python3
"""Generate print.png and demo.gif for ARA 1490 (PIL only, offline)."""
import math
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#fde68a"
ACCENT2 = "#f59e0b"
CARDS = [("STARS", "Black hole", "Buraco negro · Agujero negro"),
         ("GALAXIES", "Milky Way", "Via Láctea · Vía Láctea"),
         ("MOTION", "Eclipse", "Eclipse · Eclipse")]


def font(size, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else \
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (20, 15, 4))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(int(20 + 14 * y / H), int(15 + 10 * y / H), int(4 + 22 * y / H)))
    d.ellipse([760, -260, 1340, 320], fill=hx(ACCENT2) + (52,))
    d.ellipse([-240, 460, 340, 940], fill=(79, 70, 229, 48))
    for i in range(70):  # deterministic starfield
        x = (i * 173) % W
        y = (i * 97) % H
        r = 1 + (i % 3)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(254, 243, 199, 120 + (i % 5) * 24))
    d.rounded_rectangle([48, 36, 560, 92], 28, fill=(255, 255, 255, 18), outline=hx(ACCENT) + (90,))
    d.text((72, 50), "ARA 1490 · Astronomy Glossary", font=font(25, True), fill=(254, 243, 199))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=hx(ACCENT) if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(69, 26, 3) if i == 0 else (254, 243, 199))
    d.text((52, 118), "Glossary card deck", font=font(32, True), fill=(255, 251, 235))
    # stacked deck: two back cards rotated by offset, hero card flips with t
    cat, term, alts = CARDS[int(t * 3) % 3]
    flip = abs(math.cos(t * math.pi * 2))  # 1 -> 0 -> 1
    for dx, dy, col in [(-26, 18, (120, 53, 15)), (26, 10, (49, 46, 129))]:
        d.rounded_rectangle([110 + dx, 215 + dy, 640 + dx, 640 + dy], 32,
                            fill=col + (150,), outline=hx(ACCENT) + (70,), width=2)
    cx, half = 375, int(265 * max(flip, 0.12))
    d.rounded_rectangle([cx - half, 200, cx + half, 640], 32,
                        fill=(60, 40, 8, 235), outline=hx(ACCENT) + (255,), width=3)
    if flip > 0.45:
        d.text((cx, 268), cat, font=font(20, True), fill=hx(ACCENT), anchor="mm")
        d.text((cx, 400), term, font=font(54, True), fill=(255, 247, 219), anchor="mm")
        d.text((cx, 478), alts, font=font(21), fill=(231, 216, 174), anchor="mm")
        d.text((cx, 560), "click to flip", font=font(19), fill=hx(ACCENT2), anchor="mm")
        sx, sy = cx, 330
        pts = []
        for k in range(10):
            ang = -math.pi / 2 + k * math.pi / 5
            r = 26 if k % 2 == 0 else 11
            pts.append((sx + r * math.cos(ang), sy + r * math.sin(ang)))
        d.polygon(pts, fill=hx(ACCENT))
    else:
        d.text((cx, 330), "EN · PT · ES", font=font(30, True), fill=hx(ACCENT), anchor="mm")
        d.text((cx, 420), "definition", font=font(34, True), fill=(255, 247, 219), anchor="mm")
        for i, w in enumerate([300, 340, 260]):
            y = 480 + i * 36
            d.rounded_rectangle([cx - w // 2, y, cx + w // 2, y + 14], 7, fill=(253, 230, 138, 90))
    cards = [("TERMS", "25"), ("LANGUAGES", "EN PT ES"), ("CATEGORIES", "5")]
    for i, (lab, val) in enumerate(cards):
        y = 200 + i * 152
        d.rounded_rectangle([732, y, 1152, y + 128], 28, fill=(255, 255, 255, 16), outline=hx(ACCENT) + (70,))
        d.text((762, y + 20), lab, font=font(19, True), fill=hx(ACCENT))
        d.text((762, y + 54), val, font=font(40, True), fill=(255, 251, 235))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=150, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()

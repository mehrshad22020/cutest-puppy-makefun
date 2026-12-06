#!/usr/bin/env python3
"""Draw one cute cartoon puppy and save it as entry.png (1024x1024).

Pure PIL, deterministic: the same bytes every run. Drawn at 2x and
downscaled for smooth edges. Run: python3 render.py
"""
from PIL import Image, ImageDraw, ImageFilter

S = 2            # supersample
W = 1024 * S
CX = W // 2

CREAM = (255, 243, 224, 255)
CREAM_D = (247, 222, 190, 255)
BROWN = (122, 74, 43, 255)
BROWN_D = (96, 56, 30, 255)
DARK = (59, 35, 20, 255)
PINK = (255, 158, 181, 255)
PINK_D = (244, 120, 150, 255)
TONGUE = (255, 130, 160, 255)
RED = (214, 69, 65, 255)
GOLD = (245, 197, 66, 255)
BLUSH = (255, 170, 180, 110)


def gradient(img):
    top, bot = (255, 232, 214), (255, 205, 178)
    px = img.load()
    for y in range(img.height):
        t = y / img.height
        c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        for x in range(img.width):
            px[x, y] = c + (255,)
    return img


def ellipse(d, box, fill=None, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def heart(d, cx, cy, s, fill):
    # two circles + triangle, classic heart
    ellipse(d, [cx - s, cy - s * 0.9, cx, cy + s * 0.2], fill=fill)
    ellipse(d, [cx, cy - s * 0.9, cx + s, cy + s * 0.2], fill=fill)
    d.polygon([(cx - s, cy - s * 0.1), (cx + s, cy - s * 0.1),
               (cx, cy + s)], fill=fill)


def main():
    img = Image.new("RGBA", (W, W))
    img = gradient(img)
    d = ImageDraw.Draw(img)

    # soft bokeh dots
    for (x, y, r, a) in [(180, 260, 42, 26), (1870, 300, 48, 22),
                         (300, 1500, 50, 20), (1800, 1560, 42, 24),
                         (1024, 180, 34, 28), (150, 900, 30, 22)]:
        ellipse(d, [x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))

    # ground shadow
    sh = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ellipse(ds, [CX - 620, 1560, CX + 620, 1780], fill=(190, 120, 80, 70))
    img = Image.alpha_composite(img, sh.filter(ImageFilter.GaussianBlur(30 * S)))
    d = ImageDraw.Draw(img)

    # ---- body ----
    ellipse(d, [CX - 330, 1330, CX + 330, 1830], fill=CREAM)
    # paws
    for sx in (-1, 1):
        ellipse(d, [CX + sx * 260 - 150, 1620, CX + sx * 260 + 150, 1840],
                fill=CREAM_D)
        for i, dx in enumerate((-70, 0, 70)):
            d.arc([CX + sx * 260 + dx - 28, 1680, CX + sx * 260 + dx + 28, 1780],
                  250, 290, fill=BROWN, width=5 * S)

    # ---- ears (behind head) ----
    for sx in (-1, 1):
        ear = Image.new("RGBA", (W, W), (0, 0, 0, 0))
        de = ImageDraw.Draw(ear)
        # long floppy ear
        de.ellipse([CX + sx * 600 - 210, 480, CX + sx * 600 + 210, 1300],
                   fill=BROWN)
        de.ellipse([CX + sx * 600 - 210, 480, CX + sx * 600 + 210, 1300],
                   outline=BROWN_D, width=6 * S)
        ear = ear.rotate(-sx * 38, center=(CX + sx * 600, 850),
                         resample=Image.BICUBIC)
        img = Image.alpha_composite(img, ear)
    d = ImageDraw.Draw(img)

    # ---- head ----
    ellipse(d, [CX - 560, 380, CX + 560, 1420], fill=CREAM)
    ellipse(d, [CX - 560, 380, CX + 560, 1420], outline=(232, 200, 160, 255),
            width=4 * S)

    # forehead patch (clipped to head)
    patch = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    dp = ImageDraw.Draw(patch)
    ellipse(dp, [CX - 620, 300, CX - 60, 900], fill=(176, 124, 80, 255))
    mask = Image.new("L", (W, W), 0)
    dm = ImageDraw.Draw(mask)
    ellipse(dm, [CX - 560, 380, CX + 560, 1420], fill=255)
    # composite patch through head mask
    pm = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    pm.paste(patch, (0, 0), mask)
    img = Image.alpha_composite(img, pm)
    d = ImageDraw.Draw(img)

    # ---- eyes: big, glossy ----
    for sx in (-1, 1):
        ex = CX + sx * 300
        ey = 830
        ellipse(d, [ex - 105, ey - 115, ex + 105, ey + 115], fill=DARK)
        ellipse(d, [ex - 105, ey - 115, ex + 105, ey + 115],
                outline=(30, 18, 10, 255), width=4 * S)
        ellipse(d, [ex - 52, ey - 78, ex + 18, ey - 8], fill=(255, 255, 255, 255))
        ellipse(d, [ex + 28, ey + 28, ex + 62, ey + 62],
                fill=(255, 255, 255, 220))
        # happy lower lid line
        d.arc([ex - 105, ey - 40, ex + 105, ey + 150], 20, 160,
              fill=(120, 80, 50, 255), width=5 * S)

    # ---- blush ----
    for sx in (-1, 1):
        ellipse(d, [CX + sx * 470 - 95, 1080, CX + sx * 470 + 95, 1160],
                fill=BLUSH)

    # ---- muzzle ----
    ellipse(d, [CX - 260, 990, CX + 260, 1330], fill=(255, 250, 240, 255))
    # nose
    d.polygon([(CX - 105, 1010), (CX + 105, 1010), (CX, 1140)], fill=DARK)
    ellipse(d, [CX - 105, 990, CX + 105, 1060], fill=DARK)
    ellipse(d, [CX - 55, 1000, CX - 5, 1035], fill=(255, 255, 255, 200))
    # mouth: two arcs from nose
    d.arc([CX - 190, 1100, CX - 10, 1260], 10, 170, fill=BROWN_D, width=7 * S)
    d.arc([CX + 10, 1100, CX + 190, 1260], 10, 170, fill=BROWN_D, width=7 * S)
    # tongue sticking out
    rrect(d, [CX - 85, 1210, CX + 85, 1420], 80, fill=TONGUE)
    d.line([CX, 1240, CX, 1390], fill=(230, 90, 120, 255), width=5 * S)

    # ---- collar + heart tag ----
    d.arc([CX - 420, 1230, CX + 420, 1620], 20, 160, fill=RED, width=52 * S)
    heart(d, CX, 1520, 85, GOLD)
    ellipse(d, [CX - 26, 1494, CX + 26, 1546], fill=(255, 240, 180, 255))

    # ---- bow on the right ear ----
    bx, by = CX + 560, 470
    d.polygon([(bx - 30, by), (bx - 190, by - 90), (bx - 190, by + 90)],
              fill=PINK)
    d.polygon([(bx + 30, by), (bx + 190, by - 90), (bx + 190, by + 90)],
              fill=PINK)
    ellipse(d, [bx - 45, by - 45, bx + 45, by + 45], fill=PINK_D)

    # ---- floating hearts ----
    heart(d, 300, 420, 55, (255, 140, 165, 230))
    heart(d, 1760, 560, 42, (255, 140, 165, 200))
    heart(d, 1820, 1150, 36, (255, 170, 190, 200))

    img = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

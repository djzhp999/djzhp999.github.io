#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成本项目所需的全部图片素材（占位美术素材，可整体替换为真实照片）。

用法:  python3 tools/gen_assets.py
依赖:  pillow
说明:  所有图片均为程序生成的原创示意图，用于教学演示，
       不涉及任何第三方图片版权。
"""
import os
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "img")
os.makedirs(OUT, exist_ok=True)
random.seed(20240607)


def vgrad(w, h, stops):
    """纵向渐变。stops = [(t, (r, g, b)), ...]，t 递增。"""
    col = Image.new("RGB", (1, h))
    p = col.load()
    for y in range(h):
        t = y / max(1, h - 1)
        c = stops[-1][1]
        for i in range(len(stops) - 1):
            t0, c0 = stops[i]
            t1, c1 = stops[i + 1]
            if t0 <= t <= t1:
                k = (t - t0) / max(1e-6, t1 - t0)
                c = tuple(int(c0[j] + (c1[j] - c0[j]) * k) for j in range(3))
                break
        p[0, y] = c
    return col.resize((w, h))


def grain(img, amount=0.10):
    n = Image.effect_noise(img.size, 48).convert("L")
    n = n.filter(ImageFilter.GaussianBlur(0.5))
    n = Image.merge("RGB", (n, n, n))
    return Image.blend(img, ImageChops.overlay(img, n), amount)


def vignette(img, strength=0.35):
    w, h = img.size
    mask = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(mask)
    d.ellipse([-w * 0.35, -h * 0.35, w * 1.35, h * 1.35], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(w * 0.12))
    black = Image.new("RGB", (w, h), (9, 12, 16))
    inv = ImageChops.invert(mask).point(lambda v: int(v * strength))
    return Image.composite(black, img, inv)


def leaf_poly(cx, cy, ang_deg, L, Wd, curve=0.0):
    """叶/花瓣多边形：根部在 (cx, cy)，沿 ang_deg 方向伸展。"""
    pts = []
    n = 14
    for i in range(n + 1):
        t = i / n
        w = Wd * (math.sin(math.pi * t) ** 0.75)
        pts.append((t * L, -w / 2 + curve * math.sin(math.pi * t)))
    for i in range(n, -1, -1):
        t = i / n
        w = Wd * (math.sin(math.pi * t) ** 0.75)
        pts.append((t * L, w / 2 + curve * math.sin(math.pi * t)))
    a = math.radians(ang_deg)
    ca, sa = math.cos(a), math.sin(a)
    return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in pts]


# ---------------------------------------------------------------- chishang.jpg
def make_chishang():
    W, H = 1600, 900
    hor = 350
    img = vgrad(W, H, [(0, (247, 243, 226)), (0.38, (236, 238, 219)),
                       (0.42, (128, 160, 132)), (1, (38, 76, 65))])
    d = ImageDraw.Draw(img, "RGBA")

    d.rectangle([0, hor - 55, W, hor + 30], fill=(238, 240, 224, 90))
    d.ellipse([-200, hor - 40, 700, hor + 40], fill=(245, 246, 232, 120))
    d.ellipse([900, hor - 30, 1900, hor + 60], fill=(228, 233, 214, 110))

    for _ in range(140):
        y = random.randint(hor + 40, H - 20)
        x = random.randint(-50, W)
        L = random.randint(60, 260)
        alpha = random.randint(16, 60)
        d.arc([x, y, x + L, y + 18], 200, 340, fill=(220, 236, 214, alpha), width=2)

    leaves = []
    for _ in range(46):
        y = random.randint(hor + 80, H - 40)
        x = random.randint(-40, W + 40)
        s = 46 + (y - hor - 80) / 470 * 110
        leaves.append((y, x, s))
    leaves.sort()
    for y, x, s in leaves:
        col = random.choice([(44, 88, 66), (54, 104, 74), (66, 118, 84),
                             (50, 96, 82), (76, 124, 88)])
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        bbox = [x - s, y - s * 0.62, x + s, y + s * 0.62]
        ld.ellipse(bbox, fill=col + (238,))
        hb = [x - s * 0.72, y - s * 0.55, x - s * 0.05, y - s * 0.05]
        ld.ellipse(hb, fill=(125, 165, 115, 70))
        cx, cy = x, y
        for k in range(9):
            a = math.radians(k * 40 + 10)
            ld.line([cx, cy,
                     cx + math.cos(a) * s * 0.86, cy + math.sin(a) * s * 0.58],
                    fill=(28, 62, 46, 90), width=max(1, int(s / 60)))
        layer = layer.filter(ImageFilter.GaussianBlur(0.8))
        img.paste(layer, (0, 0), layer)

    def flower(cx, cy, scale=1.0, tint=0):
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        outer = [(255, 186, 202), (252, 168, 188), (250, 198, 210)]
        inner = [(255, 214, 222), (255, 226, 232)]
        for ring, (n, L, Wd, cols) in enumerate([(9, 86, 40, outer), (6, 60, 30, inner)]):
            for k in range(n):
                a = k * 360 / n + (12 if ring == 0 else 0)
                col = cols[(k + tint) % len(cols)]
                pts = leaf_poly(cx, cy, a + 270, L * scale, Wd * scale, curve=4 * scale)
                ld.polygon(pts, fill=col + (242,))
                ax = math.radians(a + 270)
                lx = cx + math.cos(ax) * L * scale * 0.55
                ly = cy + math.sin(ax) * L * scale * 0.55
                ld.line([cx, cy, lx, ly], fill=(214, 110, 140, 110), width=2)
        ld.ellipse([cx - 16 * scale, cy - 12 * scale, cx + 16 * scale, cy + 12 * scale],
                   fill=(246, 206, 92, 255))
        for k in range(12):
            a = random.random() * math.tau
            r = random.random() * 12 * scale
            px, py = cx + math.cos(a) * r, cy + math.sin(a) * r
            ld.ellipse([px - 2.5, py - 2.5, px + 2.5, py + 2.5], fill=(180, 130, 40, 255))
        layer = layer.filter(ImageFilter.GaussianBlur(0.9))
        img.paste(layer, (0, 0), layer)

    for (fx, fy, fs, ft) in [(300, 520, 1.15, 0), (860, 470, 0.8, 1), (1320, 600, 1.3, 2),
                             (1120, 780, 1.5, 0), (560, 760, 1.45, 1), (1480, 430, 0.7, 2),
                             (120, 700, 1.2, 1)]:
        flower(fx, fy, fs, ft)

    mist = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mist)
    md.rectangle([0, hor - 30, W, hor + 60], fill=(250, 250, 240, 70))
    mist = mist.filter(ImageFilter.GaussianBlur(28))
    img.paste(mist, (0, 0), mist)

    img = img.filter(ImageFilter.GaussianBlur(0.6))
    img = grain(img, 0.10)
    img = vignette(img, 0.35)
    img.save(os.path.join(OUT, "chishang.jpg"), quality=88)


# ---------------------------------------------------------------- Iceland.jpg
def make_iceland():
    W, H = 1200, 800
    hor = 560
    img = vgrad(W, H, [(0, (14, 20, 46)), (0.30, (40, 54, 96)),
                       (0.56, (150, 110, 104)), (0.70, (236, 152, 88)),
                       (0.72, (60, 74, 92)), (1, (12, 20, 34))])
    d = ImageDraw.Draw(img, "RGBA")
    for _ in range(260):
        x = random.randint(0, W)
        y = random.randint(0, int(H * 0.45))
        r = random.choice([1, 1, 1, 2])
        a = random.randint(70, 220)
        d.ellipse([x, y, x + r, y + r], fill=(255, 255, 245, a))

    aur = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ad = ImageDraw.Draw(aur)
    for band in range(4):
        base = 150 + band * 46
        amps = random.uniform(22, 46)
        phase = random.uniform(0, 6)
        pts = []
        for x in range(-50, W + 60, 12):
            y = base + math.sin(x / 170 + phase) * amps + math.sin(x / 57 + phase * 2) * amps * 0.35
            pts.append((x, y))
        ad.line(pts, fill=(70, 250, 170, 70 - band * 8), width=46, joint="curve")
    aur = aur.filter(ImageFilter.GaussianBlur(26))
    img.paste(aur, (0, 0), aur)

    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W * 0.52, hor - 90, W * 0.70, hor + 40], fill=(255, 190, 110, 120))
    gd.ellipse([W * 0.585, hor - 40, W * 0.635, hor + 6], fill=(255, 235, 190, 220))
    glow = glow.filter(ImageFilter.GaussianBlur(20))
    img.paste(glow, (0, 0), glow)

    def ridge(y_base, amp, color, seed):
        rnd = random.Random(seed)
        xs = list(range(0, W + 40, 40))
        ys = []
        for x in xs:
            y = y_base - amp * (0.45 + 0.35 * math.sin(x / 210 + seed)
                                + 0.25 * math.sin(x / 97 + seed * 2) + 0.2 * rnd.random())
            ys.append(y)
        d.polygon([(0, H)] + list(zip(xs, ys)) + [(W, H)], fill=color)
        return xs, ys

    for (yb, amp, col, seed) in [(hor + 15, 150, (54, 66, 96), 3),
                                 (hor + 45, 120, (32, 42, 68), 11),
                                 (hor + 80, 90, (16, 24, 40), 29)]:
        xs, ys = ridge(yb, amp, col, seed)
        for i in range(1, len(xs) - 1):
            if ys[i] < yb - amp * 0.55:
                d.polygon([(xs[i], ys[i]),
                           (xs[i] - 26, ys[i] + 46),
                           (xs[i] + 26, ys[i] + 40)], fill=(232, 238, 246, 110))

    refl = img.crop((0, 0, W, hor)).transpose(Image.FLIP_TOP_BOTTOM)
    refl = refl.resize((W, H - hor)).filter(ImageFilter.GaussianBlur(3))
    refl = Image.blend(refl, Image.new("RGB", refl.size, (14, 22, 38)), 0.45)
    img.paste(refl, (0, hor))

    d = ImageDraw.Draw(img, "RGBA")
    for _ in range(160):
        y = random.randint(hor + 6, H - 6)
        x = random.randint(-80, W)
        L = random.randint(50, 240)
        d.line([x, y, x + L, y], fill=(220, 230, 240, random.randint(12, 46)), width=1)
    for _ in range(70):
        y = random.randint(hor + 4, H - 10)
        spread = 25 + (y - hor) * 0.18
        x = W * 0.61 + random.uniform(-spread, spread)
        L = random.randint(10, 70)
        d.line([x, y, x + L, y], fill=(255, 214, 150, random.randint(30, 90)), width=2)

    img = grain(img, 0.09)
    img = vignette(img, 0.28)
    img.save(os.path.join(OUT, "Iceland.jpg"), quality=88)


# ---------------------------------------------------------------- swiper.jpg
def make_swiper():
    W, H = 900, 650
    hor = 400
    img = vgrad(W, H, [(0, (252, 226, 172)), (0.34, (250, 196, 132)),
                       (0.58, (238, 142, 92)), (0.62, (208, 120, 84)),
                       (0.64, (116, 76, 66)), (1, (44, 34, 38))])
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([W * 0.56, hor - 130, W * 0.74, hor - 10], fill=(255, 244, 206, 190))
    gd.ellipse([W * 0.63, hor - 96, W * 0.67, hor - 54], fill=(255, 252, 236, 255))
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    img.paste(glow, (0, 0), glow)

    d = ImageDraw.Draw(img, "RGBA")
    rnd = random.Random(7)
    for (yb, amp, col) in [(hor - 10, 70, (150, 96, 78)), (hor + 10, 46, (96, 62, 58))]:
        xs = list(range(0, W + 40, 40))
        ys = [yb - amp * (0.4 + 0.3 * math.sin(x / 160 + yb) + 0.2 * rnd.random()) for x in xs]
        d.polygon([(0, hor + 40)] + list(zip(xs, ys)) + [(W, hor + 40)], fill=col)

    refl = img.crop((0, hor - 120, W, hor)).transpose(Image.FLIP_TOP_BOTTOM)
    refl = refl.resize((W, H - hor)).filter(ImageFilter.GaussianBlur(2.4))
    refl = Image.blend(refl, Image.new("RGB", refl.size, (56, 40, 44)), 0.55)
    img.paste(refl, (0, hor))
    d = ImageDraw.Draw(img, "RGBA")
    for _ in range(120):
        y = random.randint(hor + 4, H - 4)
        x = random.randint(-60, W)
        d.line([x, y, x + random.randint(40, 200), y],
               fill=(255, 226, 176, random.randint(16, 60)), width=1)

    for _ in range(42):
        x = random.randint(-20, W + 20)
        h = random.uniform(90, 230)
        sway = random.uniform(-40, 40)
        d.line([(x, H), (x + sway * 0.4, H - h * 0.6), (x + sway, H - h)],
               fill=(28, 22, 26, 210), width=random.choice([2, 3, 4]))
    for _ in range(7):
        bx, by = random.uniform(120, W - 120), random.uniform(80, 230)
        for k in range(2):
            d.arc([bx + k * 16, by + k * 8, bx + 26 + k * 16, by + 16 + k * 8],
                  190, 340, fill=(40, 34, 36, 200), width=2)

    img = grain(img, 0.10)
    img = vignette(img, 0.30)
    img.save(os.path.join(OUT, "swiper.jpg"), quality=88)


# ---------------------------------------------------------------- 平铺小图
def make_wendi():
    S = 96
    img = Image.new("RGBA", (S, S), (243, 249, 237, 255))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(0, S, 6):
        d.line([0, y, S, y], fill=(228, 240, 222, 255), width=1)
    for x in range(0, S, 6):
        d.line([x, 0, x, S], fill=(235, 244, 230, 255), width=1)
    for gx in range(0, S, 48):
        for gy in range(0, S, 48):
            cx, cy = gx + 24, gy + 24
            for a in (0, 90, 180, 270):
                d.polygon(leaf_poly(cx, cy, a, 15, 7), fill=(214, 232, 206, 255))
            d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(206, 226, 196, 255))
    img.save(os.path.join(OUT, "wendi.png"))


def make_line():
    W, H = 420, 24
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.line([0, 20, W, 20], fill=(160, 196, 158, 255), width=2)
    d.line([0, 21, W, 21], fill=(196, 220, 192, 200), width=1)
    img.save(os.path.join(OUT, "line.png"))


def make_corner():
    S = 84
    base = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    d.arc([-30, -30, 74, 74], 0, 90, fill=(96, 134, 92, 255), width=3)
    d.arc([4, 4, 96, 96], 180, 260, fill=(120, 156, 112, 255), width=2)
    for (cx, cy, ang, L, Wd, col) in [
            (16, 16, 8, 40, 17, (106, 148, 100)),
            (18, 20, 52, 44, 18, (86, 130, 86)),
            (20, 12, -18, 30, 13, (132, 170, 120)),
            (10, 26, 78, 30, 13, (120, 160, 108)),
            (26, 34, 120, 30, 12, (96, 140, 92)),
            (34, 24, 30, 28, 11, (140, 176, 128))]:
        d.polygon(leaf_poly(cx, cy, ang, L, Wd), fill=col + (255,))
        a = math.radians(ang)
        d.line([cx, cy, cx + math.cos(a) * L * 0.8, cy + math.sin(a) * L * 0.8],
               fill=(70, 108, 72, 160), width=1)
    for (cx, cy, r) in [(34, 30, 6), (22, 44, 5), (46, 18, 4)]:
        for k in range(5):
            a = k * math.tau / 5
            px, py = cx + math.cos(a) * r, cy + math.sin(a) * r
            d.ellipse([px - r * 0.75, py - r * 0.75, px + r * 0.75, py + r * 0.75],
                      fill=(214, 120, 120, 200))
        d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45],
                  fill=(238, 196, 110, 255))
    base = base.filter(ImageFilter.GaussianBlur(0.4))
    names = {0: "topleft.png", 270: "topright.png",
             180: "bottomright.png", 90: "bottomleft.png"}
    for deg, name in names.items():
        base.rotate(deg, expand=False, resample=Image.BICUBIC).save(os.path.join(OUT, name))


def make_bk():
    S = 45
    img = Image.new("RGBA", (S, S), (94, 58, 28, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, S - 1, S - 1], outline=(62, 36, 16, 255), width=1)
    d.rectangle([2, 2, S - 3, S - 3], outline=(214, 170, 92, 255), width=2)
    d.rectangle([12, 12, S - 13, S - 13], outline=(188, 142, 70, 255), width=3)
    for (cx, cy) in [(8, 8), (S - 9, 8), (8, S - 9), (S - 9, S - 9)]:
        for k in range(6):
            a = k * math.tau / 6
            px, py = cx + math.cos(a) * 4.2, cy + math.sin(a) * 4.2
            d.ellipse([px - 2.4, py - 2.4, px + 2.4, py + 2.4], fill=(226, 184, 106, 255))
        d.ellipse([cx - 2.6, cy - 2.6, cx + 2.6, cy + 2.6], fill=(196, 92, 62, 255))
    img.save(os.path.join(OUT, "bk.png"))


if __name__ == "__main__":
    make_chishang()
    make_iceland()
    make_swiper()
    make_wendi()
    make_line()
    make_corner()
    make_bk()
    print("assets generated in", OUT)

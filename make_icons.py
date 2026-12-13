#!/usr/bin/env python3
"""집밥식단표 앱 아이콘 생성 — 스팀 나는 밥그릇, 따뜻한 테라코타 바탕."""
from PIL import Image, ImageDraw
import os, math

TERRA = (190, 85, 55, 255)
CREAM = (255, 252, 245, 255)
BASE = 1024
RES = "meal_plan_app/android/app/src/main/res"


def artwork(draw, s=1.0, color=CREAM):
    """1000 단위 좌표계에 스팀 나는 밥그릇을 그린다. s = 픽셀 배율."""
    def P(x, y):
        return (x * s, y * s)

    lw = max(1, int(38 * s))
    for i, x in enumerate((398, 500, 602)):
        pts = []
        for k in range(21):
            t = k / 20.0
            y = 452 - t * 200
            xx = x + 24 * math.sin(t * math.pi * 1.6 + i * 0.9)
            pts.append(P(xx, y))
        draw.line(pts, fill=color, width=lw, joint="curve")
        r = lw / 2.0
        for p in (pts[0], pts[-1]):
            draw.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=color)

    # 그릇 받침 (몸통 뒤에 깔아 아래로 살짝 보이게)
    draw.rounded_rectangle([P(424, 780)[0], P(424, 780)[1], P(576, 900)[0], P(576, 900)[1]],
                           radius=max(1, int(34 * s)), fill=color)

    # 그릇 몸통 (아래 반원)
    draw.pieslice([P(250, 335)[0], P(250, 335)[1], P(750, 835)[0], P(750, 835)[1]],
                  start=0, end=180, fill=color)

    # 그릇 테두리 (몸통보다 넓은 타원 — 그릇 아가리를 덮는 뚜껑 모양 립)
    draw.ellipse([P(232, 536)[0], P(232, 536)[1], P(768, 664)[0], P(768, 664)[1]], fill=color)


def art_layer(color=CREAM):
    img = Image.new("RGBA", (BASE, BASE), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    artwork(d, BASE / 1000.0, color)
    bb = img.getbbox()
    return img.crop(bb)


def fit(art, target_px):
    ratio = target_px / max(art.size)
    return art.resize((max(1, round(art.width * ratio)), max(1, round(art.height * ratio))),
                      Image.LANCZOS)


def make_legacy(size, path, round_shape=False):
    bg = Image.new("RGBA", (BASE, BASE), (0, 0, 0, 0))
    d = ImageDraw.Draw(bg)
    if round_shape:
        d.ellipse([0, 0, BASE - 1, BASE - 1], fill=TERRA)
    else:
        d.rounded_rectangle([0, 0, BASE - 1, BASE - 1], radius=int(BASE * 0.23), fill=TERRA)
    art = fit(art_layer(), int(BASE * 0.62))
    bg.paste(art, ((BASE - art.width) // 2, (BASE - art.height) // 2), art)
    bg.resize((size, size), Image.LANCZOS).save(path)


def make_foreground(size, path):
    art = fit(art_layer(), int(BASE * 0.56))
    out = Image.new("RGBA", (BASE, BASE), (0, 0, 0, 0))
    out.paste(art, ((BASE - art.width) // 2, (BASE - art.height) // 2), art)
    out.resize((size, size), Image.LANCZOS).save(path)


for folder, size in (("mipmap-mdpi", 48), ("mipmap-hdpi", 72), ("mipmap-xhdpi", 96),
                     ("mipmap-xxhdpi", 144), ("mipmap-xxxhdpi", 192)):
    os.makedirs(f"{RES}/{folder}", exist_ok=True)
    make_legacy(size, f"{RES}/{folder}/ic_launcher.png")
    make_legacy(size, f"{RES}/{folder}/ic_launcher_round.png", round_shape=True)

for folder, size in (("mipmap-mdpi", 108), ("mipmap-hdpi", 162), ("mipmap-xhdpi", 216),
                     ("mipmap-xxhdpi", 324), ("mipmap-xxxhdpi", 432)):
    os.makedirs(f"{RES}/{folder}", exist_ok=True)
    make_foreground(size, f"{RES}/{folder}/ic_launcher_foreground.png")

make_legacy(512, "/workspace/meal_plan_app/icon_preview.png")
make_legacy(512, "/workspace/meal_plan_app/icon_round_preview.png", round_shape=True)
make_foreground(512, "/workspace/meal_plan_app/icon_foreground_preview.png")
print("done")

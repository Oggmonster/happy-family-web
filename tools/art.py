"""Draws the site's own pictures with the game's own kit (store/_src in the game's repository) and packs the captures.

    python tools/art.py <path to the game's checkout> [<folder with fresh 1920x1080 captures>]

Pictures are written one file pixel per dot and made large by the browser (image-rendering: pixelated), so they stay sharp."""
import math
import os
import random
import sys

GAME = os.path.abspath(sys.argv[1])
CAPTURES = sys.argv[2] if len(sys.argv) > 2 else None
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "img")
sys.path.insert(0, os.path.join(GAME, "store", "_src"))
import logos  # noqa: E402
from ideas import DAY, GRASS, hill, suitcase  # noqa: E402
from kit import *  # noqa: E402,F403
from PIL import Image, ImageDraw  # noqa: E402

LINE = "Max Theo Luna Dottie Juno Dez Gus Zuri Beatrix Ziggy Lorelei Arnold".split()      # the smallest last: he is the one who gets lost


def out(im, name):
    im.save(os.path.join(OUT, name), optimize=True)
    print(name, im.size)


def hero():
    """The suitcase with the name on it, in the middle of the whole world. It goes on as flat sky above and flat grass below."""
    w, hh, c = 960, 236, 480
    im, d = new(w, hh, h(DAY[-1]))
    bands(im, 0, 196, DAY, 3, 3)
    for i, (x, y, size) in enumerate(((60, 78, 90), (206, 48, 66), (292, 112, 74), (606, 60, 60), (668, 118, 84), (800, 56, 80), (884, 112, 70), (4, 130, 56), (150, 132, 54), (742, 146, 54))):
        cloud(im, x, y, size, seed=i + 2)
    hill(im, 184, 22, ("#5aa88a", "#7ac49a", "#9ad8a8", "#c8f0c0"), seed=7)
    snow_peak(im, 716, 204, 150, 84)
    snow_peak(im, 236, 206, 110, 54, ("#5a8ab8", "#7aa8d0"))
    d = ImageDraw.Draw(im)
    top = hill(im, 189, 22, GRASS, seed=4)
    for draw, x in ((shells_house, 60), (pyramid, 150), (eiffel, 214), (onions, 274), (acacia, 324), (giraffe, 346), (clock_tower, 618), (torii, 664), (liberty, 736)):
        draw(d, x, top[x] + 3)
    top = hill(im, 192, 22, GRASS, seed=4)
    for x, high, lean in ((22, 50, 1), (112, 40, -1), (786, 46, -1), (930, 52, 1)):
        palm(im, x, top[x] + 7, high, lean, x)
    d = ImageDraw.Draw(im)
    plane(d, 330, 34, trail=80)
    rng = random.Random(4)
    for _ in range(80):
        x = rng.randrange(w)
        y = top[x] + rng.randint(8, 34)
        if y < hh - 4 and not c - 122 < x < c + 122:
            d.rectangle((x, y, x + 1, y + 1), fill=h(rng.choice(["#ffc53d", "#ff8ac0", "#ffffff", "#ef4a78"])))
    at = lambda x: c + x - 154                                                  # the places on the approved main capsule, whose middle is 154
    suitcase(im, c, 38, 218, 201,
             back=[("Max", at(72)), ("Gus", at(107)), ("Dez", at(178)), ("Luna", at(208)), ("Lorelei", at(236))],
             front_row=[("Theo", at(66)), ("Dottie", at(101)), ("Juno", at(136)), ("Beatrix", at(171)), ("Ziggy", at(206)), ("Zuri", at(241))],
             legs=at(155), straps=[], handle=0, front_top=66, stickers=[("tower", at(50), 121), ("gate", at(243), 122)])
    n = logos.title("patch", ["HAPPY", "FAMILY"], 204, 80)
    im.alpha_composite(n, (round(c - n.width / 2), round(156 - n.height / 2)))
    d = ImageDraw.Draw(im)
    for y in range(218, hh):                                                    # the last rows run out into the flat grass the page goes on with
        for x in range(w):
            if rng.random() < (y - 217) / (hh - 218):
                im.putpixel((x, y), h(GRASS[0]))
    out(im.convert("RGB"), "hero.png")
    out(n, "logo.png")


def family():
    """Everybody in the line: a column each, standing and two steps, so that the page can walk them."""
    cw, ch = 32, 62
    im, _ = new(cw * len(LINE), ch * 3)
    for i, who in enumerate(LINE):
        for step in range(3):
            im.alpha_composite(frame(WHO[who], "right", step, ROOM), (i * cw, step * ch))
    out(im, "family.png")
    lost, _ = new(cw, ch)
    lost.alpha_composite(frame(WHO["Arnold"], "front", 0, ROOM))
    out(lost.crop(lost.getbbox()), "lost.png")


def edge(name, upper, lower, seed):
    """Where one part of the day turns into the next: a slow wave of dots that repeats itself sideways, with a step between."""
    w, hh = 384, 14
    im, d = new(w, hh, h(upper))
    rng = random.Random(seed)
    a, b = rng.uniform(0, 6), rng.uniform(0, 6)
    turn = 2 * math.pi / w
    for x in range(w):
        y = 5 + math.sin(x * turn * 3 + a) * 2.6 + math.sin(x * turn * 8 + b) * 1.2
        d.line((x, round(y), x, hh), fill=mix(upper, lower, 0.5))
        d.line((x, round(y + 4 + math.sin(x * turn * 5 + b)), x, hh), fill=h(lower))
    out(im.convert("RGB"), f"edge_{name}.png")


def captures():
    kit = os.path.join(OUT, "..", "press", "kit")
    for f in sorted(os.listdir(CAPTURES)):
        if f.endswith(".png"):
            im = Image.open(os.path.join(CAPTURES, f)).convert("RGB")
            to = os.path.join(OUT, "shot_" + f[:-4] + ".webp")
            im.save(to, lossless=True, method=6)
            if os.path.getsize(to) > 200_000:                                   # lamplight has too many colours to be kept whole
                im.save(to, quality=88, method=6)
            im.save(os.path.join(kit, f), optimize=True)
            print("shot", f, os.path.getsize(os.path.join(OUT, "shot_" + f[:-4] + ".webp")) // 1024, "kB")


def sharing():
    """What a link to the page looks like when somebody shares it, and the icon."""
    im = Image.open(os.path.join(GAME, "store", "art", "main_capsule_1232x706.png")).convert("RGB")
    im.crop((16, 30, 1216, 660)).save(os.path.join(OUT, "share.png"), optimize=True)
    icon = Image.open(os.path.join(GAME, "assets", "ui", "icon", "happy_family.png"))
    icon.save(os.path.join(OUT, "icon.png"), optimize=True)
    icon.resize((192, 192), Image.LANCZOS).save(os.path.join(OUT, "icon_192.png"), optimize=True)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    hero()
    family()
    for args in (("paper", GRASS[0], "#fff3d6", 1), ("sky", "#fff3d6", "#8fd6f5", 2), ("noon", "#8fd6f5", "#ffc861", 3), ("dusk", "#ffc861", "#ee6f5c", 4),
                 ("evening", "#ee6f5c", "#3a2470", 5), ("night", "#3a2470", "#17143a", 6)):
        edge(*args)
    sharing()
    if CAPTURES:
        captures()

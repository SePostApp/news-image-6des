# render.py — draws the 1024x1024 world-news infographic for Sunday 6 December 2026.
# Build-time only: the entry program (main.ts) just copies the finished entry.png.
# All facts were checked against news reported on 6 December 2026 (CNN, Reuters,
# CCTV/Xinhua, Al Jazeera, AP). Run: python3 render.py  ->  writes entry.png

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (11, 18, 32)
CARD = (26, 36, 56)
CARD_EDGE = (52, 68, 96)
WHITE = (255, 255, 255)
GREY = (168, 180, 198)
DIM = (130, 142, 160)
RED = (232, 72, 72)
DARKTXT = (16, 20, 30)

NOTO = "/usr/share/fonts/truetype/noto/"
F_BOLD = NOTO + "NotoSans-Bold.ttf"
F_CONDB = NOTO + "NotoSans-CondensedBold.ttf"
F_COND = NOTO + "NotoSans-Condensed.ttf"
F_REG = NOTO + "NotoSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_card(d, x, y, w, h, tag, tag_bg, headline, body):
    d.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=CARD,
                        outline=CARD_EDGE, width=2)
    pad = 22
    # tag chip
    tf = font(F_CONDB, 20)
    tw = d.textlength(tag, font=tf)
    chip_h, chip_w = 32, int(tw) + 28
    d.rounded_rectangle([x + pad, y + 16, x + pad + chip_w, y + 16 + chip_h],
                        radius=8, fill=tag_bg)
    d.text((x + pad + 14, y + 16 + 5), tag, font=tf, fill=DARKTXT)
    # headline
    hf = font(F_BOLD, 31)
    lines = wrap(d, headline, hf, w - 2 * pad)
    hy = y + 60
    for ln in lines[:2]:
        d.text((x + pad, hy), ln, font=hf, fill=WHITE)
        hy += 37
    # body
    bf = font(F_COND, 22)
    blines = wrap(d, body, bf, w - 2 * pad)
    by = hy + 8
    for ln in blines[:2]:
        d.text((x + pad, by), ln, font=bf, fill=GREY)
        by += 27


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

MX = 46  # side margin

# header
hf = font(F_BOLD, 27)
d.text((MX, 40), "SUNDAY \u00b7 6 DECEMBER 2026", font=hf, fill=RED)
wr = d.textlength("WORLD NEWS", font=hf)
d.text((W - MX - wr, 40), "WORLD NEWS", font=hf, fill=GREY)

# title (one line, shrink until it fits)
title = "WORLD NEWS IN ONE IMAGE"
tsize = 58
while True:
    tf = font(F_BOLD, tsize)
    if d.textlength(title, font=tf) <= W - 2 * MX:
        break
    tsize -= 1
d.text((MX, 82), title, font=tf, fill=WHITE)

# subtitle
sf = font(F_REG, 24)
d.text((MX, 158), "The day\u2019s six biggest stories, from every corner of the globe.",
       font=sf, fill=GREY)

# red rule
d.rectangle([MX, 192, W - MX, 197], fill=RED)

cards = [
    ("USA", (232, 72, 72),
     "Fort Hood shooter executed by firing squad",
     "Nidal Hasan was executed on Saturday after the Supreme Court refused a final appeal."),
    ("PAKISTAN", (245, 158, 66),
     "8 hostages killed in mine attack",
     "Gunmen stormed the Reko Diq mine; eight hostages died, among them foreign nationals."),
    ("CHINA", (250, 204, 72),
     "Tunnel fire kills 26 in Fujian",
     "A truck caught fire in a tunnel on the Shenyang\u2013Haikou Expressway, killing 26."),
    ("MIDDLE EAST", (178, 132, 245),
     "US F-16 downed over Hormuz",
     "A US fighter jet went down over the Strait of Hormuz; the pilot was rescued off Oman."),
    ("USA", (96, 165, 250),
     "Trump names Waltz press secretary",
     "Mike Waltz, the UN ambassador, becomes White House press secretary on 1 January."),
    ("MARKETS", (86, 205, 130),
     "Bitcoin drops below $41,000",
     "Bitcoin has halved in about a month as AI advances stoke fears over encryption."),
]

CW = (W - 2 * MX - 16) // 2
CH = 210
y0 = 208
for i, (tag, bg, head, body) in enumerate(cards):
    x = MX + (i % 2) * (CW + 16)
    y = y0 + (i // 2) * (CH + 16)
    draw_card(d, x, y, CW, CH, tag, bg, head, body)

# also today strip
sy = y0 + 3 * CH + 2 * 16 + 14
d.rounded_rectangle([MX, sy, W - MX, sy + 68], radius=14, fill=CARD,
                    outline=CARD_EDGE, width=2)
af = font(F_CONDB, 21)
label = "ALSO TODAY"
d.text((MX + 22, sy + 21), label, font=af, fill=RED)
tf2 = font(F_COND, 21)
also = ("MI6 chief: 600,000+ Russian troops killed in Ukraine  \u00b7  "
        "Hadjar takes maiden F1 pole in Abu Dhabi  \u00b7  "
        "Brentford hold Man City 1\u20131")
tx = MX + 22 + d.textlength(label + "   ", font=af)
lines = wrap(d, also, tf2, W - MX - tx - 20)
ty = sy + 10
for ln in lines[:2]:
    d.text((tx, ty), ln, font=tf2, fill=GREY)
    ty += 26

# footer
ff = font(F_COND, 18)
foot = "All stories reported on Sunday, 6 December 2026 \u00b7 Sources: CNN, Reuters, CCTV, Al Jazeera, AP"
fw = d.textlength(foot, font=ff)
d.text(((W - fw) / 2, H - 36), foot, font=ff, fill=DIM)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)

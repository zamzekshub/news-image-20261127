#!/usr/bin/env python3
"""Draw the news-image entry: one 1024x1024 newspaper front page summing up
Friday 27 November 2026 world news. Crisp PIL text, no generated imagery,
so every word is exactly as reported. Output: entry.png next to this file."""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (251, 250, 245)
INK = (17, 20, 24)
NAVY = (18, 41, 77)
RED = (179, 38, 30)
GREY = (90, 96, 104)
LIGHT = (233, 231, 224)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def star(d, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        ang = math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy - rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def eu_flag(d, x, y, s):
    d.ellipse([x, y, x + s, y + s], fill=(0, 51, 153))
    import math
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        star(d, x + s / 2 + s * 0.36 * math.cos(ang),
             y + s / 2 + s * 0.36 * math.sin(ang), s * 0.055, (255, 204, 0))


def ship_icon(d, x, y, s, color):
    d.polygon([(x, y + s * 0.55), (x + s, y + s * 0.55),
               (x + s * 0.85, y + s * 0.9), (x + s * 0.15, y + s * 0.9)],
              fill=color)
    d.rectangle([x + s * 0.12, y + s * 0.28, x + s * 0.36, y + s * 0.55],
                fill=(179, 38, 30))
    d.rectangle([x + s * 0.40, y + s * 0.28, x + s * 0.64, y + s * 0.55],
                fill=(31, 78, 121))
    d.rectangle([x + s * 0.68, y + s * 0.28, x + s * 0.88, y + s * 0.55],
                fill=(122, 90, 18))
    d.rectangle([x + s * 0.48, y, x + s * 0.52, y + s * 0.28], fill=color)


def drone_icon(d, x, y, s, color):
    d.ellipse([x + s * 0.35, y + s * 0.38, x + s * 0.65, y + s * 0.62],
              fill=color)
    for cx, cy in ((x + s * 0.12, y + s * 0.12), (x + s * 0.88, y + s * 0.12),
                   (x + s * 0.12, y + s * 0.88), (x + s * 0.88, y + s * 0.88)):
        d.ellipse([cx - s * 0.14, cy - s * 0.14, cx + s * 0.14, cy + s * 0.14],
                  outline=color, width=4)
        d.line([x + s * 0.5, y + s * 0.5, cx, cy], fill=color, width=4)


def virus_icon(d, x, y, s, color):
    d.ellipse([x + s * 0.2, y + s * 0.2, x + s * 0.8, y + s * 0.8], fill=color)
    import math
    for i in range(10):
        ang = i * math.pi / 5
        d.line([x + s * 0.5 + s * 0.32 * math.cos(ang),
                y + s * 0.5 + s * 0.32 * math.sin(ang),
                x + s * 0.5 + s * 0.48 * math.cos(ang),
                y + s * 0.5 + s * 0.48 * math.sin(ang)],
               fill=color, width=5)
    d.ellipse([x + s * 0.38, y + s * 0.34, x + s * 0.5, y + s * 0.46],
              fill=WHITE)
    d.ellipse([x + s * 0.56, y + s * 0.58, x + s * 0.66, y + s * 0.68],
              fill=WHITE)


def ballot_icon(d, x, y, s, color):
    d.rectangle([x + s * 0.12, y + s * 0.42, x + s * 0.88, y + s * 0.92],
                fill=color)
    d.rectangle([x + s * 0.34, y + s * 0.42, x + s * 0.66, y + s * 0.52],
                fill=WHITE)
    d.polygon([(x + s * 0.42, y + s * 0.05), (x + s * 0.62, y + s * 0.05),
               (x + s * 0.58, y + s * 0.42), (x + s * 0.46, y + s * 0.42)],
              fill=WHITE, outline=color)


def storm_icon(d, x, y, s, color):
    d.ellipse([x + s * 0.08, y + s * 0.28, x + s * 0.5, y + s * 0.62],
              fill=color)
    d.ellipse([x + s * 0.38, y + s * 0.18, x + s * 0.82, y + s * 0.58],
              fill=color)
    d.ellipse([x + s * 0.55, y + s * 0.32, x + s * 0.95, y + s * 0.62],
              fill=color)
    d.polygon([(x + s * 0.52, y + s * 0.58), (x + s * 0.32, y + s * 0.95),
               (x + s * 0.48, y + s * 0.95), (x + s * 0.42, y + s * 0.72),
               (x + s * 0.62, y + s * 0.72), (x + s * 0.44, y + s * 0.58)],
              fill=(255, 204, 0))


def oil_icon(d, x, y, s, color):
    d.rectangle([x + s * 0.22, y + s * 0.08, x + s * 0.78, y + s * 0.92],
                fill=color)
    d.rectangle([x + s * 0.22, y + s * 0.3, x + s * 0.78, y + s * 0.36],
                fill=WHITE)
    d.rectangle([x + s * 0.22, y + s * 0.6, x + s * 0.78, y + s * 0.66],
                fill=WHITE)


def card(d, x, y, w, h, tag, tag_color, headline, summary, icon):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10,
                        fill=WHITE, outline=LIGHT, width=2)
    d.rounded_rectangle([x, y, x + w, y + 34], radius=10, fill=tag_color)
    d.rectangle([x, y + 20, x + w, y + 34], fill=tag_color)
    tf = font(SANS_B, 19)
    d.text((x + 14, y + 7), tag, font=tf, fill=WHITE)
    text_w = w - 28 - 70
    hf = font(SANS_B, 26)
    lines = wrap(d, headline, hf, text_w)
    ty = y + 44
    for ln in lines[:2]:
        d.text((x + 14, ty), ln, font=hf, fill=INK)
        ty += 31
    sf = font(SANS, 20)
    lines = wrap(d, summary, sf, text_w)
    ty += 6
    for ln in lines[:2]:
        d.text((x + 14, ty), ln, font=sf, fill=(60, 64, 70))
        ty += 25
    if icon:
        icon(d, x + w - 62, y + 46, 50, tag_color)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28

    # Masthead
    tf = font(SERIF_B, 62)
    title = "THE WORLD IN ONE IMAGE"
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 26), title, font=tf, fill=NAVY)
    df = font(SANS_B, 34)
    date = "FRIDAY  ·  27 NOVEMBER 2026"
    dw = d.textlength(date, font=df)
    d.text(((W - dw) / 2, 102), date, font=df, fill=RED)
    d.line([m, 152, W - m, 152], fill=NAVY, width=4)
    d.line([m, 158, W - m, 158], fill=RED, width=2)

    # Lead story: EU deadlock on the Ukraine loan
    lx, ly, lw, lh = m, 172, W - 2 * m, 200
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=12,
                        fill=WHITE, outline=LIGHT, width=2)
    d.rounded_rectangle([lx, ly, lx + lw, ly + 38], radius=12, fill=NAVY)
    d.rectangle([lx, ly + 24, lx + lw, ly + 38], fill=NAVY)
    tf = font(SANS_B, 20)
    d.text((lx + 16, ly + 8), "EUROPE  —  LEAD STORY", font=tf, fill=WHITE)
    hf = font(SANS_B, 44)
    d.text((lx + 16, ly + 52), "EU FAILS TO AGREE €45BN", font=hf, fill=INK)
    d.text((lx + 16, ly + 100), "UKRAINE LOAN", font=hf, fill=INK)
    sf = font(SANS, 23)
    for i, ln in enumerate(wrap(
            d, "After 12+ hours in Brussels, leaders leave the 2028–34 "
               "budget and the loan undecided until December.",
            sf, lw - 220)):
        d.text((lx + 16, ly + 146 + i * 27), ln, font=sf, fill=(60, 64, 70))
    eu_flag(d, lx + lw - 150, ly + 62, 120)

    # Grid of five stories + one "also today" card
    gx, gy = m, 380
    gap = 14
    cw, ch = (W - 2 * m - gap) // 2, 168
    stories = [
        ("MIDDLE EAST", (156, 43, 46),
         "US DISABLES 2ND SHIP IN IRAN BLOCKADE",
         "A Palau-flagged tanker is stopped in the Gulf of Oman; "
         "oil nears $98.", ship_icon),
        ("UKRAINE", (47, 111, 79),
         "RUSSIA FIRES 155 DRONES OVERNIGHT",
         "Air defences down 110; strikes hit 27 sites, one killed.",
         drone_icon),
        ("AFRICA", (122, 90, 18),
         "CONGO EBOLA PASSES 12,000 CASES",
         "5,904 dead in the second-largest outbreak on record.",
         virus_icon),
        ("EUROPE", (31, 78, 121),
         "SPAIN VOTES SUNDAY",
         "Snap election: conservatives lead; Sánchez trails.",
         ballot_icon),
        ("AMERICAS", (74, 74, 140),
         "THANKSGIVING STORMS CUT POWER",
         "Hundreds of thousands of US homes still dark after the "
         "storms.", storm_icon),
        ("MARKETS", (85, 85, 85),
         "OIL NEARS $98, STOCKS RISE",
         "Brent crude climbs on Gulf tensions; Shanghai up 3.74%.",
         oil_icon),
    ]
    for i, (tag, color, head, summ, icon) in enumerate(stories):
        x = gx + (i % 2) * (cw + gap)
        y = gy + (i // 2) * (ch + gap)
        card(d, x, y, cw, ch, tag, color, head, summ, icon)

    # Also today strip
    ay = gy + 3 * (ch + gap) + 10
    d.rounded_rectangle([m, ay, W - m, ay + 54], radius=10,
                        fill=NAVY, outline=NAVY)
    af = font(SANS_B, 21)
    d.text((m + 16, ay + 6), "ALSO TODAY", font=af, fill=(255, 204, 0))
    sf = font(SANS, 20)
    d.text((m + 16, ay + 30),
           "Gaza strikes kill 4  •  NZ parliament deadlocked  •  "
           "Kenya cult leader convicted",
           font=sf, fill=WHITE)

    # Footer
    ff = font(SANS, 18)
    foot = "As reported on 27 November 2026  ·  AP · Reuters · BBC · United Nations"
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, H - 28), foot, font=ff, fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()

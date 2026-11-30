"""Draw the news poster: 1024x1024, flat shapes and simple icons a kid reads in seconds."""
from PIL import Image, ImageDraw, ImageFont
import os

W = H = 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
INK = (17, 24, 39); WHITE = (255, 255, 255); RED = (220, 38, 38); GOLD = (250, 204, 21)
NAVY = (15, 23, 42); SKY = (186, 230, 253); TEAL = (13, 148, 136); ORANGE = (249, 115, 22)
GREY = (203, 213, 225); BLUE = (29, 78, 216)


def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else SANS, size)


def center(d, y, text, size, fill, bold=True):
    d.text((W // 2, y), text, font=font(size, bold), fill=fill, anchor="mm")


def card(d, x, y, w, h, bg):
    d.rounded_rectangle([x, y, x + w, y + h], radius=22, fill=bg)


def wrap(d, x, y, text, size, fill, width, lh):
    words, line, out = text.split(), "", []
    for wd in words:
        t = (line + " " + wd).strip()
        if d.textlength(t, font=font(size)) <= width:
            line = t
        else:
            out.append(line); line = wd
    out.append(line)
    for i, ln in enumerate(out):
        d.text((x, y + i * lh), ln, font=font(size), fill=fill)


def header(d):
    d.rectangle([0, 0, W, 158], fill=RED)
    center(d, 62, "THE WORLD ON SUNDAY", 52, WHITE)
    center(d, 122, "29 NOVEMBER 2026", 40, GOLD)


def card_one(d):
    card(d, 34, 186, 468, 330, WHITE)
    d.text((58, 210), "1. SPAIN VOTES", font=font(30), fill=RED)
    bx, by = 258, 344
    d.rectangle([bx - 70, by, bx + 70, by + 95], fill=BLUE)
    d.rectangle([bx - 78, by - 18, bx + 78, by + 10], fill=NAVY)
    d.rectangle([bx - 18, by - 76, bx + 18, by - 8], fill=WHITE)
    d.polygon([(bx + 40, by + 30), (bx + 58, by + 48), (bx + 84, by + 12)], fill=GOLD)
    d.line([(bx + 58, by + 48), (bx + 84, by + 12)], fill=GOLD, width=10)
    d.text((58, 452), "A snap election; the far", font=font(26), fill=INK)
    d.text((58, 486), "may join the government.", font=font(27), fill=INK)


def card_two(d):
    card(d, 522, 186, 468, 330, WHITE)
    d.text((546, 214), "2. PEACE TALKS", font=font(32), fill=(22, 163, 74))
    cx, cy = 756, 348
    d.ellipse([cx - 92, cy - 92, cx + 92, cy + 92], fill=(219, 234, 254))
    d.ellipse([cx - 60, cy - 26, cx + 44, cy + 30], fill=WHITE, outline=GREY, width=3)
    d.ellipse([cx + 26, cy - 46, cx + 62, cy - 12], fill=WHITE, outline=GREY, width=3)
    d.polygon([(cx + 62, cy - 30), (cx + 84, cy - 26), (cx + 62, cy - 20)], fill=ORANGE)
    d.polygon([(cx - 10, cy - 26), (cx + 30, cy - 66), (cx + 40, cy - 24)], fill=WHITE, outline=GREY)
    d.ellipse([cx + 44, cy - 38, cx + 49, cy - 33], fill=INK)
    d.text((546, 444), "Ukraine offers to stop", font=font(26), fill=INK)
    d.text((546, 478), "fighting and talk peace.", font=font(26), fill=INK)


def card_three(d):
    card(d, 34, 538, 468, 330, WHITE)
    d.text((58, 566), "3. QUAKE IN LA", font=font(32), fill=ORANGE)
    gx, gy = 268, 730
    d.rectangle([gx - 140, gy, gx + 140, gy + 14], fill=(120, 113, 108))
    d.line([(gx - 140, gy), (gx - 60, gy + 8), (gx + 4, gy - 6), (gx + 70, gy + 8), (gx + 140, gy + 2)], fill=INK, width=6)
    for lx, lh in [(-96, 44), (-52, 70), (0, 92), (52, 70), (96, 44)]:
        d.line([(gx + lx, gy - 26), (gx + lx, gy - 26 - lh)], fill=ORANGE, width=10)
    d.text((58, 776), "A big earthquake hits", font=font(26), fill=INK)
    d.text((58, 810), "Los Angeles. Glass breaks.", font=font(26), fill=INK)


def card_four(d):
    card(d, 522, 538, 468, 330, WHITE)
    d.text((546, 566), "4. MISSILES STOPPED", font=font(30), fill=TEAL)
    sx, sy = 756, 748
    d.ellipse([sx - 12, sy - 12, sx + 12, sy + 12], fill=TEAL)
    d.line([(sx, sy), (sx - 80, sy - 96)], fill=INK, width=4)
    d.line([(sx, sy), (sx + 10, sy - 108)], fill=INK, width=4)
    d.line([(sx, sy), (sx + 88, sy - 84)], fill=INK, width=4)
    d.ellipse([sx - 96, sy - 122, sx - 60, sy - 86], fill=SKY, outline=TEAL, width=5)
    d.ellipse([sx - 8, sy - 134, sx + 28, sy - 98], fill=SKY, outline=TEAL, width=5)
    d.ellipse([sx + 74, sy - 110, sx + 110, sy - 74], fill=SKY, outline=TEAL, width=5)
    for k in range(3):
        d.line([(sx - 80 + k * 8, sy - 104 + k * 6), (sx - 48 + k * 8, sy - 136 + k * 6)], fill=RED, width=5)
    d.text((546, 776), "Saudi Arabia shoots down", font=font(26), fill=INK)
    d.text((546, 810), "missiles fired from Yemen.", font=font(26), fill=INK)


def strip(d):
    card(d, 34, 890, 956, 108, (30, 41, 59))
    d.ellipse([54, 908, 122, 976], fill=WHITE)
    d.text((88, 942), "F1", font=font(26), fill=INK, anchor="mm")
    d.text((142, 918), "SPORTS: Antonelli wins the F1 Qatar Grand Prix", font=font(30), fill=WHITE)
    d.text((142, 958), "Mike Love of the Beach Boys dies at 85", font=font(27), fill=GREY, bold=False)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, H], fill=NAVY)
    header(d)
    card_one(d)
    card_two(d)
    card_three(d)
    card_four(d)
    strip(d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print("png", img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

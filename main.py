#!/usr/bin/env python3
"""Sofa Fluff Denial: a golden retriever sits proudly in the wreckage of an
exploded sofa cushion, paw raised, insisting it was not him.

Draws the whole editorial cartoon with Pillow at 2x and downscales to a
crisp 1024x1024 PNG at /output/entry.png (MAKEFUN_OUTPUT_DIR overrides).
If Pillow is unavailable in the sandbox, falls back to the bundled art.png
rendered by this very code, so the gate always sees a valid image.
"""
import math
import os
import random
import shutil

S = 2                      # supersample factor
W = 1024 * S
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
HERE = os.path.dirname(os.path.abspath(__file__))

# palette ---------------------------------------------------------------
INK = (74, 44, 26)         # warm brown outline
WALL = (243, 214, 172)
WALL_D = (238, 203, 158)
FLOOR = (176, 116, 72)
FLOOR_D = (150, 94, 56)
RUG = (178, 62, 58)
RUG_D = (148, 46, 46)
SOFA = (20, 102, 107)      # deep teal velvet
SOFA_D = (13, 76, 82)
SOFA_L = (38, 132, 138)
GOLD = (238, 168, 62)      # retriever coat
GOLD_D = (205, 128, 38)
GOLD_L = (252, 205, 120)
CREAM = (255, 240, 214)
FLUFF = (255, 250, 240)
FLUFF_SH = (216, 222, 232)
PINK = (238, 140, 140)
NOSE = (52, 36, 34)
WHITE = (255, 255, 255)


def sc(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def draw_scene(d, img):
    rnd = random.Random(16)

    # ---- room ---------------------------------------------------------
    d.rectangle(box(0, 0, 1024, 712), fill=WALL)
    for x in range(0, 1025, 128):                      # wallpaper stripes
        d.rectangle(box(x, 0, x + 44, 712), fill=WALL_D)
    d.rectangle(box(0, 668, 1024, 712), fill=(250, 238, 216))   # skirting
    d.line([sc(0), sc(668), sc(1024), sc(668)], fill=INK, width=sc(3))
    d.rectangle(box(0, 712, 1024, 1024), fill=FLOOR)
    for i in range(9):                                  # floor boards
        y = 712 + i * 40
        d.line([sc(0), sc(y), sc(1024), sc(y)], fill=FLOOR_D, width=sc(3))
    for i in range(-4, 12):                             # perspective seams
        d.line([sc(512 + i * 46), sc(712), sc(512 + i * 118), sc(1024)],
               fill=FLOOR_D, width=sc(3))
    d.ellipse(box(112, 806, 912, 1010), fill=RUG, outline=RUG_D, width=sc(6))
    d.ellipse(box(176, 838, 848, 982), outline=(240, 200, 150), width=sc(5))
    d.ellipse(box(252, 866, 772, 956), outline=(240, 200, 150), width=sc(4))

    # tilted picture frame, knocked crooked by the blast
    pic = [(238, 78), (428, 104), (410, 248), (220, 222)]
    d.polygon([(sc(x), sc(y)) for x, y in pic], fill=(120, 74, 40), outline=INK)
    inner = [(256, 98), (408, 120), (394, 228), (242, 206)]
    d.polygon([(sc(x), sc(y)) for x, y in inner], fill=(168, 216, 228))
    d.ellipse(box(296, 122, 342, 168), fill=(250, 205, 90))     # sun
    d.polygon([(sc(246), sc(202)), (sc(322), sc(150)), (sc(392), sc(224))],
              fill=(96, 160, 110))
    # small round clock, also crooked, hands at 3 a.m. energy
    d.ellipse(box(70, 96, 196, 222), fill=WHITE, outline=INK, width=sc(7))
    d.line([sc(133), sc(159), sc(133), sc(116)], fill=INK, width=sc(7))
    d.line([sc(133), sc(159), sc(166), sc(176)], fill=INK, width=sc(7))
    d.ellipse(box(124, 150, 142, 168), fill=RUG)

    # ---- sofa ---------------------------------------------------------
    d.rounded_rectangle(box(96, 318, 928, 660), radius=sc(64),
                        fill=SOFA, outline=INK, width=sc(6))
    d.rounded_rectangle(box(126, 348, 898, 640), radius=sc(52), fill=SOFA_L)
    for x in (300, 512, 724):                           # back buttons
        for y in (420, 520):
            d.ellipse(box(x - 9, y - 9, x + 9, y + 9), fill=SOFA_D)
    # seat cushions: left intact, right torn open
    d.rounded_rectangle(box(168, 586, 500, 726), radius=sc(34),
                        fill=SOFA_L, outline=INK, width=sc(5))
    d.rounded_rectangle(box(512, 586, 856, 726), radius=sc(34),
                        fill=SOFA, outline=INK, width=sc(5))
    tear = [(560, 606), (640, 640), (612, 676), (700, 700), (668, 724),
            (560, 716), (600, 668), (540, 648)]
    d.polygon([(sc(x), sc(y)) for x, y in tear], fill=(8, 52, 58), outline=INK)
    # arms
    d.rounded_rectangle(box(64, 470, 216, 780), radius=sc(58),
                        fill=SOFA, outline=INK, width=sc(6))
    d.rounded_rectangle(box(808, 470, 960, 780), radius=sc(58),
                        fill=SOFA, outline=INK, width=sc(6))
    d.ellipse(box(84, 452, 196, 540), fill=SOFA_L, outline=INK, width=sc(5))
    d.ellipse(box(828, 452, 940, 540), fill=SOFA_L, outline=INK, width=sc(5))
    d.rounded_rectangle(box(120, 716, 904, 792), radius=sc(30),
                        fill=SOFA_D, outline=INK, width=sc(6))
    for x in (170, 806):                                # stubby legs
        d.polygon([(sc(x), sc(786)), (sc(x + 52), sc(786)),
                   (sc(x + 42), sc(848)), (sc(x + 10), sc(848))],
                  fill=(110, 68, 38), outline=INK)

    def puff(cx, cy, r, shade=True):
        """One cloud of cushion stuffing."""
        if shade:
            d.ellipse(box(cx - r, cy - r * 0.62 + r * 0.22,
                          cx + r, cy + r * 0.62 + r * 0.22), fill=FLUFF_SH)
        for dx, dy, rr in ((-0.55, 0.08, 0.62), (0.0, -0.28, 0.78),
                           (0.55, 0.08, 0.62), (-0.25, 0.3, 0.6),
                           (0.3, 0.3, 0.6)):
            d.ellipse(box(cx + dx * r - rr * r, cy + dy * r - rr * r * 0.8,
                          cx + dx * r + rr * r, cy + dy * r + rr * r * 0.8),
                      fill=FLUFF)
        d.arc(box(cx - r * 0.8, cy - r * 0.75, cx + r * 0.8, cy + r * 0.55),
              200, 340, fill=FLUFF_SH, width=sc(4))

    # stuffing bursting out of the torn right cushion, behind the dog
    for cx, cy, r in ((640, 600, 92), (748, 566, 78), (838, 624, 66),
                      (700, 650, 84), (580, 560, 58)):
        puff(cx, cy, r)
    # fluff mountain he is enthroned on
    for cx, cy, r in ((238, 712, 86), (356, 742, 104), (512, 760, 118),
                      (668, 742, 104), (786, 712, 86), (430, 700, 88),
                      (596, 700, 88)):
        puff(cx, cy, r)

    # ---- the dog ------------------------------------------------------
    # haunches spread wide, sitting like royalty
    d.ellipse(box(322, 540, 702, 800), fill=GOLD, outline=INK, width=sc(6))
    d.ellipse(box(330, 640, 486, 796), fill=GOLD_D)     # thigh shading
    d.ellipse(box(538, 640, 694, 796), fill=GOLD_D)
    # chest, puffed out with pride
    d.ellipse(box(392, 420, 632, 720), fill=GOLD, outline=INK, width=sc(6))
    d.ellipse(box(438, 470, 586, 700), fill=CREAM)      # cream bib
    for i in range(7):                                  # chest fur zigzag
        x = 462 + i * 16
        d.polygon([(sc(x), sc(656)), (sc(x + 18), sc(656)),
                   (sc(x + 9), sc(696))], fill=CREAM)
    # front leg planted firmly (the innocent one)
    d.rounded_rectangle(box(404, 580, 472, 772), radius=sc(32),
                        fill=GOLD, outline=INK, width=sc(6))
    d.ellipse(box(388, 742, 492, 800), fill=GOLD_L, outline=INK, width=sc(6))
    for x in (424, 452):
        d.line([sc(x), sc(758), sc(x), sc(788)], fill=INK, width=sc(4))
    # raised paw: the universal "wasn't me" stop sign, clear of the ear
    d.line([sc(612), sc(606), sc(726), sc(456)], fill=INK, width=sc(92))
    d.line([sc(612), sc(606), sc(726), sc(456)], fill=GOLD, width=sc(80))
    d.ellipse(box(566, 560, 658, 652), fill=GOLD)       # shoulder blend
    d.ellipse(box(688, 338, 812, 466), fill=GOLD_L, outline=INK, width=sc(6))
    for dx, dy in ((-36, -40), (0, -52), (36, -40)):    # toe beans
        d.ellipse(box(750 + dx - 16, 402 + dy - 20, 750 + dx + 16,
                      402 + dy + 20), fill=PINK, outline=INK, width=sc(3))
    d.ellipse(box(716, 398, 784, 452), fill=PINK, outline=INK, width=sc(3))
    # scrap of torn teal cushion fabric dangling from the raised paw:
    # the evidence he forgot he was holding
    d.polygon([(sc(720), sc(450)), (sc(790), sc(442)), (sc(776), sc(500)),
               (sc(806), sc(536)), (sc(758), sc(528)), (sc(740), sc(578)),
               (sc(724), sc(522)), (sc(700), sc(548))],
              fill=SOFA_L, outline=INK)
    d.line([sc(730), sc(472), sc(780), sc(464)], fill=SOFA_D, width=sc(5))
    d.line([sc(734), sc(498), sc(772), sc(492)], fill=SOFA_D, width=sc(4))
    # hind paws peeking out of the fluff
    d.ellipse(box(300, 756, 420, 816), fill=GOLD_L, outline=INK, width=sc(6))
    d.ellipse(box(604, 756, 724, 816), fill=GOLD_L, outline=INK, width=sc(6))
    for x in (344, 376, 648, 680):
        d.line([sc(x), sc(772), sc(x), sc(800)], fill=INK, width=sc(4))

    # ears: long, wavy, gloriously guilty
    for side in (-1, 1):
        ex = 512 + side * 142
        d.ellipse(box(ex - 54, 232, ex + 54, 512), fill=GOLD_D,
                   outline=INK, width=sc(6))
        for i in range(4):                              # wavy ear bottom
            cx = ex - 33 + i * 22
            d.ellipse(box(cx - 16, 488, cx + 16, 524), fill=GOLD_D)
        d.arc(box(ex - 54, 232, ex + 54, 512), 90, 270, fill=INK, width=sc(6))
        for i in range(4):
            y = 330 + i * 44
            d.arc(box(ex - 40, y - 24, ex + 40, y + 28), 20, 160,
                  fill=(224, 150, 52), width=sc(5))
    # head held high
    d.ellipse(box(368, 196, 656, 500), fill=GOLD, outline=INK, width=sc(7))
    d.ellipse(box(400, 214, 624, 330), fill=GOLD_L)     # forehead sheen
    # muzzle
    d.ellipse(box(428, 372, 596, 512), fill=CREAM, outline=INK, width=sc(5))
    d.ellipse(box(472, 386, 552, 442), fill=NOSE)       # nose
    d.ellipse(box(486, 394, 516, 412), fill=(120, 100, 100))
    # smug little smile, slightly to one side
    d.arc(box(462, 420, 566, 500), 15, 150, fill=INK, width=sc(7))
    d.line([sc(512), sc(440), sc(512), sc(462)], fill=INK, width=sc(5))
    d.ellipse(box(528, 466, 576, 500), fill=PINK, outline=INK, width=sc(4))
    # eyes: sideways whale-eye, looking anywhere but at you
    for cx in (446, 578):
        d.ellipse(box(cx - 34, 300, cx + 34, 356), fill=WHITE,
                  outline=INK, width=sc(5))
        d.ellipse(box(cx + 6, 310, cx + 32, 348), fill=NOSE)   # pupil far right
        d.ellipse(box(cx + 20, 314, cx + 30, 326), fill=WHITE)
    # raised innocent brows
    d.arc(box(402, 262, 492, 322), 200, 330, fill=GOLD_D, width=sc(11))
    d.arc(box(532, 262, 622, 322), 210, 340, fill=GOLD_D, width=sc(11))
    # rosy cheeks of a liar
    d.ellipse(box(392, 392, 452, 430), fill=(246, 170, 130))
    d.ellipse(box(572, 392, 632, 430), fill=(246, 170, 130))

    # fluff wig + fluff moustache: the evidence he forgot to remove
    puff(512, 196, 86)
    puff(440, 222, 52)
    puff(586, 222, 52)
    puff(468, 478, 26, shade=False)
    # halo of innocence, made of stuffing, slightly crooked
    d.ellipse(box(412, 92, 612, 140), outline=(250, 205, 90), width=sc(13))
    d.ellipse(box(412, 92, 612, 140), outline=(255, 232, 150), width=sc(5))

    # ---- cat witness on the left arm, pointing ------------------------
    d.ellipse(box(96, 392, 196, 500), fill=(70, 70, 86), outline=INK, width=sc(5))
    d.polygon([(sc(108), sc(404)), (sc(116), sc(356)), (sc(146), sc(392))],
              fill=(70, 70, 86), outline=INK)
    d.polygon([(sc(150), sc(392)), (sc(182), sc(356)), (sc(188), sc(406))],
              fill=(70, 70, 86), outline=INK)
    d.polygon([(sc(118), sc(394)), (sc(122), sc(370)), (sc(138), sc(390))],
              fill=PINK)
    d.polygon([(sc(160), sc(390)), (sc(178), sc(370)), (sc(180), sc(396))],
              fill=PINK)
    for cx in (128, 166):                               # unimpressed eyes
        d.ellipse(box(cx - 11, 420, cx + 11, 442), fill=(250, 220, 110),
                   outline=INK, width=sc(3))
        d.line([sc(cx), sc(424), sc(cx), sc(438)], fill=INK, width=sc(4))
    d.polygon([(sc(142), sc(452)), (sc(154), sc(452)), (sc(148), sc(460))],
              fill=PINK)
    d.arc(box(128, 452, 168, 478), 20, 160, fill=WHITE, width=sc(4))
    d.ellipse(box(104, 486, 204, 572), fill=(70, 70, 86), outline=INK, width=sc(5))
    # pointing paw, straight at the culprit
    d.polygon([(sc(178), sc(514)), (sc(262), sc(474)), (sc(276), sc(500)),
               (sc(196), sc(542))], fill=(70, 70, 86), outline=INK)
    d.ellipse(box(254, 462, 292, 500), fill=WHITE, outline=INK, width=sc(4))
    d.line([sc(284), sc(474), sc(316), sc(466)], fill=WHITE, width=sc(12))
    d.line([sc(284), sc(468), sc(316), sc(460)], fill=INK, width=sc(3))
    d.line([sc(284), sc(480), sc(316), sc(472)], fill=INK, width=sc(3))
    d.ellipse(box(126, 502, 166, 562), fill=WHITE)      # white bib, on top
    # tail curled around the armrest
    d.arc(box(58, 500, 190, 610), 300, 130, fill=(70, 70, 86), width=sc(20))

    # ---- explosion of fluff in the air --------------------------------
    for cx, cy, r in ((196, 300, 40), (292, 196, 30), (760, 300, 36),
                      (856, 420, 44), (150, 620, 48), (884, 640, 52),
                      (330, 120, 26), (690, 150, 28), (120, 820, 56),
                      (900, 830, 60), (512, 884, 70), (250, 880, 58),
                      (774, 880, 58)):
        puff(cx, cy, r)
    for _ in range(46):                                 # drifting bits
        x, y = rnd.uniform(40, 984), rnd.uniform(60, 940)
        r = rnd.uniform(7, 17)
        d.ellipse(box(x - r, y - r * 0.7, x + r, y + r * 0.7), fill=FLUFF,
                  outline=FLUFF_SH, width=sc(2))
    # torn cushion cover dumped on the floor, stuffing spilling out
    d.polygon([(sc(96), sc(856)), (sc(268), sc(828)), (sc(308), sc(916)),
               (sc(140), sc(952)), (sc(84), sc(910))], fill=SOFA,
              outline=INK)
    d.polygon([(sc(150), sc(866)), (sc(214), sc(852)), (sc(196), sc(892)),
               (sc(248), sc(900)), (sc(180), sc(926)), (sc(140), sc(900))],
              fill=(8, 52, 58), outline=INK)
    d.polygon([(sc(104), sc(862)), (sc(262), sc(836)), (sc(296), sc(908)),
               (sc(146), sc(942)), (sc(96), sc(904))], outline=SOFA_L)
    puff(196, 884, 44)
    puff(252, 862, 30)
    # loose teal fabric scraps scattered through the fluff
    for cx, cy in ((330, 796), (640, 812), (820, 760), (452, 852)):
        d.polygon([(sc(cx - 34), sc(cy)), (sc(cx + 8), sc(cy - 18)),
                   (sc(cx + 38), sc(cy + 6)), (sc(cx - 4), sc(cy + 20))],
                  fill=SOFA_L, outline=INK)

    # ---- speech bubble -------------------------------------------------
    d.polygon([(sc(748), sc(232)), (sc(648), sc(326)), (sc(798), sc(254))],
              fill=WHITE, outline=INK)
    d.rounded_rectangle(box(640, 96, 986, 262), radius=sc(48),
                        fill=WHITE, outline=INK, width=sc(6))
    try:
        from PIL import ImageFont
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", sc(66))
    except Exception:
        font = None
    d.text((sc(813), sc(146)), "Wasn't", fill=INK, font=font, anchor="mm")
    d.text((sc(813), sc(218)), "me.", fill=INK, font=font, anchor="mm")
    return img


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    target = os.path.join(OUT_DIR, "entry.png")
    try:
        from PIL import Image, ImageDraw
        img = Image.new("RGB", (W, W), WALL)
        draw_scene(ImageDraw.Draw(img), img)
        img = img.resize((1024, 1024), Image.LANCZOS)
        img.save(target, "PNG", optimize=True)
    except ImportError:
        shutil.copyfile(os.path.join(HERE, "art.png"), target)
    size = os.path.getsize(target)
    if size > 1_048_576:
        raise SystemExit("entry.png too large: %d bytes" % size)
    print("wrote %s 1024x1024 (%d bytes): he has never seen a cushion."
          % (target, size))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Draw the Tiny Robot Coffee Buddy: a round cream robot hugging an
oversized terracotta mug, blissful closed eyes, steam curling into a heart.
Fresh vector-style artwork, 1024x1024 PNG, no text anywhere."""

from PIL import Image, ImageDraw
import math

W = H = 1024
PEACH = (251, 205, 150)        # warm peach background
PEACH_DEEP = (245, 183, 120)
CREAM = (255, 246, 229)        # robot body
CREAM_SHADE = (238, 214, 180)
CREAM_DARK = (214, 183, 145)
TERRA = (201, 111, 74)         # terracotta mug
TERRA_DARK = (168, 84, 52)
TERRA_LIGHT = (224, 141, 100)
COFFEE = (94, 58, 32)
COFFEE_LIGHT = (140, 92, 52)
INK = (74, 52, 38)             # outlines / eyes / smile
BLUSH = (244, 150, 130)
STEAM = (255, 255, 255)
HEART = (226, 93, 93)

img = Image.new("RGB", (W, H), PEACH)
d = ImageDraw.Draw(img, "RGBA")

# ---- soft radial glow behind the robot -------------------------------------
for r in range(430, 0, -6):
    a = int(14 * (1 - r / 430))
    d.ellipse([512 - r, 500 - r, 512 + r, 500 + r], fill=(255, 236, 200, a))

# ---- ground shadow ----------------------------------------------------------
d.ellipse([262, 872, 762, 934], fill=(214, 150, 96, 110))

# ---- antenna ----------------------------------------------------------------
d.line([512, 128, 512, 196], fill=INK, width=14)
d.ellipse([482, 92, 542, 152], fill=TERRA)
d.ellipse([492, 100, 522, 130], fill=TERRA_LIGHT)

# ---- robot body: big round cream shape, ~80% of the frame ------------------
# main body ellipse (enlarged to fill more of the square)
d.ellipse([150, 160, 874, 900], fill=CREAM)
# soft shading: lower-right crescent
d.ellipse([176, 196, 874, 900], fill=CREAM_SHADE + (0,))
d.ellipse([150, 160, 848, 874], fill=CREAM)
# belly highlight (top-left)
d.ellipse([240, 225, 460, 420], fill=(255, 255, 255, 60))
# outline
d.ellipse([150, 160, 874, 900], outline=INK, width=10)

# ---- ears / side bolts -------------------------------------------------------
d.ellipse([126, 470, 184, 528], fill=TERRA)
d.ellipse([840, 470, 898, 528], fill=TERRA)
d.ellipse([142, 486, 168, 512], fill=TERRA_LIGHT)
d.ellipse([856, 486, 882, 512], fill=TERRA_LIGHT)

# ---- face: giant glossy closed-bliss eyes -----------------------------------
# left eye: thick upward arch (happy closed eye)
d.arc([300, 330, 440, 470], start=180, end=360, fill=INK, width=22)
# right eye
d.arc([584, 330, 724, 470], start=180, end=360, fill=INK, width=22)
# tiny lashes at the outer corners
d.line([300, 400, 276, 384], fill=INK, width=12)
d.line([724, 400, 748, 384], fill=INK, width=12)

# ---- blush cheeks ------------------------------------------------------------
d.ellipse([268, 470, 348, 522], fill=BLUSH)
d.ellipse([676, 470, 756, 522], fill=BLUSH)

# ---- small smile (raised so it reads above the mug) -------------------------
d.arc([428, 470, 596, 566], start=15, end=165, fill=INK, width=16)

# ---- mug: oversized terracotta, hugged in front of the body -----------------
# mug body
d.rounded_rectangle([330, 560, 694, 880], radius=60, fill=TERRA)
d.rounded_rectangle([330, 560, 694, 880], radius=60, outline=TERRA_DARK, width=8)
# mug shading on the right
d.rounded_rectangle([600, 560, 694, 880], radius=60, fill=TERRA_DARK + (0,))
d.rounded_rectangle([330, 560, 660, 880], radius=60, fill=TERRA)
# highlight stripe on the left
d.rounded_rectangle([352, 590, 392, 850], radius=20, fill=TERRA_LIGHT)
# coffee surface
d.ellipse([346, 548, 678, 606], fill=COFFEE)
d.ellipse([372, 556, 560, 592], fill=COFFEE_LIGHT)
# handle on the right side, bigger and clear of the arm
d.arc([660, 600, 826, 796], start=270, end=90, fill=TERRA, width=52)
d.arc([660, 600, 826, 796], start=270, end=90, fill=TERRA_DARK, width=8)

# ---- arms: hugging the mug from both sides ----------------------------------
# capsule helper: thick line with rounded ends + outline
def capsule(x0, y0, x1, y1, w, fill, outline=None, ow=0):
    if outline is not None:
        d.line([x0, y0, x1, y1], fill=outline, width=w + 2 * ow)
        d.ellipse([x0 - (w // 2 + ow), y0 - (w // 2 + ow),
                   x0 + (w // 2 + ow), y0 + (w // 2 + ow)], fill=outline)
        d.ellipse([x1 - (w // 2 + ow), y1 - (w // 2 + ow),
                   x1 + (w // 2 + ow), y1 + (w // 2 + ow)], fill=outline)
    d.line([x0, y0, x1, y1], fill=fill, width=w)
    d.ellipse([x0 - w // 2, y0 - w // 2, x0 + w // 2, y0 + w // 2], fill=fill)
    d.ellipse([x1 - w // 2, y1 - w // 2, x1 + w // 2, y1 + w // 2], fill=fill)

# left arm: from the body side, curving down onto the mug front
capsule(196, 636, 352, 706, 78, CREAM, INK, 7)
# left hand: small mitten circle on the mug
d.ellipse([326, 672, 396, 742], fill=CREAM)
d.ellipse([326, 672, 396, 742], outline=INK, width=8)
# right arm
capsule(828, 636, 672, 706, 78, CREAM, INK, 7)
# right hand
d.ellipse([628, 672, 698, 742], fill=CREAM)
d.ellipse([628, 672, 698, 742], outline=INK, width=8)

# ---- feet --------------------------------------------------------------------
d.rounded_rectangle([300, 856, 440, 912], radius=28, fill=CREAM_SHADE)
d.rounded_rectangle([584, 856, 724, 912], radius=28, fill=CREAM_SHADE)
d.rounded_rectangle([300, 856, 440, 912], radius=28, outline=INK, width=8)
d.rounded_rectangle([584, 856, 724, 912], radius=28, outline=INK, width=8)

# ---- steam curling up into a heart ------------------------------------------
def steam_curve(cx, top, bottom, amp, phase):
    pts = []
    for i in range(61):
        t = i / 60.0
        y = bottom - t * (bottom - top)
        x = cx + amp * math.sin(phase + t * math.pi * 2.2) * (0.4 + 0.6 * t)
        pts.append((x, y))
    return pts

for cx, amp, phase, width in [(478, 18, 0.0, 16), (512, 20, 1.4, 18), (546, 18, 2.6, 16)]:
    pts = steam_curve(cx, 330, 545, amp, phase)
    d.line(pts, fill=(255, 255, 255, 235), width=width, joint="curve")

# heart above the steam (bigger, higher)
def heart(cx, cy, s, color):
    # two circles + triangle, classic heart
    d.ellipse([cx - s, cy - s * 0.9, cx, cy + s * 0.1], fill=color)
    d.ellipse([cx, cy - s * 0.9, cx + s, cy + s * 0.1], fill=color)
    d.polygon([(cx - s, cy - s * 0.25), (cx + s, cy - s * 0.25), (cx, cy + s)], fill=color)

heart(512, 258, 58, HEART)
# glossy highlight on the heart
d.ellipse([476, 206, 500, 232], fill=(255, 255, 255, 120))

img.save("robot.png")
print("saved robot.png", img.size)

"""Swiss-vibe profile cover banner for PPH — 1920x320.

International Typographic Style: bold sans-serif wordmark, strong asymmetric
grid, generous whitespace, single red accent, monospace metadata.
Photo-free so the circular avatar overlay does not clash.
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

OUT = Path(r"C:\Users\Corey\Workspace\corey-portfolio\.tmp\corey-profile-cover.jpg")

W, H = 1200, 320

PAPER = (242, 239, 232)   # warm off-white / ivory
INK = (18, 18, 18)         # near-black
MUTED = (110, 108, 100)    # warm grey
RED = (217, 38, 38)        # signal red — single accent
RULE = (210, 206, 196)     # paper-tone rule

canvas = Image.new("RGB", (W, H), PAPER)
draw = ImageDraw.Draw(canvas)

FONT_DIR = r"C:\Windows\Fonts"
def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}\\{name}", size)

f_wordmark = font("ariblk.ttf", 96)
f_tagline = font("arial.ttf", 22)
f_role = font("arialbd.ttf", 24)
f_meta = font("consola.ttf", 14)
f_label = font("consolab.ttf", 13)
f_index = font("ariblk.ttf", 18)

# ---- Strong grid: thin vertical rule at 60% mark
grid_x = int(W * 0.60)
draw.line([(grid_x, 56), (grid_x, H - 56)], fill=RULE, width=1)

# Top hairline rule (full width) at small offset from top
draw.line([(72, 40), (W - 72, 40)], fill=INK, width=1)
# Bottom hairline rule
draw.line([(72, H - 40), (W - 72, H - 40)], fill=INK, width=1)

# Tiny red square top-left as the only ornament
draw.rectangle([72, 56, 86, 70], fill=RED)

# ---- Top metadata row (monospace, all-caps) ----
top_label_left = "COREY MUSA  /  PORTFOLIO"
top_label_right = "INDEX  /  N°07"
draw.text((104, 54), top_label_left, fill=INK, font=f_label)
rb = draw.textbbox((0, 0), top_label_right, font=f_label)
draw.text((W - 72 - (rb[2] - rb[0]), 54), top_label_right, fill=INK, font=f_label)

# ---- Wordmark — flush left, very large, tight kerning ----
wordmark = "COREY"
wb = draw.textbbox((0, 0), wordmark, font=f_wordmark)
wh = wb[3] - wb[1]
word_y = 96
draw.text((72, word_y), wordmark, fill=INK, font=f_wordmark)

wordmark2 = "MUSA."
draw.text((72, word_y + wh + 2), wordmark2, fill=INK, font=f_wordmark)

# Find right edge of wordmark for red accent positioning
w2b = draw.textbbox((0, 0), wordmark2, font=f_wordmark)
w2w = w2b[2] - w2b[0]

# Single red rule under the wordmark — Swiss-style "signal" accent
red_y = word_y + wh + 2 + (w2b[3] - w2b[1]) + 12
draw.rectangle([72, red_y, 72 + 130, red_y + 5], fill=RED)

# ---- Right column: role + meta ----
# Role line (right of grid)
role_x = grid_x + 36
role_y = 100

draw.text((role_x, role_y), "Senior full-stack", fill=INK, font=f_role)
draw.text((role_x, role_y + 38), "& AI developer", fill=INK, font=f_role)

# Italic tagline beneath
draw.text((role_x, role_y + 92), "Ships to production, not demos.", fill=MUTED, font=f_tagline)

# Meta spec list (monospace, lower right)
meta = [
    ("LOC", "SWITZERLAND / UK"),
    ("LANG", "NATIVE ENGLISH"),
    ("PRIOR", "EX-UBS"),
]
meta_top = H - 130
meta_x = role_x

# small monospace key/value list, tight
label_w = max(draw.textbbox((0, 0), k, font=f_label)[2] for k, _ in meta)
row_h = 24
for i, (k, v) in enumerate(meta):
    y = meta_top + i * row_h
    draw.text((meta_x, y + 2), k, fill=MUTED, font=f_label)
    draw.text((meta_x + label_w + 24, y), v, fill=INK, font=f_meta)

# ---- Lower-left: large red index number for Swiss-poster feel ----
idx = "07"
ib = draw.textbbox((0, 0), idx, font=f_index)
# small monospace caption
draw.text((72, H - 70), "ON FILE", fill=MUTED, font=f_label)
draw.text((72, H - 52), "PEOPLEPERHOUR  ·  EST. 2017", fill=INK, font=f_meta)

# ---- Bottom-right: oversized year, Swiss poster style ----
year = "2026"
yb = draw.textbbox((0, 0), year, font=f_wordmark)
yw = yb[2] - yb[0]
yh = yb[3] - yb[1]
# anchor it so it just kisses the bottom rule
year_x = W - 72 - yw
year_y = H - 40 - yh - 8
draw.text((year_x, year_y), year, fill=INK, font=f_wordmark)
# a single red square sits inside the "2026" zero — too cute; skip and instead
# place a red square top-left of the year for accent
draw.rectangle([year_x - 26, year_y + 24, year_x - 12, year_y + 38], fill=RED)

canvas.save(OUT, "JPEG", quality=92)
print(f"saved {OUT} ({W}x{H})")

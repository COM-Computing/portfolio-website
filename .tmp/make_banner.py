"""Compose a 1200x800 premium-dev banner for PeoplePerHour offers."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from pathlib import Path

SRC = Path(r"C:\Users\Corey\Downloads\1675177676132 (2).jpg")
OUT = Path(r"C:\Users\Corey\Workspace\corey-portfolio\.tmp\corey-banner.jpg")

W, H = 1200, 800
BG = (15, 18, 24)
INK = (236, 232, 220)
MUTED = (158, 150, 132)
BRASS = (199, 162, 92)
EMBER = (199, 70, 27)
RULE = (50, 46, 38)

canvas = Image.new("RGB", (W, H), BG)
draw = ImageDraw.Draw(canvas)

for y in range(H):
    t = y / H
    r = int(15 + 8 * t)
    g = int(18 + 6 * t)
    b = int(24 + 4 * t)
    draw.line([(0, y), (W, y)], fill=(r, g, b))

photo = Image.open(SRC).convert("RGB")
ph_w, ph_h = photo.size
target_h = 620
target_w = int(ph_w * target_h / ph_h)
photo = photo.resize((target_w, target_h), Image.LANCZOS)

frame_w, frame_h = 460, 620
left_pad = 80
top_pad = 90

# crop photo center to frame
left = max(0, (target_w - frame_w) // 2)
photo = photo.crop((left, 0, left + frame_w, frame_h))

shadow = Image.new("RGBA", (frame_w + 40, frame_h + 40), (0, 0, 0, 0))
sdraw = ImageDraw.Draw(shadow)
sdraw.rectangle([20, 20, frame_w + 20, frame_h + 20], fill=(0, 0, 0, 140))
shadow = shadow.filter(ImageFilter.GaussianBlur(14))
canvas.paste(shadow, (left_pad - 20, top_pad - 20), shadow)

canvas.paste(photo, (left_pad, top_pad))

border = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bdraw = ImageDraw.Draw(border)
bdraw.rectangle(
    [left_pad - 4, top_pad - 4, left_pad + frame_w + 3, top_pad + frame_h + 3],
    outline=BRASS + (255,),
    width=2,
)
canvas.paste(border, (0, 0), border)

FONT_DIR = r"C:\Windows\Fonts"
def font(name, size):
    return ImageFont.truetype(f"{FONT_DIR}\\{name}", size)

f_name = font("georgiab.ttf", 92)
f_role = font("georgiai.ttf", 38)
f_rule = font("consola.ttf", 18)
f_tag = font("consolab.ttf", 22)
f_meta = font("consola.ttf", 20)

text_x = left_pad + frame_w + 70
y = 130

mono_label = "PORTFOLIO · PEOPLEPERHOUR"
draw.text((text_x, y), mono_label, fill=BRASS, font=f_rule)
y += 38

name = "Corey Musa"
draw.text((text_x, y), name, fill=INK, font=f_name)
y += 110

draw.line([(text_x, y), (text_x + 380, y)], fill=BRASS, width=2)
y += 24

role = "Premium full-stack developer"
draw.text((text_x, y), role, fill=INK, font=f_role)
y += 60

meta_lines = [
    "Switzerland + UK · native English",
    "Ships to production, not demos",
    "No outsourcing · code is yours",
]
for line in meta_lines:
    draw.text((text_x, y), "›  " + line, fill=MUTED, font=f_meta)
    y += 32

y += 30
tags = ["Claude AI", "Next.js", "Angular", "Stripe", "SaaS"]
tx = text_x
ty = y
pad_x, pad_y = 14, 8
gap = 10
for i, t in enumerate(tags):
    bbox = draw.textbbox((0, 0), t, font=f_tag)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    box = [tx, ty, tx + tw + pad_x * 2, ty + th + pad_y * 2 + 4]
    if box[2] > W - 60:
        tx = text_x
        ty += th + pad_y * 2 + 18
        box = [tx, ty, tx + tw + pad_x * 2, ty + th + pad_y * 2 + 4]
    draw.rectangle(box, outline=BRASS, width=1)
    draw.text((tx + pad_x, ty + pad_y - 2), t, fill=INK, font=f_tag)
    tx = box[2] + gap

draw.rectangle([0, H - 6, W, H], fill=EMBER)
f_premium = font("segoeuib.ttf", 18)
draw.text((W - 195, H - 38), "PREMIUM  TIER", fill=INK, font=f_premium)

canvas.save(OUT, "JPEG", quality=92)
print(f"saved {OUT}")

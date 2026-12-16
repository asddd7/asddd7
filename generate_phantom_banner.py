from math import sin, pi
from PIL import Image, ImageDraw, ImageFont


WIDTH, HEIGHT = 1200, 360
FRAMES = 24
DURATION = 80
OUT = "phantom-banner.gif"

FONT_BOLD = "C:/Windows/Fonts/arialbd.ttf"
FONT_REGULAR = "C:/Windows/Fonts/arial.ttf"
font_title = ImageFont.truetype(FONT_BOLD, 104)
font_label = ImageFont.truetype(FONT_BOLD, 15)
font_small = ImageFont.truetype(FONT_BOLD, 12)


frames = []
for frame in range(FRAMES):
    image = Image.new("RGB", (WIDTH, HEIGHT), "#101114")
    draw = ImageDraw.Draw(image)
    phase = 2 * pi * frame / FRAMES
    glow = int(26 + (sin(phase) + 1) * 12)

    # Restrained geometric framing and a subtle animated accent.
    draw.rectangle((0, 0, 18, HEIGHT), fill="#e5092b")
    draw.polygon([(830, 0), (1200, 0), (1200, HEIGHT), (1010, HEIGHT)], fill="#17191e")
    draw.polygon([(1080, 0), (1200, 0), (1200, HEIGHT), (1160, HEIGHT)], fill="#260e16")
    draw.line((78, 45, 78, 315), fill="#34363b", width=1)
    draw.line((112, 276, 720, 276), fill="#34363b", width=1)
    draw.rectangle((112, 275, 112 + glow, 278), fill="#e5092b")

    # Fine diagonal accent on the right, kept clear of all text.
    draw.polygon([(958, 0), (975, 0), (842, 210), (825, 210)], fill="#e5092b")
    draw.polygon([(1000, 0), (1005, 0), (872, 210), (867, 210)], fill="#46484e")
    draw.ellipse((1024, 142, 1094, 212), outline="#4a171f", width=2)
    draw.ellipse((1044, 162, 1074, 192), outline="#e5092b", width=2)

    draw.text((112, 68), "SOFTWARE DEVELOPER  /  INDONESIA", font=font_small, fill="#a9abb1")
    draw.text((105, 91), "ASDDD7", font=font_title, fill="#f5f5f2", stroke_width=1, stroke_fill="#f5f5f2")
    draw.text((116, 218), "BUILDING WEB APPS & AUTOMATIONS", font=font_label, fill="#d7d8dc")
    draw.text((116, 300), "LARAVEL   ·   PHP   ·   PYTHON", font=font_small, fill="#a9abb1")

    frames.append(image)

palette = frames[0].quantize(colors=64, method=Image.MEDIANCUT, dither=Image.NONE)
indexed_frames = [frame.quantize(palette=palette, dither=Image.NONE) for frame in frames]
indexed_frames[0].save(
    OUT,
    save_all=True,
    append_images=indexed_frames[1:],
    duration=DURATION,
    loop=0,
    optimize=True,
)
print(f"Created {OUT} ({len(frames)} frames)")

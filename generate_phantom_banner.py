from math import sin, pi
from PIL import Image, ImageDraw, ImageFont


WIDTH, HEIGHT = 1200, 360
FRAMES = 24
DURATION = 70
OUT = "phantom-banner.gif"

font_bold = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 104)
font_label = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 17)
font_small = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 13)
font_tiny = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 11)


def draw_star(draw, cx, cy, outer, inner, fill):
    points = []
    for i in range(10):
        angle = -pi / 2 + i * pi / 5
        radius = outer if i % 2 == 0 else inner
        points.append((cx + radius * __import__("math").cos(angle), cy + radius * __import__("math").sin(angle)))
    draw.polygon(points, fill=fill, outline="white", width=2)


frames = []
for frame in range(FRAMES):
    image = Image.new("RGB", (WIDTH, HEIGHT), "#101014")
    d = ImageDraw.Draw(image)
    phase = 2 * pi * frame / FRAMES
    pulse = (sin(phase) + 1) / 2

    d.polygon([(0, 0), (390, 0), (180, HEIGHT), (0, HEIGHT)], fill="#df1027")
    d.polygon([(0, 0), (82, 0), (0, 150)], fill="#f12a3c")
    d.polygon([(890, 0), (WIDTH, 0), (WIDTH, HEIGHT), (730, HEIGHT)], fill="#19191e")
    d.polygon([(1060, 0), (WIDTH, 0), (WIDTH, HEIGHT), (900, HEIGHT)], fill="#c80b22")

    # Subtle animated halftone field.
    offset = int(frame * 2)
    for y in range(48, 290, 12):
        for x in range(506 + (offset % 12), 1030, 12):
            d.ellipse((x, y, x + 3, y + 3), fill="#39343a")

    d.polygon([(0, 287), (WIDTH, 30), (WIDTH, 73), (0, 330)], fill="#f5f0e8")
    d.polygon([(0, 318), (WIDTH, 61), (WIDTH, 73), (0, 350)], fill="#f20d2c")

    # Gliding red accent slash brings a small motion beat to the banner.
    slash_x = int(-250 + (frame / (FRAMES - 1)) * 1750)
    d.polygon([(slash_x, 0), (slash_x + 34, 0), (slash_x - 110, 250), (slash_x - 144, 250)], fill="#ff394c")

    # Shadow and title.
    d.text((286, 69), "asddd7", font=font_bold, fill="#050507", stroke_width=1)
    d.text((296, 61), "asddd7", font=font_bold, fill="#ffffff", stroke_width=1)
    d.line((310, 193, 770, 193), fill="#ed102d", width=7)
    d.text((314, 268), "PHANTOM THIEF / DEVELOPER", font=font_label, fill="#ffffff", stroke_width=0)

    d.text((48, 34), "PHANTOM FILE / 001", font=font_small, fill="#ffffff")
    d.text((48, 58), "CODENAME: @ASDDD7", font=font_tiny, fill="#dedade")
    d.text((905, 267), "LARAVEL / PHP / BUILD", font=font_tiny, fill="#ffffff")
    d.line((271, 250, 395, 250), fill="#ffffff", width=3)
    d.line((271, 261, 343, 261), fill="#a6a3a6", width=2)

    # Pulsing star and a quick glint.
    radius = int(24 + pulse * 4)
    draw_star(d, 855, 120, radius, radius * 0.46, "#ed102d")
    glint_alpha = int(90 + pulse * 165)
    glint = (255, glint_alpha, glint_alpha)
    d.line((842, 106, 868, 134), fill=glint, width=2)
    d.line((868, 106, 842, 134), fill=glint, width=2)

    frames.append(image)

frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=DURATION, loop=0, optimize=True)
print(f"Created {OUT} ({len(frames)} frames)")

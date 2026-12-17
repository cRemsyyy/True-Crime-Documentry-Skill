from PIL import Image, ImageDraw, ImageFont
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs", "images")
os.makedirs(OUT, exist_ok=True)
FONT = os.path.join(ROOT, "entire-history-studio", "assets", "fonts", "Inter-SemiBold.otf")
BOLD = os.path.join(ROOT, "entire-history-studio", "assets", "fonts", "Inter-ExtraBold.otf")
HAND = os.path.join(ROOT, "entire-history-studio", "assets", "fonts", "PatrickHand-Regular.ttf")

f24 = ImageFont.truetype(FONT, 24)
f30 = ImageFont.truetype(FONT, 30)
f42 = ImageFont.truetype(BOLD, 42)
f64 = ImageFont.truetype(BOLD, 64)
fh = ImageFont.truetype(HAND, 30)

INK = "#221626"
CREAM = "#FFF4DC"
ACCENT = "#E2B33C"
BLUE = "#4FD8FF"
PINK = "#F2A6B3"


def pipeline():
    W, H = 1600, 620
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    d.text((60, 34), "HOW THE SKILL WORKS", font=f64, fill=INK)
    d.text((62, 112), "One topic in. One upload pack out.", font=f30, fill="#6B5B4E")
    steps = [
        ("1", "TOPIC", "Pick a case\nor person"),
        ("2", "RESEARCH", "sources.md\nwith every fact"),
        ("3", "SCRIPT", "Cold open,\nchapters, hook"),
        ("4", "VOICE", "Free narrator\nor your MP3"),
        ("5", "ART", "Toon + real\nphotos + maps"),
        ("6", "RENDER", "MP4, mixed\nat -14 LUFS"),
        ("7", "UPLOAD", "Titles, tags,\nShort script"),
    ]
    n = len(steps)
    x0, y0, bw, bh, gap = 60, 210, 190, 240, 22
    for i, (num, title, body) in enumerate(steps):
        x = x0 + i * (bw + gap)
        y = y0 + (i % 2) * 22
        fill = "#FFFFFF" if i % 2 == 0 else "#F7E7C8"
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=18, fill=fill, outline=INK, width=5)
        d.ellipse((x + 14, y + 14, x + 56, y + 56), fill=ACCENT, outline=INK, width=4)
        d.text((x + 27, y + 20), num, font=f24, fill=INK)
        d.text((x + 18, y + 74), title, font=f30, fill=INK)
        for j, line in enumerate(body.split("\n")):
            d.text((x + 18, y + 128 + j * 30), line, font=f24, fill="#6B5B4E")
        if i < n - 1:
            d.line((x + bw + 4, y + bh / 2, x + bw + gap - 4, y + bh / 2), fill=INK, width=5)
            d.polygon([(x + bw + gap - 4, y + bh / 2), (x + bw + gap - 16, y + bh / 2 - 9), (x + bw + gap - 16, y + bh / 2 + 9)], fill=INK)
    d.text((62, 520), "The agent does steps 1-7. You only approve the preview.", font=fh, fill=INK)
    im.save(os.path.join(OUT, "pipeline.png"))


def layers():
    W, H = 1600, 760
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    d.text((60, 34), "WHAT APPEARS ON SCREEN", font=f64, fill=INK)
    d.text((62, 112), "Three layers take turns. A new picture lands every 3-4 seconds.", font=f30, fill="#6B5B4E")
    cards = [
        ("CARTOON SCENES", "Big-eyed characters act out\nthe story with speech bubbles.\nA recurring guide reacts.", "#F7D9C4", "toon.py"),
        ("SATELLITE MAP", "Real NASA Earth. The place\nis filled red. Routes glow.\nUsed every time a place is named.", "#D8ECF5", "satmap.py"),
        ("REAL IMAGES", "Public-domain paintings and\nphotos in a wobbly frame.\nFaces circled, credits shown.", "#EFE1C9", "photo_card()"),
        ("SOUND", "Free offline narrator.\nGenerated score. Hits, drums,\nand drops under the cold open.", "#E4DCF0", "audio.py"),
    ]
    for i, (title, body, color, tag) in enumerate(cards):
        x = 60 + (i % 2) * 760
        y = 190 + (i // 2) * 270
        d.rounded_rectangle((x, y, x + 720, y + 240), radius=20, fill=color, outline=INK, width=5)
        d.text((x + 28, y + 24), title, font=f42, fill=INK)
        for j, line in enumerate(body.split("\n")):
            d.text((x + 28, y + 88 + j * 32), line, font=f24, fill="#40363A")
        d.rounded_rectangle((x + 520, y + 192, x + 692, y + 228), radius=12, fill=INK)
        tw = d.textlength(tag, font=f24)
        d.text((x + 606 - tw / 2, y + 197), tag, font=f24, fill=CREAM)
    im.save(os.path.join(OUT, "layers.png"))


pipeline()
layers()
print("images done")

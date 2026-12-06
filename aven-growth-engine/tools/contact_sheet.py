"""Crée videos/contact-sheet.png : une image par Reel généré.

Usage : python tools/contact_sheet.py
"""
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
VIDEOS = ROOT / "videos"
TMP = ROOT / "data" / "_contact_frames"
TMP.mkdir(parents=True, exist_ok=True)

files = sorted(VIDEOS.glob("*.mp4"))
if not files:
    raise SystemExit("Aucune vidéo dans videos/")

TW, TH = 216, 384
COLS = 7
rows = (len(files) + COLS - 1) // COLS
pad = 30
label = 34
sheet = Image.new("RGB", (COLS * (TW + pad) + pad, rows * (TH + pad + label) + pad), (12, 14, 20))
d = ImageDraw.Draw(sheet)
font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 22)

for i, f in enumerate(files):
    frame = TMP / f"{f.stem}.png"
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "1",
                    "-i", str(f), "-frames:v", "1", str(frame)], check=True)
    im = Image.open(frame).convert("RGB").resize((TW, TH))
    col, row = i % COLS, i // COLS
    x = pad + col * (TW + pad)
    y = pad + row * (TH + pad + label)
    sheet.paste(im, (x, y))
    d.text((x, y + TH + 6), f.stem.upper(), font=font, fill=(224, 196, 140))
    d.rectangle([x, y, x + TW - 1, y + TH - 1], outline=(70, 60, 45), width=2)

out = VIDEOS / "contact-sheet.png"
sheet.save(out)
for p in TMP.glob("*.png"):
    p.unlink()
try:
    TMP.rmdir()
except OSError:
    pass
print(f"{len(files)} miniatures -> {out}")

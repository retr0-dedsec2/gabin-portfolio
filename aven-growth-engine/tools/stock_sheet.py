"""Contact-sheet des clips Coverr téléchargés dans videos/_stock."""
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
STOCK = ROOT / "videos" / "_stock"
OUT = ROOT / "videos" / "stock-sheet.png"
TMP = ROOT / "data" / "_stock_frames"
TMP.mkdir(parents=True, exist_ok=True)

files = sorted(STOCK.glob("*.mp4"))
TW, TH = 320, 180
COLS = 2
font = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 20)
small = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 16)
rows = len(files) * 2
sheet = Image.new("RGB", (COLS * TW + 30, rows * (TH + 28) + 30), (12, 14, 20))
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    for j, t in enumerate((2, 8)):
        frame = TMP / f"{f.stem}-{t}.png"
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", str(t),
                        "-i", str(f), "-frames:v", "1", str(frame)], check=True)
        im = Image.open(frame).convert("RGB").resize((TW, TH))
        x = 10 + j * (TW + 10)
        y = 10 + (i * 2 + j // 2) * (TH + 28)  # placeholder, replaced below
    # deux images côte à côte sur une ligne
    for j, t in enumerate((2, 8)):
        frame = TMP / f"{f.stem}-{t}.png"
        im = Image.open(frame).convert("RGB").resize((TW, TH))
        x = 10 + j * (TW + 10)
        y = 10 + i * (TH + 28)
        sheet.paste(im, (x, y))
        d.rectangle([x, y, x + TW - 1, y + TH - 1], outline=(70, 60, 45), width=2)
        d.text((x, y + TH + 3), f"{f.stem.replace('coverr-', '')}  t={t}s", font=small, fill=(224, 196, 140))
sheet.save(OUT)
for p in TMP.glob("*.png"):
    p.unlink()
TMP.rmdir()
print(f"{len(files)} clips -> {OUT}")

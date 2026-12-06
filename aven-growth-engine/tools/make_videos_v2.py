#!/usr/bin/env python3
"""Montage « algo » des Reels à partir de vraies séquences libres de droits.

Différence avec make_videos.py : plans réels (Coverr, licence commerciale gratuite),
cadrage vertical 9:16, coupes rapides, accroche dans la première seconde,
sous-titres du plan.json en gros caractères et étalonnage cinéma.

Sortie : videos/v2/<id>.mp4  (les anciens MP4 ne sont pas écrasés).

Usage :
    python tools/make_videos_v2.py --ids d1r1 d1r2 d1r3
    python tools/make_videos_v2.py --all
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "plan.json"
STOCK = ROOT / "videos" / "_stock"
ASSETS = ROOT / "data" / "_v2_assets"
OUT = ROOT / "videos" / "v2"

OW, OH = 1080, 1920
FPS = 30
SERIF = "C:/Windows/Fonts/georgiab.ttf"
SANS = "C:/Windows/Fonts/segoeuib.ttf"
UI = "C:/Windows/Fonts/segoeui.ttf"
GOLD = (214, 175, 110, 255)
IVORY = (250, 245, 234, 255)

# Prototype : deux plans par Reel, choisis pour le rendu et le rythme.
PROTOTYPE = {
    "d1r1": ["coverr-rear-view-of-a-porsche-gt3-3421", "coverr-car-in-the-rain-outside-6155"],
    "d1r2": ["coverr-yacht-sailing-on-the-sea-3280", "coverr-young-man-typing-on-a-laptop-1550"],
    "d1r3": ["coverr-driving-past-a-building-at-night-9184", "coverr-rear-view-of-a-porsche-gt3-3421"],
}

# Bibliothèque élargie (à utiliser pour --all).
LIBRARY = {
    "car": ["coverr-rear-view-of-a-porsche-gt3-3421", "coverr-car-in-the-rain-outside-6155"],
    "yacht": ["coverr-yacht-sailing-on-the-sea-3280", "coverr-yachts-docked-at-the-harbor-369"],
    "laptop": ["coverr-typing-on-a-laptop-keyboard-8013", "coverr-young-man-typing-on-a-laptop-1550"],
    "night": ["coverr-driving-past-a-building-at-night-9184"],
    "rooftop": ["coverr-girl-sitting-on-the-roof-8700"],
    "city": ["coverr-city-buildings-on-a-rainy-day-1854"],
}


def pick_pair(reel: dict):
    if reel["id"] in PROTOTYPE:
        return PROTOTYPE[reel["id"]]
    t = (reel["video"] + " " + reel["title"]).lower()
    if "compilation" in t or "meilleurs" in t:
        return [LIBRARY["car"][0], LIBRARY["yacht"][0]]
    if "contraste" in t or "split" in t:
        return [LIBRARY["car"][0], LIBRARY["laptop"][0]]
    if "lamborghini" in t or "ferrari" in t or "porsche" in t:
        return LIBRARY["car"]
    if "yacht" in t:
        return LIBRARY["yacht"]
    if "nuit" in t or "casino" in t or "lumières" in t:
        return LIBRARY["night"] + LIBRARY["yacht"][:1]
    if "clavier" in t or "code" in t or "saas" in t or "messages" in t or "bureaux" in t:
        return LIBRARY["laptop"]
    if "morning" in t or "routine" in t:
        return LIBRARY["laptop"][::-1]
    if "rooftop" in t or "terrasse" in t or "vue" in t or "promenade" in t:
        return LIBRARY["rooftop"] + LIBRARY["yacht"][:1]
    return LIBRARY["yacht"] + LIBRARY["car"][:1]


def font(path: str, size: int):
    return ImageFont.truetype(path, size)


def wrap(draw, text: str, fnt, max_width: int):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def hook_text(text: str) -> str:
    words = text.replace("POV :", "POV").split()
    short = " ".join(words[:5]).strip(" .,:").upper()
    return short or "REGARDE"


def make_text_overlay(path: Path, text: str, kind: str, hook: bool = False):
    img = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    if hook:
        fnt = font(SANS, 82 if len(text) < 20 else 66)
        lines = wrap(d, text, fnt, OW * 0.86)
        y = int(OH * 0.23)
        for i, line in enumerate(lines):
            w = d.textlength(line, font=fnt)
            x = (OW - w) / 2
            yy = y + i * int(fnt.size * 1.12)
            d.text((x + 4, yy + 5), line, font=fnt, fill=(0, 0, 0, 210))
            d.text((x, yy), line, font=fnt, fill=GOLD)
        if len(lines) == 1:
            w = d.textlength(lines[0], font=fnt)
            d.line([(OW / 2 - w / 2, y + 108), (OW / 2 + w / 2, y + 108)], fill=(*GOLD[:3], 160), width=4)
    else:
        fnt = font(SERIF if kind == "VIRALITÉ" else SANS, 64 if len(text) < 80 else 56)
        lines = wrap(d, text, fnt, OW * 0.84)
        lh = int(fnt.size * 1.25)
        y = int(OH * 0.52) - lh * (len(lines) - 1) // 2
        for i, line in enumerate(lines):
            w = d.textlength(line, font=fnt)
            x = (OW - w) / 2
            yy = y + i * lh
            d.text((x + 4, yy + 6), line, font=fnt, fill=(0, 0, 0, 220))
            d.text((x, yy), line, font=fnt, fill=IVORY)
    handle = "@AVEN.VEYR"
    hf = font(UI, 24)
    d.text(((OW - d.textlength(handle, font=hf)) / 2, OH * 0.845), handle, font=hf, fill=(*IVORY[:3], 170))
    img.save(path)


def parse_span(value: str):
    a, b = value.replace("s", "").split("-")
    return float(a), min(float(b), 30)


def run(cmd):
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode:
        raise RuntimeError(f"ffmpeg: {res.stderr[-1200:]}")


def render(reel: dict, out_path: Path):
    duration = int(reel["duration"])
    clips = pick_pair(reel)
    ASSETS.mkdir(parents=True, exist_ok=True)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Deux plans coupés net au milieu : rythme + pattern interrupt.
    split = duration / 2
    inputs, filters = [], []
    input_count = 0
    for i, slug in enumerate(clips):
        src = STOCK / f"{slug}.mp4"
        if not src.exists():
            raise RuntimeError(f"clip manquant : {src.name}")
        inputs += ["-ss", "1", "-i", str(src)]
        input_count += 1
        seg = (f"[{i}:v]scale=1920:1080:force_original_aspect_ratio=increase,"
               f"crop=608:1080:656:0,scale={OW}:{OH},"
               f"zoompan=z='min(zoom+0.00035,1.07)':x='iw/2-(iw/zoom/2)':"
               f"y='ih/2-(ih/zoom/2)':d=1:s={OW}x{OH}:fps={FPS},"
               "eq=contrast=1.09:saturation=0.92:brightness=-0.01,"
               "colorbalance=rs=0.02:bs=0.05:bh=-0.05,"
               f"trim=duration={split:.2f},setpts=PTS-STARTPTS[c{i}]")
        filters.append(seg)
    filters.append("[c0][c1]concat=n=2:v=1:a=0[base]")

    texts = []
    hook = make_text_overlay  # raccourci
    hp = ASSETS / f"{reel['id']}-hook.png"
    hook(hp, hook_text(reel["overlays"][0]["text"]), reel["type"], hook=True)
    inputs += ["-loop", "1", "-framerate", str(FPS), "-i", str(hp)]
    filters.append(f"[{input_count}:v]format=rgba,fade=t=in:st=0:d=0.12:alpha=1,"
                   "fade=t=out:st=0.95:d=0.2:alpha=1[th]")
    input_count += 1
    texts.append(("th", 0.0, 1.15))
    for i, ov in enumerate(reel["overlays"]):
        start, end = parse_span(ov["time"])
        p = ASSETS / f"{reel['id']}-text{i}.png"
        make_text_overlay(p, ov["text"], reel["type"])
        inputs += ["-loop", "1", "-framerate", str(FPS), "-i", str(p)]
        fade = min(0.3, max(0.12, (end - start) * 0.12))
        filters.append(f"[{input_count}:v]format=rgba,fade=t=in:st={start:.2f}:d={fade:.2f}:alpha=1,"
                       f"fade=t=out:st={end-fade:.2f}:d={fade:.2f}:alpha=1[t{i}]")
        input_count += 1
        texts.append((f"t{i}", start, end))

    prev = "base"
    for label, start, end in texts:
        nxt = "v" + label
        filters.append(f"[{prev}][{label}]overlay=0:0:enable='between(t,{start:.2f},{end:.2f})'[{nxt}]")
        prev = nxt
    filters.append(f"[{prev}]noise=alls=4:allf=t,format=yuv420p[out]")

    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inputs + [
        "-filter_complex", ";".join(filters), "-map", "[out]",
        "-t", str(duration), "-r", str(FPS), "-c:v", "libx264", "-preset", "medium",
        "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out_path)]
    run(cmd)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="+", help="ids à générer (ex : d1r1 d1r2)")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    if not args.ids and not args.all:
        ap.error("indique --ids ... ou --all")

    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    reels = [r for day in plan["days"] for r in day["slots"]]
    selected = reels if args.all else [r for r in reels if r["id"] in args.ids]
    if not selected:
        ap.error("aucun Reel sélectionné")

    for reel in selected:
        out = OUT / f"{reel['id']}.mp4"
        print(f"[{reel['id']}] {reel['title']} -> {out.relative_to(ROOT)}", flush=True)
        render(reel, out)
        print(f"    {out.stat().st_size // 1024} Ko", flush=True)
    for p in ASSETS.glob("*.png"):
        p.unlink()
    try:
        ASSETS.rmdir()
    except OSError:
        pass
    print(f"\n{len(selected)} vidéo(s) dans {OUT}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERREUR : {exc}", file=sys.stderr)
        sys.exit(1)

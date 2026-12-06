#!/usr/bin/env python3
"""Génère les 21 Reels du plan en local, sans réseau ni crédits payants.

Chaque vidéo est un mouvement de caméra lent (zoompan) sur une illustration
originale générée ici (Pillow + NumPy), avec les textes du plan.json incrustés
et fondus. Aucune image ni vidéo tierce n'est utilisée : les fichiers sont
libres de droits.

Usage :
    python tools/make_videos.py --all
    python tools/make_videos.py --day 1
    python tools/make_videos.py --id d1r1
"""
from __future__ import annotations

import argparse
import json
import math
import random
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PLAN_FILE = ROOT / "plan.json"
OUT_DIR = ROOT / "videos"
ASSET_DIR = OUT_DIR / "_assets"

# Scène rendue en 1,5x puis réduite par zoompan -> texte net après compression.
W, H = 1620, 2880
OW, OH = 1080, 1920
FPS = 30

SERIF = "C:/Windows/Fonts/georgia.ttf"
SERIF_BOLD = "C:/Windows/Fonts/georgiab.ttf"
SANS_BOLD = "C:/Windows/Fonts/segoeuib.ttf"
SANS = "C:/Windows/Fonts/segoeui.ttf"

GOLD = (212, 175, 110, 255)
IVORY = (248, 242, 228, 255)


# --------------------------------------------------------------- utilitaires

def gradient(stops):
    ys = np.linspace(0.0, 1.0, H)
    arr = np.zeros((H, 3), dtype=np.float64)
    for i in range(len(stops) - 1):
        p0, c0 = stops[i]
        p1, c1 = stops[i + 1]
        mask = (ys >= p0) & (ys <= p1)
        t = np.clip((ys - p0) / max(1e-6, p1 - p0), 0, 1)[:, None]
        vals = np.array(c0, dtype=float)[None, :] * (1 - t) + np.array(c1, dtype=float)[None, :] * t
        arr[mask] = vals[mask]
    return Image.fromarray(np.repeat(arr[:, None, :], W, axis=1).astype(np.uint8))


def finish(img: Image.Image, seed: int, grain: float = 6.0, vignette: float = 0.3,
           scrim: float = 0.38) -> Image.Image:
    a = np.asarray(img).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - W / 2) / (W * 0.78)) ** 2 + ((yy - H * 0.44) / (H * 0.76)) ** 2)
    a *= np.clip(1 - vignette * np.clip(d - 0.32, 0, 1), 0.42, 1)[..., None]
    s = np.clip((yy / H - 0.5) / 0.5, 0, 1) ** 1.3
    a *= (1 - scrim * s)[..., None]
    a = np.clip(a * 1.3 + 14, 0, 255)
    rng = np.random.default_rng(seed)
    a += rng.normal(0, grain, (H, W, 1)).astype(np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def glow(d: ImageDraw.ImageDraw, cx, cy, radius, color, alpha=26, layers=5):
    for i in range(layers, 0, -1):
        r = radius * i / layers
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(*color, int(alpha / i * 1.8)))


def city(d, horizon, seed, dark=(7, 13, 26), windows=(255, 197, 122), density=0.38,
         min_h=90, max_h=430):
    rng = random.Random(seed)
    x = -20
    while x < W + 20:
        bw = rng.randint(58, 175)
        bh = rng.randint(min_h, max_h)
        top = horizon - bh
        d.rectangle([x, top, x + bw, horizon], fill=(*dark, 245))
        if rng.random() < 0.28:
            d.polygon([(x + bw * 0.2, top), (x + bw * 0.5, top - rng.randint(30, 110)),
                       (x + bw * 0.8, top)], fill=(*dark, 240))
        for wy in range(top + 24, horizon - 12, 46):
            for wx in range(x + 12, x + bw - 12, 36):
                if rng.random() < density:
                    d.rectangle([wx, wy, wx + 9, wy + 15], fill=(*windows, rng.randint(70, 190)))
        x += bw + rng.randint(3, 16)


def water(d, top, seed, color=(10, 27, 44), light=(236, 174, 104)):
    rng = random.Random(seed)
    d.rectangle([0, top, W, H], fill=(*color, 210))
    for i in range(70):
        y = top + int((H - top) * i / 70)
        x0 = rng.randint(0, W)
        length = rng.randint(40, 260) * (1 + i / 60)
        d.line([x0, y, min(W, x0 + length), y], fill=(*light, rng.randint(8, 34)), width=rng.randint(2, 7))


# ----------------------------------------------------------------- scènes --

def scene_sunrise(seed=1):
    img = gradient([(0, (9, 15, 40)), (0.32, (46, 38, 78)), (0.55, (188, 112, 82)),
                    (0.64, (240, 181, 112)), (1, (9, 24, 38))])
    d = ImageDraw.Draw(img, "RGBA")
    sx, sy = int(W * 0.74), int(H * 0.57)
    glow(d, sx, sy, 470, (255, 206, 140), 38)
    d.ellipse([sx - 92, sy - 92, sx + 92, sy + 92], fill=(255, 226, 170, 210))
    water(d, int(H * 0.66), seed)
    for i in range(42):
        y = int(H * 0.665) + i * 34
        w = int(26 + (1 - i / 42) * 250)
        d.line([sx - w, y, sx + w, y], fill=(255, 194, 122, max(6, 48 - i)), width=6)
    city(d, int(H * 0.66), seed + 4)
    # mâts de yacht au premier plan
    for x in (int(W * 0.12), int(W * 0.25)):
        d.line([x, int(H * 0.44), x, int(H * 0.78)], fill=(4, 9, 18, 235), width=9)
        d.polygon([(x + 6, int(H * 0.46)), (x + 180, int(H * 0.72)),
                   (x + 6, int(H * 0.72))], fill=(232, 226, 208, 34))
    return finish(img, seed)


def scene_night(seed=2):
    img = gradient([(0, (4, 7, 20)), (0.5, (10, 17, 38)), (0.68, (29, 26, 48)), (1, (5, 10, 20))])
    d = ImageDraw.Draw(img, "RGBA")
    rng = random.Random(seed)
    for _ in range(150):
        x, y = rng.randint(0, W), rng.randint(0, int(H * 0.5))
        r = rng.choice([1, 1, 2, 3])
        d.ellipse([x, y, x + r, y + r], fill=(255, 236, 196, rng.randint(40, 150)))
    glow(d, int(W * 0.62), int(H * 0.45), 520, (255, 186, 96), 22)
    city(d, int(H * 0.64), seed + 9, dark=(6, 10, 24), windows=(255, 190, 96), density=0.55,
         min_h=140, max_h=560)
    water(d, int(H * 0.64), seed + 2, color=(6, 14, 28), light=(255, 178, 92))
    # reflets verticals
    for _ in range(55):
        x = rng.randint(0, W)
        y = int(H * 0.66)
        length = rng.randint(40, 320)
        d.line([x, y, x + rng.randint(-14, 14), y + length], fill=(255, 176, 88, rng.randint(10, 46)),
               width=rng.randint(2, 6))
    # traînées de feux de voiture
    for y, col in ((int(H * 0.83), (255, 52, 52)), (int(H * 0.87), (255, 226, 176))):
        x = rng.randint(0, W // 2)
        d.line([x, y, x + 720, y + rng.randint(-20, 20)], fill=(*col, 120), width=7)
    return finish(img, seed, vignette=0.5)


def _car(d, x0, y0, scale, color, angular=False):
    s = scale
    pts = ([(x0 + 60*s, y0 + 150*s), (x0 + 150*s, y0 + 118*s), (x0 + 245*s, y0 + 100*s),
            (x0 + 345*s, y0 + 118*s), (x0 + 470*s, y0 + 150*s), (x0 + 600*s, y0 + 160*s),
            (x0 + 660*s, y0 + 205*s), (x0 + 636*s, y0 + 258*s), (x0 + 88*s, y0 + 258*s),
            (x0 + 30*s, y0 + 205*s)] if not angular else
           [(x0 + 40*s, y0 + 160*s), (x0 + 165*s, y0 + 112*s), (x0 + 300*s, y0 + 95*s),
            (x0 + 430*s, y0 + 130*s), (x0 + 610*s, y0 + 165*s), (x0 + 680*s, y0 + 212*s),
            (x0 + 640*s, y0 + 262*s), (x0 + 80*s, y0 + 262*s), (x0 + 20*s, y0 + 210*s)])
    d.polygon(pts, fill=(*color, 255))
    d.line(pts, fill=(255, 244, 222, 90), width=4)
    d.polygon([(x0 + 230*s, y0 + 110*s), (x0 + 330*s, y0 + 108*s),
               (x0 + 405*s, y0 + 150*s), (x0 + 205*s, y0 + 150*s)], fill=(10, 16, 26, 235))
    for wx in (205, 520):
        cx = x0 + wx*s
        cy = y0 + 258*s
        d.ellipse([cx - 66*s, cy - 66*s, cx + 66*s, cy + 66*s], fill=(8, 10, 14, 255))
        d.ellipse([cx - 32*s, cy - 32*s, cx + 32*s, cy + 32*s], fill=(150, 152, 156, 220))
    d.line([x0 + 620*s, y0 + 190*s, x0 + 690*s, y0 + 178*s], fill=(255, 236, 190, 220), width=12)


def scene_car(seed=3, color=(196, 28, 34), angular=False):
    img = gradient([(0, (12, 18, 42)), (0.5, (54, 43, 70)), (0.68, (176, 108, 86)), (1, (12, 18, 28))])
    d = ImageDraw.Draw(img, "RGBA")
    glow(d, int(W * 0.28), int(H * 0.5), 460, (255, 178, 116), 24)
    city(d, int(H * 0.63), seed + 1, min_h=110, max_h=360, density=0.3)
    d.polygon([(0, int(H * 0.64)), (W, int(H * 0.62)), (W, H), (0, H)], fill=(16, 20, 30, 255))
    rng = random.Random(seed)
    for _ in range(24):
        y = rng.randint(int(H * 0.68), H)
        x = rng.randint(0, W)
        d.line([x, y, x + rng.randint(120, 520), y], fill=(255, 232, 190, rng.randint(8, 28)), width=4)
    # traînées de vitesse
    for i in range(9):
        y = int(H * (0.72 + i * 0.018))
        d.line([0, y, rng.randint(200, 620), y], fill=(255, 225, 180, 22 + i * 3), width=6)
    d.polygon([(0, int(H * 0.62)), (int(W * 0.72), int(H * 0.62)),
               (int(W * 0.92), int(H * 0.72)), (0, int(H * 0.73))], fill=(230, 226, 214, 16))
    _car(d, int(W * 0.06), int(H * 0.66), 1.85, color, angular)
    return finish(img, seed, vignette=0.46)


def scene_yacht(seed=4):
    img = gradient([(0, (13, 30, 58)), (0.42, (78, 112, 142)), (0.55, (226, 190, 146)), (1, (10, 32, 50))])
    d = ImageDraw.Draw(img, "RGBA")
    glow(d, int(W * 0.78), int(H * 0.42), 500, (255, 226, 176), 30)
    water(d, int(H * 0.55), seed, color=(16, 52, 72), light=(244, 214, 166))
    city(d, int(H * 0.55), seed + 3, dark=(28, 40, 58), windows=(255, 214, 150), density=0.22,
         min_h=50, max_h=190)
    cx, cy = int(W * 0.48), int(H * 0.58)
    d.polygon([(cx - 470, cy + 90), (cx + 470, cy + 90), (cx + 360, cy + 190), (cx - 350, cy + 190)],
              fill=(238, 234, 222, 255))
    d.rectangle([cx - 210, cy - 30, cx + 200, cy + 90], fill=(248, 245, 236, 255))
    d.rectangle([cx - 170, cy + 4, cx - 40, cy + 58], fill=(38, 62, 84, 255))
    d.rectangle([cx + 10, cy + 4, cx + 160, cy + 58], fill=(38, 62, 84, 255))
    d.line([cx - 40, cy - 30, cx - 40, cy - 330], fill=(244, 240, 228, 230), width=7)
    d.polygon([(cx - 34, cy - 310), (cx + 190, cy - 70), (cx - 34, cy - 70)], fill=(248, 244, 232, 42))
    for i in range(16):
        y = cy + 200 + i * 32
        d.line([cx - 430 - i * 8, y, cx + 430 + i * 8, y], fill=(236, 226, 204, max(8, 44 - i * 2)), width=5)
    return finish(img, seed, grain=5)


def scene_rooftop(seed=5):
    img = gradient([(0, (18, 26, 58)), (0.45, (92, 78, 108)), (0.62, (232, 168, 112)), (1, (20, 26, 42))])
    d = ImageDraw.Draw(img, "RGBA")
    glow(d, int(W * 0.7), int(H * 0.56), 500, (255, 204, 140), 34)
    d.rectangle([0, int(H * 0.6), W, int(H * 0.78)], fill=(24, 60, 82, 255))
    city(d, int(H * 0.6), seed + 2, min_h=60, max_h=290, density=0.4)
    rng = random.Random(seed)
    # toits terracotta vus de haut
    for _ in range(90):
        x, y = rng.randint(0, W), rng.randint(int(H * 0.68), int(H * 0.92))
        w, h = rng.randint(40, 150), rng.randint(24, 80)
        d.rectangle([x, y, x + w, y + h], fill=(158, 96, 72, rng.randint(90, 190)))
    d.rectangle([0, int(H * 0.9), W, H], fill=(12, 18, 28, 245))
    for x in range(0, W, 120):
        d.line([x, int(H * 0.86), x, H], fill=(210, 196, 166, 120), width=7)
    d.line([0, int(H * 0.86), W, int(H * 0.86)], fill=(224, 206, 170, 160), width=10)
    return finish(img, seed)


def scene_laptop(seed=6):
    img = gradient([(0, (8, 12, 24)), (0.5, (16, 22, 36)), (1, (6, 10, 18))])
    d = ImageDraw.Draw(img, "RGBA")
    glow(d, int(W * 0.72), int(H * 0.3), 620, (86, 126, 178), 20)
    # fenêtre avec vue Monaco
    fx, fy, fw, fh = int(W * 0.58), int(H * 0.12), int(W * 0.35), int(H * 0.32)
    d.rectangle([fx, fy, fx + fw, fy + fh], fill=(30, 44, 66, 255))
    sub = gradient([(0, (20, 34, 70)), (0.6, (196, 126, 92)), (1, (14, 34, 50))]).crop((0, 0, fw, fh))
    img.paste(sub, (fx, fy))
    d.rectangle([fx, fy, fx + fw, fy + fh], outline=(196, 186, 160, 200), width=12)
    d.line([fx + fw // 2, fy, fx + fw // 2, fy + fh], fill=(196, 186, 160, 160), width=8)
    # écran ordinateur
    sx, sy, sw, sh = int(W * 0.1), int(H * 0.44), int(W * 0.8), int(H * 0.34)
    d.rounded_rectangle([sx - 26, sy - 26, sx + sw + 26, sy + sh + 26], radius=26,
                        fill=(26, 30, 40, 255), outline=(86, 92, 104, 220), width=7)
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(10, 16, 28, 255))
    rng = random.Random(seed)
    for i in range(17):
        y = sy + 34 + i * 46
        indent = rng.choice([24, 24, 56, 88])
        length = rng.randint(140, 620)
        col = rng.choice([(104, 156, 220), (206, 148, 104), (138, 198, 150), (198, 186, 210)])
        d.rectangle([sx + indent, y, sx + indent + length, y + 13], fill=(*col, rng.randint(120, 220)))
    d.rounded_rectangle([sx + sw // 2 - 190, sy + sh + 34, sx + sw // 2 + 190, sy + sh + 52],
                        radius=9, fill=(70, 76, 88, 255))
    return finish(img, seed, vignette=0.5, scrim=0.58)


def scene_morning(seed=7):
    img = gradient([(0, (28, 32, 48)), (0.4, (96, 88, 92)), (0.75, (188, 156, 126)), (1, (30, 32, 38))])
    d = ImageDraw.Draw(img, "RGBA")
    glow(d, int(W * 0.78), int(H * 0.3), 640, (255, 224, 174), 34)
    d.polygon([(int(W * 0.62), 0), (W, 0), (W, int(H * 0.72)), (int(W * 0.24), int(H * 0.72))],
              fill=(255, 224, 170, 28))
    d.rectangle([0, int(H * 0.66), W, H], fill=(34, 30, 32, 200))
    # carnet
    d.rounded_rectangle([int(W * 0.14), int(H * 0.66), int(W * 0.86), int(H * 0.93)], radius=18,
                        fill=(226, 218, 200, 255))
    for i in range(7):
        y = int(H * (0.69 + i * 0.03))
        d.line([int(W * 0.2), y, int(W * (0.45 + (i % 3) * 0.1)), y], fill=(90, 94, 100, 110), width=5)
    # tasse
    cx, cy = int(W * 0.7), int(H * 0.78)
    d.ellipse([cx - 170, cy - 120, cx + 170, cy + 120], fill=(244, 239, 228, 255))
    d.ellipse([cx - 130, cy - 90, cx + 130, cy + 90], fill=(58, 38, 30, 255))
    d.arc([cx + 140, cy - 70, cx + 260, cy + 70], 270, 90, fill=(244, 239, 228, 255), width=22)
    return finish(img, seed, grain=5)


def scene_street(seed=8):
    img = gradient([(0, (9, 14, 30)), (0.52, (40, 40, 66)), (0.72, (120, 88, 84)), (1, (10, 14, 24))])
    d = ImageDraw.Draw(img, "RGBA")
    city(d, int(H * 0.6), seed + 5, dark=(10, 15, 28), windows=(255, 210, 150), density=0.5,
         min_h=200, max_h=620)
    d.polygon([(0, int(H * 0.61)), (W, int(H * 0.61)), (W, H), (0, H)], fill=(14, 18, 28, 250))
    for x0 in (int(W * 0.06), int(W * 0.68)):
        d.rectangle([x0, int(H * 0.61), x0 + int(W * 0.26), int(H * 0.78)], fill=(32, 36, 52, 255))
        d.line([x0, int(H * 0.61), x0 + int(W * 0.26), int(H * 0.61)], fill=(255, 208, 150, 190), width=9)
    # silhouette
    x = int(W * 0.46)
    d.ellipse([x - 62, int(H * 0.68), x + 62, int(H * 0.76)], fill=(6, 8, 14, 255))
    d.polygon([(x - 95, int(H * 0.75)), (x + 95, int(H * 0.75)),
               (x + 120, H), (x - 120, H)], fill=(6, 8, 14, 255))
    d.line([x - 80, int(H * 0.8), x - 150, int(H * 0.93)], fill=(6, 8, 14, 255), width=30)
    return finish(img, seed, vignette=0.5)


def scene_split(seed=9):
    left = scene_car(seed + 10, color=(196, 28, 34)).crop((0, 0, W // 2, H))
    right = scene_laptop(seed + 20).crop((W // 2, 0, W, H))
    img = Image.new("RGB", (W, H))
    img.paste(left, (0, 0))
    img.paste(right, (W // 2, 0))
    d = ImageDraw.Draw(img, "RGBA")
    d.line([W // 2, 0, W // 2, H], fill=(212, 175, 110, 190), width=10)
    return finish(img, seed, grain=4, vignette=0.32, scrim=0.56)


def scene_collage(seed=10):
    parts = [scene_car(seed + 1), scene_yacht(seed + 2), scene_night(seed + 3)]
    img = Image.new("RGB", (W, H))
    band = H // 3
    for i, p in enumerate(parts):
        img.paste(p.crop((0, int(H * 0.2), W, int(H * 0.8))).resize((W, band)), (0, i * band))
    d = ImageDraw.Draw(img, "RGBA")
    for i in (1, 2):
        d.line([0, i * band, W, i * band], fill=(8, 12, 22, 230), width=16)
    return finish(img, seed, grain=5, vignette=0.38, scrim=0.6)


def scene_panorama(seed=11):
    img = gradient([(0, (12, 24, 54)), (0.42, (78, 96, 138)), (0.6, (240, 186, 130)), (1, (12, 34, 52))])
    d = ImageDraw.Draw(img, "RGBA")
    glow(d, int(W * 0.5), int(H * 0.54), 620, (255, 214, 156), 30)
    d.polygon([(0, int(H * 0.5)), (int(W * 0.22), int(H * 0.36)), (int(W * 0.44), int(H * 0.49)),
               (int(W * 0.68), int(H * 0.32)), (W, int(H * 0.5)), (W, int(H * 0.62)), (0, int(H * 0.62))],
              fill=(16, 32, 48, 220))
    city(d, int(H * 0.62), seed + 1, dark=(10, 18, 32), windows=(255, 206, 140), density=0.42,
         min_h=70, max_h=300)
    water(d, int(H * 0.62), seed + 2, color=(14, 44, 64), light=(248, 200, 140))
    return finish(img, seed, grain=5)


SCENES = {
    "sunrise": scene_sunrise, "night": scene_night, "ferrari": lambda: scene_car(3, (196, 28, 34)),
    "lambo": lambda: scene_car(12, (236, 231, 216), angular=True), "yacht": scene_yacht,
    "rooftop": scene_rooftop, "laptop": scene_laptop, "morning": scene_morning,
    "street": scene_street, "split": scene_split, "collage": scene_collage,
    "panorama": scene_panorama,
}


def pick_scene(description: str, kind: str):
    t = description.lower()
    if "compilation" in t or "meilleurs plans" in t:
        return "collage"
    if "contraste" in t or "split" in t:
        return "split"
    if "lamborghini" in t:
        return "lambo"
    if "ferrari" in t:
        return "ferrari"
    if "yacht" in t:
        return "yacht"
    if "nuit" in t or "casino" in t or "lumières" in t:
        return "night"
    if "panoramique" in t:
        return "panorama"
    if "clavier" in t or "code" in t or "téléphone" in t or "messages" in t or "bureaux" in t:
        return "laptop"
    if "morning" in t or "routine" in t:
        return "morning"
    if "street" in t:
        return "street"
    if "rooftop" in t or "terrasse" in t or "promenade" in t or "vue de monaco" in t:
        return "rooftop"
    return "sunrise" if kind == "VIRALITÉ" else "rooftop"


# ------------------------------------------------------------------ textes --

def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def overlay(text, kind, day, kicker, path):
    img = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    ky = int(OH * 0.665)
    kf = font(SANS, 25)
    spacing = 5
    total = sum(d.textlength(c, font=kf) + spacing for c in kicker) - spacing
    x = (OW - total) / 2
    for c in kicker:
        d.text((x, ky), c, font=kf, fill=GOLD)
        x += d.textlength(c, font=kf) + spacing
    d.line([(OW * 0.44, ky + 46), (OW * 0.56, ky + 46)], fill=(*GOLD[:3], 150), width=2)

    serif = kind == "VIRALITÉ"
    size = 68 if len(text) < 48 else (60 if len(text) < 85 else 54)
    fnt = font(SERIF_BOLD if serif else SANS_BOLD, size)
    lines = wrap(d, text, fnt, OW * 0.84)
    lh = int(size * 1.22)
    y0 = int(OH * 0.735)
    for i, line in enumerate(lines):
        w = d.textlength(line, font=fnt)
        x = (OW - w) / 2
        y = y0 + i * lh
        d.text((x + 3, y + 4), line, font=fnt, fill=(0, 0, 0, 190))
        d.text((x, y), line, font=fnt, fill=IVORY)
    d.text((OW / 2 - d.textlength("@aven.veyr", font=kf) / 2, OH * 0.95), "@aven.veyr",
           font=kf, fill=(*IVORY[:3], 150))
    img.save(path)


def parse_span(value):
    clean = value.replace("s", "").strip()
    parts = clean.split("-")
    return float(parts[0]), float(parts[1])


# ------------------------------------------------------------------ ffmpeg --

def render(reel, day, out_path):
    rid = reel["id"]
    kind = reel["type"]
    duration = int(reel["duration"])
    scene_name = pick_scene(reel["video"], kind)
    seed = sum(ord(c) for c in rid)

    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    scene_path = ASSET_DIR / f"{rid}-scene.png"
    SCENES[scene_name]().save(scene_path)

    kicker = {"SEEK": "SEEK / ACQUISITION", "BUSINESS": "AVEN / BUSINESS",
              "VIRALITÉ": "AVEN / MINDSET"}.get(kind, "AVEN")
    items = []
    for i, ov in enumerate(reel["overlays"]):
        start, end = parse_span(ov["time"])
        end = min(end, duration)
        p = ASSET_DIR / f"{rid}-text{i}.png"
        overlay(ov["text"], kind, day, kicker, p)
        items.append((p, start, end))

    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    cmd += ["-loop", "1", "-framerate", str(FPS), "-i", str(scene_path)]
    for p, _, _ in items:
        cmd += ["-loop", "1", "-framerate", str(FPS), "-i", str(p)]

    z = "min(zoom+0.00032,1.12)"
    filters = [f"[0:v]scale={W}:{H},zoompan=z='{z}':x='iw/2-(iw/zoom/2)':"
               f"y='ih/2-(ih/zoom/2)':d=1:s={OW}x{OH}:fps={FPS},"
               "eq=brightness=0.015:contrast=1.02:saturation=1.05,vignette=PI/7[bg]"]
    for i, (_, start, end) in enumerate(items):
        fade = min(0.45, max(0.12, (end - start) * 0.16))
        filters.append(f"[{i+1}:v]format=rgba,fade=t=in:st={start+0.05:.2f}:d={fade:.2f}:alpha=1,"
                       f"fade=t=out:st={end-fade-0.05:.2f}:d={fade:.2f}:alpha=1[o{i}]")
    prev = "bg"
    for i, (_, start, end) in enumerate(items):
        nxt = f"v{i}"
        filters.append(f"[{prev}][o{i}]overlay=0:0:enable='between(t,{start:.2f},{end:.2f})'[{nxt}]")
        prev = nxt
    cmd += ["-filter_complex", ";".join(filters), "-map", f"[{prev}]",
            "-t", str(duration), "-r", str(FPS),
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", str(out_path)]

    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"ffmpeg a échoué pour {rid}:\n{res.stderr[-1500:]}")
    return scene_name


def main():
    ap = argparse.ArgumentParser(description="Génère les Reels locaux (sans login, sans achat).")
    ap.add_argument("--all", action="store_true", help="génère les 21 vidéos")
    ap.add_argument("--day", type=int, help="génère les 3 vidéos du jour N")
    ap.add_argument("--id", help="génère un seul Reel (ex : d1r1)")
    ap.add_argument("--keep-scenes", action="store_true", help="garde les PNG dans videos/_assets")
    args = ap.parse_args()
    if not (args.all or args.day or args.id):
        ap.error("indique --all, --day N ou --id d1r1")

    plan = json.loads(PLAN_FILE.read_text(encoding="utf-8"))
    reels = []
    for d in plan["days"]:
        for r in d["slots"]:
            if args.id and r["id"] != args.id:
                continue
            if args.day and d["day"] != args.day:
                continue
            reels.append((d["day"], r))
    if not reels:
        ap.error("aucun Reel ne correspond")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for day, reel in reels:
        out = OUT_DIR / f"{reel['id']}.mp4"
        print(f"[{reel['id']}] {reel['title']} -> {out.name}", flush=True)
        scene = render(reel, day, out)
        print(f"    scène={scene}  {out.stat().st_size // 1024} Ko", flush=True)
    if not args.keep_scenes:
        for p in ASSET_DIR.glob("*.png"):
            p.unlink()
        try:
            ASSET_DIR.rmdir()
        except OSError:
            pass
    print(f"\n{len(reels)} vidéo(s) prête(s) dans {OUT_DIR}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERREUR : {exc}", file=sys.stderr)
        sys.exit(1)

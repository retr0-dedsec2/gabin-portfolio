#!/usr/bin/env python3
"""Reels avec sous-titres animés (karaoke / pop) façon Reels viraux.

Codes reproduits (pas les vidéos des comptes concurrents, qui sont protégées) :
hook de 2 à 4 mots dans la première seconde, une seule idée par ligne,
révélation mot par mot (\\kf), pop à l'apparition, montée douce (\\move).

Plans : Coverr, licence commerciale gratuite, https://coverr.co/license

Usage :
    python tools/make_videos_v3.py --ids d1r1 d1r2 d1r3
    python tools/make_videos_v3.py --all
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import ImageFont

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "plan.json"
STOCK = ROOT / "videos" / "_stock"
ASSETS = ROOT / "data" / "_v3_assets"
OUT = ROOT / "videos" / "v3"

OW, OH = 1080, 1920
FPS = 30
FONT = "C:/Windows/Fonts/segoeuib.ttf"
GOLD = "&H6EAFD6&"   # BGR pour ASS
IVORY = "&HEAF5FA&"

PROTOTYPE = {
    "d1r1": ["coverr-rear-view-of-a-porsche-gt3-3421", "coverr-car-in-the-rain-outside-6155"],
    "d1r2": ["coverr-yacht-sailing-on-the-sea-3280", "coverr-young-man-typing-on-a-laptop-1550"],
    "d1r3": ["coverr-driving-past-a-building-at-night-9184", "coverr-rear-view-of-a-porsche-gt3-3421"],
}
LIBRARY = {
    "car": ["coverr-rear-view-of-a-porsche-gt3-3421", "coverr-car-in-the-rain-outside-6155"],
    "yacht": ["coverr-yacht-sailing-on-the-sea-3280", "coverr-yachts-docked-at-the-harbor-369"],
    "laptop": ["coverr-typing-on-a-laptop-keyboard-8013", "coverr-young-man-typing-on-a-laptop-1550"],
    "night": ["coverr-driving-past-a-building-at-night-9184"],
    "rooftop": ["coverr-girl-sitting-on-the-roof-8700"],
}

# Textes resserrés : short lines, une idée par ligne. Le fond reste celui du plan.
SCRIPTS = {
    "d1r1": {"hook": "DANS 5 ANS", "lines": [
        "DANS 5 ANS, TU SERAS HEUREUX", "D'AVOIR COMMENCÉ AUJOURD'HUI.",
        "OU TU REGRETTERAS", "DE N'AVOIR JAMAIS ESSAYÉ."]},
    "d1r2": {"hook": "POV : 17 ANS", "lines": [
        "POV : TU CODES", "TON SAAS À 17 ANS.",
        "LES AUTRES DISENT", "« TU PERDS TON TEMPS ».",
        "RENDEZ-VOUS DANS 5 ANS."]},
    "d1r3": {"hook": "0 CLIENT ?", "lines": [
        "TU AS CRÉÉ TON SAAS.", "MAIS PERSONNE", "NE L'ACHÈTE.",
        "LE PROBLÈME ?", "L'ACQUISITION.", "LIS LA DESCRIPTION ↓"]},
    "d2r1": {"hook": "L'ARGENT", "lines": [
        "L'ARGENT NE FAIT", "PAS LE BONHEUR.", "MAIS IL ÉVITE",
        "BEAUCOUP DE TRISTESSE."]},
    "d2r2": {"hook": "90% ABANDONNENT", "lines": [
        "90% DES FONDATEURS", "ABANDONNENT", "AVANT LE 1ER CLIENT.",
        "LES 10% RESTANTS…", "CE SONT CEUX", "QUI TIENNENT."]},
    "d2r3": {"hook": "0 CLIENT ?", "lines": [
        "PERSONNE N'ACHÈTE ?", "PERSONNE NE LE CONNAÎT.",
        "LE PROBLÈME", "N'EST PAS LE PRODUIT.", "C'EST L'ACQUISITION."]},
    "d3r1": {"hook": "ELLE REVIENDRA ?", "lines": [
        "ELLE NE TE", "RECONNAÎTRA PAS", "SI TU ABANDONNES.", "CONTINUE."]},
    "d3r2": {"hook": "1ER CLIENT", "lines": [
        "TON 1ER CLIENT", "NE VIENDRA PAS SEUL.",
        "IL VIENT D'UNE STRATÉGIE.", "OU D'UN DM."]},
    "d3r3": {"hook": "COMBIEN ?", "lines": [
        "COMBIEN DE CLIENTS", "CE MOIS-CI ?", "SI LA RÉPONSE EST 0…",
        "LE PROBLÈME", "N'EST PAS TON CODE.", "LIS LA DESCRIPTION ↓"]},
    "d4r1": {"hook": "OBJECTIF", "lines": [
        "CE N'EST PAS", "UNE LOCATION.", "C'EST UN OBJECTIF."]},
    "d4r2": {"hook": "47 MESSAGES", "lines": [
        "POV : TON 1ER CLIENT", "TE RÉPOND ENFIN.",
        "APRÈS 47 MESSAGES.", "LA PROSPECTION PAIE."]},
    "d4r3": {"hook": "TU ATTENDS ?", "lines": [
        "TU ATTENDS LES CLIENTS ?", "ILS T'ATTENDENT", "PEUT-ÊTRE.",
        "L'ATTENTE", "N'EST PAS UNE STRATÉGIE.", "DESCENDS DANS LA DESCRIPTION ↓"]},
    "d5r1": {"hook": "MINUIT", "lines": [
        "MINUIT À MONACO.", "LA VILLE", "NE DORT JAMAIS."]},
    "d5r2": {"hook": "LEÇON N°1", "lines": [
        "LEÇON N°1 :", "PERSONNE", "NE TE DOIT RIEN.",
        "SAUF TOI-MÊME", "UN EFFORT."]},
    "d5r3": {"hook": "0 CLIENT", "lines": [
        "0 CLIENT CE MOIS-CI…", "OU UNE VRAIE STRATÉGIE.",
        "CHOISIS.", "DESCRIPTION ↓"]},
    "d6r1": {"hook": "ELLE T'A VU", "lines": [
        "ELLE T'A VU PASSER.", "OU PAS."]},
    "d6r2": {"hook": "3 ANS", "lines": [
        "3 ANS À CODER.", "3 MOIS À VENDRE.", "DEVINE",
        "QUI RAPPORTE LE PLUS."]},
    "d6r3": {"hook": "TRAFIC = 0 ?", "lines": [
        "TON TRAFIC", "EST PROCHE DE ZÉRO ?", "CE N'EST PAS",
        "UN PROBLÈME DE CHANCE.", "C'EST UN SYSTÈME", "À CONSTRUIRE. ↓"]},
    "d7r1": {"hook": "7 JOURS", "lines": [
        "7 JOURS DE TEST.", "21 REELS.", "ET CE N'EST", "QUE LE DÉBUT."]},
    "d7r2": {"hook": "CE QU'ILS VOIENT", "lines": [
        "CE QUE LES GENS VOIENT :", "MONACO, SUPERCARS.",
        "CE QU'ILS NE VOIENT PAS :", "14H PAR JOUR."]},
    "d7r3": {"hook": "7 JOURS ?", "lines": [
        "TU AS TENU 7 JOURS ?", "IMAGINE 90.",
        "ET TES PREMIERS CLIENTS.", "DESCRIPTION ↓"]},
}


def pick_pair(reel):
    if reel["id"] in PROTOTYPE:
        return PROTOTYPE[reel["id"]]
    t = (reel["video"] + " " + reel["title"]).lower()
    if "compilation" in t or "meilleurs" in t:
        return [LIBRARY["car"][0], LIBRARY["yacht"][0]]
    if "contraste" in t or "split" in t:
        return [LIBRARY["car"][0], LIBRARY["laptop"][0]]
    if any(k in t for k in ("lamborghini", "ferrari", "porsche")):
        return LIBRARY["car"]
    if "yacht" in t:
        return LIBRARY["yacht"]
    if any(k in t for k in ("nuit", "casino", "lumières")):
        return LIBRARY["night"] + LIBRARY["yacht"][:1]
    if any(k in t for k in ("clavier", "code", "saas", "messages", "bureaux")):
        return LIBRARY["laptop"]
    if "morning" in t or "routine" in t:
        return LIBRARY["laptop"][::-1]
    if any(k in t for k in ("rooftop", "terrasse", "vue", "promenade")):
        return LIBRARY["rooftop"] + LIBRARY["yacht"][:1]
    return LIBRARY["yacht"] + LIBRARY["car"][:1]


def ts(sec: float) -> str:
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - int(sec)) * 100))
    if cs == 100:
        s += 1
        cs = 0
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def wrap(text: str, size: int, max_width: int):
    fnt = ImageFont.truetype(FONT, size)
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fallback_script(reel: dict) -> dict:
    words = reel["overlays"][0]["text"].replace("POV :", "").split()
    hook = " ".join(w.strip(" .,:;!?«»") for w in words[:4]).upper()
    lines = []
    for ov in reel["overlays"]:
        lines += wrap(ov["text"], 60, 900)
    return {"hook": hook, "lines": lines}


def build_ass(reel: dict) -> str:
    duration = int(reel["duration"])
    script = SCRIPTS.get(reel["id"]) or fallback_script(reel)
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Segoe UI,68,%s,%s,&H000000&,&H000000&,1,0,0,0,100,100,1,0,1,5,3,5,40,40,0,1
Style: Hook,Segoe UI,84,%s,%s,&H000000&,&H000000&,1,0,0,0,100,100,0,0,1,7,4,5,30,30,0,1
Style: Handle,Segoe UI,26,%s,%s,&H000000&,&H000000&,0,0,0,0,100,100,2,0,1,2,1,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" % (IVORY, GOLD, GOLD, IVORY, IVORY, GOLD)

    lines = [head]
    # Accroche or, pop dans la première seconde.
    hook = script["hook"]
    lines.append(
        f"Dialogue: 0,{ts(0.05)},{ts(1.10)},Hook,,0,0,0,,"
        "{\\pos(540,415)\\fad(50,220)\\t(0,160,\\fscx135\\fscy135)"
        "\\t(160,360,\\fscx100\\fscy100)\\b1}" + hook
    )

    content = script["lines"]
    t0, t1 = 0.25, duration - 0.15
    span = (t1 - t0) / max(1, len(content))
    for i, text in enumerate(content):
        st = t0 + i * span
        en = st + span - 0.05
        size = 68
        wrapped = wrap(text, size, 940)
        if len(wrapped) > 1:
            size = 58
            wrapped = wrap(text, size, 940)
        words = text.split()
        cs = max(3, int(((en - st) * 100) / max(1, len(words))))
        kara = "".join("{\\kf%d}%s " % (cs, w) for w in words).strip()
        y = 960 - (len(wrapped) - 1) * 38
        lines.append(
            f"Dialogue: 0,{ts(st)},{ts(en)},Main,,0,0,0,,"
            f"{{\\pos(540,{y})\\fs{size}\\fad(90,90)"
            f"\\move(540,{y+30},540,{y},0,320)}}{kara}"
        )

    lines.append(
        f"Dialogue: 0,{ts(0)},{ts(duration)},Handle,,0,0,0,,"
        "{\\pos(540,1610)\\alpha55}@AVEN.VEYR"
    )
    return "\n".join(lines) + "\n"


def run(cmd, cwd=None):
    res = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if res.returncode:
        raise RuntimeError(f"ffmpeg: {res.stderr[-1500:]}")


def render(reel: dict, out_path: Path):
    duration = int(reel["duration"])
    clips = pick_pair(reel)
    ASSETS.mkdir(parents=True, exist_ok=True)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ass = ASSETS / f"{reel['id']}.ass"
    ass.write_text(build_ass(reel), encoding="utf-8")

    split = duration / 2
    inputs, filters = [], []
    for i, slug in enumerate(clips):
        src = STOCK / f"{slug}.mp4"
        if not src.exists():
            raise RuntimeError(f"clip manquant : {src.name}")
        inputs += ["-ss", "1", "-i", str(src)]
        filters.append(
            f"[{i}:v]scale=1920:1080:force_original_aspect_ratio=increase,"
            f"crop=608:1080:656:0,scale={OW}:{OH},"
            f"zoompan=z='min(zoom+0.00035,1.07)':x='iw/2-(iw/zoom/2)':"
            f"y='ih/2-(ih/zoom/2)':d=1:s={OW}x{OH}:fps={FPS},"
            "eq=contrast=1.09:saturation=0.92:brightness=-0.01,"
            f"trim=duration={split:.2f},setpts=PTS-STARTPTS[c{i}]"
        )
    filters.append("[c0][c1]concat=n=2:v=1:a=0[base]")
    filters.append(f"[base]ass=filename={reel['id']}.ass:shaping=1,noise=alls=3:allf=t,format=yuv420p[out]")

    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + inputs + [
        "-filter_complex", ";".join(filters), "-map", "[out]",
        "-t", str(duration), "-r", str(FPS), "-c:v", "libx264", "-preset", "medium",
        "-crf", "19", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out_path)]
    run(cmd, cwd=ASSETS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", nargs="+")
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
    print(f"\n{len(selected)} vidéo(s) dans {OUT}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERREUR : {exc}", file=sys.stderr)
        sys.exit(1)

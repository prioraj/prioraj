#!/usr/bin/env python3
"""Generate animated Voidborn HUD SVGs using Cinzel vector paths (display) + Inter/system sans (body)."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from svg_font import VectorFont

FONT_DIR = os.environ.get("FONT_DIR", os.path.join(HERE, "fonts"))
OUT_DIR = os.environ.get("OUT_DIR", HERE)
UI_FONT = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,Roboto,Helvetica,Arial,sans-serif"
MONO_FONT = "'Cascadia Code','JetBrains Mono',Consolas,ui-monospace,SFMono-Regular,Menlo,monospace"

c600 = VectorFont(os.path.join(FONT_DIR, "Cinzel-600.ttf"))
c700 = VectorFont(os.path.join(FONT_DIR, "Cinzel-700.ttf"))


def build_player_card():
    rows = [
        ("CLASS", "Developer &amp; AI Researcher", "#e6edf3"),
        ("SUBCLASS", "Artist  •  Gamer", "#e6edf3"),
        ("FOCUS", "Computer Vision &amp; Digital Forensics", "#e6edf3"),
        ("LOADOUT", "Python · PyTorch · C · JS · PHP", "#e6edf3"),
        ("QUEST", "ForenFuse  &amp;  PrismNest", "#c4b5fd"),
    ]
    stat_svg = []
    for idx, (k, v, col) in enumerate(rows):
        y = 80 + idx * 26
        stat_svg.append(c600.to_path(k, 540, y, 10.2, "#7d8590", letter_spacing=1.1))
        stat_svg.append(f'<text x="634" y="{y}" fill="{col}" font-family="{UI_FONT}" font-size="12.8" font-weight="500">{v}</text>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="236" viewBox="0 0 900 236" role="img" aria-label="Prioraj Sinha — @prioraj // Voidborn Player Profile">
  <defs>
    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0a0e1a"/>
      <stop offset="55%" stop-color="#0d1117"/>
      <stop offset="100%" stop-color="#131129"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00e5ff" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#2a3354" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#6e2cf4" stop-opacity="0.65"/>
    </linearGradient>
    <radialGradient id="glowLeft" cx="12%" cy="18%" r="45%">
      <stop offset="0%" stop-color="#00e5ff" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#00e5ff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowRight" cx="88%" cy="85%" r="45%">
      <stop offset="0%" stop-color="#6e2cf4" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#6e2cf4" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M 28 0 L 0 0 0 28" fill="none" stroke="#8b949e" stroke-width="0.5" stroke-opacity="0.06"/>
    </pattern>
    <clipPath id="cardClip">
      <path d="M 18 1 L 882 1 L 899 18 L 899 218 L 882 235 L 18 235 L 1 218 L 1 18 Z"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="900" height="236" fill="url(#cardBg)"/>
    <rect width="900" height="236" fill="url(#grid)"/>
    <rect width="900" height="236" fill="url(#glowLeft)"/>
    <rect width="900" height="236" fill="url(#glowRight)"/>
  </g>
  <path d="M 18 1 L 882 1 L 899 18 L 899 218 L 882 235 L 18 235 L 1 218 L 1 18 Z" fill="none" stroke="url(#borderGrad)" stroke-width="1.4"/>
  <path d="M 1 42 L 1 18 L 18 1 L 52 1" fill="none" stroke="#00e5ff" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 899 194 L 899 218 L 882 235 L 848 235" fill="none" stroke="#6e2cf4" stroke-width="2.2" stroke-linecap="round"/>

  <!-- Top bar -->
  <polygon points="34,26 39,21 44,26 39,31" fill="#00e5ff"/>
  {c700.to_path("PLAYER PROFILE", 53, 30, 11.5, "#00e5ff", letter_spacing=2.2)}
  <circle cx="754" cy="26" r="4" fill="#3fb950">
    <animate attributeName="opacity" values="1;0.5;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="754" cy="26" r="4" fill="none" stroke="#3fb950" stroke-width="1.2">
    <animate attributeName="r" values="4;10" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.7;0" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="768" y="30" fill="#9da7b3" font-family="{MONO_FONT}" font-size="10.8" letter-spacing="1.1">STATUS: ONLINE</text>

  <line x1="30" y1="45" x2="870" y2="45" stroke="#2d3748" stroke-width="1" stroke-opacity="0.7"/>

  <!-- Left identity -->
  {c700.to_path("PRIORAJ SINHA", 34, 93, 31, "#f0f6fc", letter_spacing=2.1)}
  {c600.to_path("@PRIORAJ  //  VOIDBORN", 35, 118, 11.2, "#00e5ff", letter_spacing=1.6)}
  <text x="35" y="146" fill="#9da7b3" font-family="{UI_FONT}" font-size="13.5">Building vision models, web apps, and dark-mode interfaces.</text>

  <g font-family="{UI_FONT}" font-size="10" font-weight="600" letter-spacing="0.9">
    <rect x="34" y="164" width="114" height="24" rx="5" fill="#00e5ff" fill-opacity="0.1" stroke="#00e5ff" stroke-opacity="0.45" stroke-width="1"/>
    <text x="91" y="179.5" text-anchor="middle" fill="#67e8f9">CSE STUDENT</text>

    <rect x="157" y="164" width="120" height="24" rx="5" fill="#6e2cf4" fill-opacity="0.16" stroke="#6e2cf4" stroke-opacity="0.55" stroke-width="1"/>
    <text x="217" y="179.5" text-anchor="middle" fill="#c4b5fd">AI / CV &amp; WEB</text>

    <rect x="286" y="164" width="134" height="24" rx="5" fill="#38bdf8" fill-opacity="0.1" stroke="#818cf8" stroke-opacity="0.45" stroke-width="1"/>
    <text x="353" y="179.5" text-anchor="middle" fill="#a5b4fc">ARTIST • GAMER</text>
  </g>

  <line x1="514" y1="62" x2="514" y2="192" stroke="#2d3748" stroke-width="1" stroke-opacity="0.7" stroke-dasharray="3 4"/>

  <!-- Right stats -->
  {''.join(stat_svg)}

  <!-- Footer -->
  <line x1="30" y1="204" x2="870" y2="204" stroke="#2d3748" stroke-width="1" stroke-opacity="0.5"/>
  <text x="34" y="222" fill="#6e7681" font-family="{MONO_FONT}" font-size="9.8" letter-spacing="1">UID: 235229556  //  REGION: GITHUB  //  MODE: BUILD &amp; EXPLORE</text>

  <g transform="translate(808,214)">
    <rect x="0" y="0" width="12" height="5" rx="1" fill="#00e5ff">
      <animate attributeName="opacity" values="1;0.35;1" dur="2.8s" begin="0s" repeatCount="indefinite"/>
    </rect>
    <rect x="16" y="0" width="12" height="5" rx="1" fill="#00e5ff" fill-opacity="0.75">
      <animate attributeName="opacity" values="0.85;0.25;0.85" dur="2.8s" begin="0.35s" repeatCount="indefinite"/>
    </rect>
    <rect x="32" y="0" width="12" height="5" rx="1" fill="#6e2cf4" fill-opacity="0.9">
      <animate attributeName="opacity" values="0.95;0.3;0.95" dur="2.8s" begin="0.7s" repeatCount="indefinite"/>
    </rect>
    <rect x="48" y="0" width="12" height="5" rx="1" fill="#6e2cf4" fill-opacity="0.45">
      <animate attributeName="opacity" values="0.65;0.18;0.65" dur="2.8s" begin="1.05s" repeatCount="indefinite"/>
    </rect>
  </g>
</svg>
"""


def build_quest(is_ff):
    title = "FORENFUSE" if is_ff else "PRISMNEST"
    tag = "QUEST 01 // AI RESEARCH" if is_ff else "QUEST 02 // WEB APP"
    badge = "PRIVATE" if is_ff else "PUBLIC"
    accent = "#a78bfa" if is_ff else "#00e5ff"
    top_stroke = "#8b5cf6" if is_ff else "#00e5ff"
    bg_a = "#0d1020" if is_ff else "#09111f"
    bg_b = "#14102b" if is_ff else "#0f1526"
    bcol = "#6e2cf4" if is_ff else "#3fb950"
    btxt = "#c4b5fd" if is_ff else "#7ee787"
    delay = "0s" if is_ff else "1.2s"
    l1 = "Multi-branch feature fusion for image manipulation" if is_ff else "Creative social feed platform built for artists"
    l2 = "detection, pixel localization &amp; boundary prediction." if is_ff else "with Explore &amp; Following feeds, profiles &amp; auth."
    stack = "PyTorch  ·  ConvNeXtV2  ·  SwinV2  ·  DINOv2  ·  XAI" if is_ff else "PHP  ·  JavaScript  ·  HTML / CSS  ·  Firebase"
    pills = (
        [
            (22, 90, "89.4% ACC", "#00e5ff", "#67e8f9"),
            (119, 90, "96.1% AUC", "#6e2cf4", "#c4b5fd"),
            (216, 90, "41.8% IoU", "#38bdf8", "#7dd3fc"),
        ]
        if is_ff
        else [
            (22, 102, "SOCIAL FEED", "#00e5ff", "#67e8f9"),
            (131, 86, "PROFILES", "#6e2cf4", "#c4b5fd"),
            (224, 114, "OPEN SOURCE ↗", "#38bdf8", "#7dd3fc"),
        ]
    )
    pill_svgs = []
    for px, pw, pt, pbg, pfg in pills:
        pill_svgs.append(
            f'<rect x="{px}" y="128" width="{pw}" height="22" rx="4" fill="{pbg}" fill-opacity="0.11" stroke="{pbg}" stroke-opacity="0.38" stroke-width="0.9"/>'
            f'<text x="{px + pw / 2}" y="142.5" text-anchor="middle" fill="{pfg}" font-family="{MONO_FONT}" font-size="9.8" font-weight="600">{pt}</text>'
        )
    extra = f'<text x="315" y="142.5" fill="#6e7681" font-family="{MONO_FONT}" font-size="9.5">CASIA v2</text>' if is_ff else ""
    aria = "ForenFuse — Private AI Research Quest Card" if is_ff else "PrismNest — Open Source Web App Quest Card"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="436" height="196" viewBox="0 0 436 196" role="img" aria-label="{aria}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_a}"/>
      <stop offset="100%" stop-color="{bg_b}"/>
    </linearGradient>
    <linearGradient id="bd" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{top_stroke}" stop-opacity="0.68"/>
      <stop offset="55%" stop-color="#2a3354" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#6e2cf4" stop-opacity="0.45"/>
    </linearGradient>
    <radialGradient id="gl" cx="{'15%' if is_ff else '85%'}" cy="15%" r="55%">
      <stop offset="0%" stop-color="{top_stroke}" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="{top_stroke}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cl">
      <path d="M 14 1 L 422 1 L 435 14 L 435 182 L 422 195 L 14 195 L 1 182 L 1 14 Z"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cl)">
    <rect width="436" height="196" fill="url(#bg)"/>
    <rect width="436" height="196" fill="url(#gl)"/>
  </g>
  <path d="M 14 1 L 422 1 L 435 14 L 435 182 L 422 195 L 14 195 L 1 182 L 1 14 Z" fill="none" stroke="url(#bd)" stroke-width="1.3"/>
  <path d="M 1 32 L 1 14 L 14 1 L 36 1" fill="none" stroke="{top_stroke}" stroke-width="2" stroke-linecap="round"/>

  <polygon points="22,24 26,20 30,24 26,28" fill="{accent}">
    <animate attributeName="opacity" values="1;0.35;1" dur="3s" begin="{delay}" repeatCount="indefinite"/>
  </polygon>
  {c700.to_path(tag, 37, 28, 10, accent, letter_spacing=1.5)}

  <rect x="348" y="14" width="66" height="20" rx="4" fill="{bcol}" fill-opacity="0.16" stroke="{bcol}" stroke-opacity="0.5" stroke-width="1"/>
  <text x="381" y="27.5" text-anchor="middle" fill="{btxt}" font-family="{MONO_FONT}" font-size="9.5" font-weight="700" letter-spacing="1">{badge}</text>

  <line x1="22" y1="42" x2="414" y2="42" stroke="#2d3748" stroke-opacity="0.65" stroke-width="1"/>

  {c700.to_path(title, 22, 74, 21.5, "#f0f6fc", letter_spacing=1.8)}
  <g fill="#9da7b3" font-family="{UI_FONT}" font-size="12.5">
    <text x="22" y="96">{l1}</text>
    <text x="22" y="114">{l2}</text>
  </g>

  {''.join(pill_svgs)}
  {extra}

  <line x1="22" y1="162" x2="414" y2="162" stroke="#2d3748" stroke-opacity="0.5" stroke-width="1"/>
  <text x="22" y="180" fill="#8b949e" font-family="{MONO_FONT}" font-size="10" letter-spacing="0.4">{stack}</text>
</svg>
"""


def build_heading(text, accent="#00e5ff"):
    w = c700.measure(text, 14.5, 2.8)
    lx = 26 + w + 16
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="28" viewBox="0 0 900 28" role="img" aria-label="{text}">
  <defs>
    <linearGradient id="hg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.65"/>
      <stop offset="45%" stop-color="#2a3354" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#2a3354" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <polygon points="4,14 10,8 16,14 10,20" fill="{accent}"/>
  {c700.to_path(text, 26, 19.5, 14.5, "#e6edf3", letter_spacing=2.8)}
  <rect x="{lx:.1f}" y="13.5" width="{900 - lx:.1f}" height="1" fill="url(#hg)"/>
</svg>
"""


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    files = {
        "player-card.svg": build_player_card(),
        "quest-forenfuse.svg": build_quest(True),
        "quest-prismnest.svg": build_quest(False),
        "heading-loadout.svg": build_heading("LOADOUT", "#00e5ff"),
        "heading-builds.svg": build_heading("ACTIVE BUILDS", "#a78bfa"),
        "heading-stats.svg": build_heading("SERVER STATS", "#00e5ff"),
        "heading-comms.svg": build_heading("COMMS", "#a78bfa"),
    }
    for name, content in files.items():
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"WROTE {name} ({len(content.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()

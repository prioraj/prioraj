#!/usr/bin/env python3
"""Generate Viper (Valorant) HUD static SVGs with subtle animated hex mesh & smooth spline motion."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from svg_font import VectorFont

FONT_DIR = os.environ.get("FONT_DIR", os.path.join(HERE, "fonts"))
OUT_DIR = os.environ.get("OUT_DIR", HERE)
UI_FONT = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,Roboto,Helvetica,Arial,sans-serif"
MONO_FONT = "'Cascadia Code','JetBrains Mono',Consolas,ui-monospace,SFMono-Regular,Menlo,monospace"
EASE = 'calcMode="spline" keySplines="0.42 0 0.58 1;0.42 0 0.58 1"'
EASE_SWEEP = 'calcMode="spline" keySplines="0.4 0 0.2 1;0 0 1 1"'

c600 = VectorFont(os.path.join(FONT_DIR, "Cinzel-600.ttf"))
c700 = VectorFont(os.path.join(FONT_DIR, "Cinzel-700.ttf"))

HEX_PATTERN = """<pattern id="viperHex" width="60" height="34.64" patternUnits="userSpaceOnUse">
      <path d="M 10 0 L 30 0 L 40 17.32 L 30 34.64 L 10 34.64 L 0 17.32 Z M 40 17.32 L 60 17.32 M 60 17.32 L 70 0 M 60 17.32 L 70 34.64"
            fill="none" stroke="#e5e5e5" stroke-width="1.0" stroke-opacity="0.34"/>
    </pattern>"""


def build_player_card():
    rows = [
        ("CLASS", "Developer &amp; Game Creator", "#f5f5f5"),
        ("SUBCLASS", "Novelist  •  Guitarist  •  Gamer", "#f5f5f5"),
        ("FOCUS", "3D Graphics, Games &amp; Web", "#f5f5f5"),
        ("LOADOUT", "Python · JS · Three.js · C · PHP", "#f5f5f5"),
        ("QUEST", "VoidLink  &amp;  Elemental Sim", "#00ff66"),
    ]
    stat_svg = []
    for idx, (k, v, col) in enumerate(rows):
        y = 104 + idx * 34
        stat_svg.append(c600.to_path(k, 488, y, 12.2, "#b8b8b8", letter_spacing=1.2))
        stat_svg.append(
            f'<text x="596" y="{y}" fill="{col}" font-family="{UI_FONT}" font-size="14.5" font-weight="500">{v}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="306" viewBox="0 0 840 306" role="img" aria-label="Prioraj Sinha — @prioraj // Voidborn Player Profile">
  <defs>
    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#060606"/>
      <stop offset="55%" stop-color="#0c0c0c"/>
      <stop offset="100%" stop-color="#121212"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e5e5e5" stop-opacity="0.55"/>
      <stop offset="50%" stop-color="#2c2c2c" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#d4d4d4" stop-opacity="0.45"/>
    </linearGradient>
    <radialGradient id="glowLeft" cx="12%" cy="18%" r="48%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowRight" cx="88%" cy="85%" r="48%">
      <stop offset="0%" stop-color="#d4d4d4" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#d4d4d4" stop-opacity="0"/>
    </radialGradient>
    {HEX_PATTERN}
    <radialGradient id="hexMaskGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="1"/>
      <stop offset="45%" stop-color="#ffffff" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <mask id="hexMask">
      <rect width="840" height="306" fill="#000000"/>
      <circle cx="-120" cy="-60" r="290" fill="url(#hexMaskGrad)">
        <animate attributeName="cx" values="-120;960;960" keyTimes="0;0.64;1" dur="14.0s" begin="0s" calcMode="spline" keySplines="0.42 0 0.58 1;0 0 1 1" repeatCount="indefinite"/>
        <animate attributeName="cy" values="-60;370;370" keyTimes="0;0.64;1" dur="14.0s" begin="0s" calcMode="spline" keySplines="0.42 0 0.58 1;0 0 1 1" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.12;0.52;0.66;1" dur="14.0s" begin="0s" repeatCount="indefinite"/>
      </circle>
    </mask>
    <clipPath id="cardClip">
      <path d="M 18 1 L 822 1 L 839 18 L 839 288 L 822 305 L 18 305 L 1 288 L 1 18 Z"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="840" height="306" fill="url(#cardBg)"/>
    <rect width="840" height="306" fill="url(#viperHex)" mask="url(#hexMask)"/>
    <rect width="840" height="306" fill="url(#glowLeft)">
      <animate attributeName="opacity" values="0.65;1;0.65" dur="5.6s" {EASE} repeatCount="indefinite"/>
    </rect>
    <rect width="840" height="306" fill="url(#glowRight)">
      <animate attributeName="opacity" values="1;0.65;1" dur="6.2s" {EASE} repeatCount="indefinite"/>
    </rect>
  </g>
  <path d="M 18 1 L 822 1 L 839 18 L 839 288 L 822 305 L 18 305 L 1 288 L 1 18 Z" fill="none" stroke="url(#borderGrad)" stroke-width="1.5"/>
  <path d="M 1 48 L 1 18 L 18 1 L 58 1" fill="none" stroke="#00ff66" stroke-width="2.5" stroke-linecap="round">
    <animate attributeName="stroke-opacity" values="1;0.65;1" dur="4.2s" {EASE} repeatCount="indefinite"/>
  </path>
  <path d="M 839 258 L 839 288 L 822 305 L 782 305" fill="none" stroke="#00ff66" stroke-width="2.5" stroke-linecap="round">
    <animate attributeName="stroke-opacity" values="0.65;1;0.65" dur="4.2s" {EASE} repeatCount="indefinite"/>
  </path>

  <polygon points="32,31 38,25 44,31 38,37" fill="#00ff66"/>
  {c700.to_path("PLAYER PROFILE", 55, 36, 14, "#00ff66", letter_spacing=2.2)}
  <circle cx="670" cy="31" r="4.5" fill="#00ff66">
    <animate attributeName="opacity" values="1;0.55;1" dur="2.6s" {EASE} repeatCount="indefinite"/>
  </circle>
  <circle cx="670" cy="31" r="4.5" fill="none" stroke="#00ff66" stroke-width="1.3">
    <animate attributeName="r" values="4.5;11.5" dur="2.6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.72;0" dur="2.6s" repeatCount="indefinite"/>
  </circle>
  <text x="686" y="36" fill="#d4d4d4" font-family="{MONO_FONT}" font-size="13" letter-spacing="1">STATUS: ONLINE</text>

  <line x1="28" y1="56" x2="812" y2="56" stroke="#383838" stroke-width="1.2"/>

  {c700.to_path("PRIORAJ SINHA", 32, 114, 34, "#f5f5f5", letter_spacing=2.0)}
  {c600.to_path("@PRIORAJ  //  VOIDBORN", 34, 144, 13.5, "#a3a3a3", letter_spacing=1.6)}
  <text x="34" y="180" fill="#d4d4d4" font-family="{UI_FONT}" font-size="15.5">Building 3D graphics, indie games,</text>
  <text x="34" y="203" fill="#d4d4d4" font-family="{UI_FONT}" font-size="15.5">handy tools, and dark-mode interfaces.</text>

  <g font-family="{UI_FONT}" font-size="12" font-weight="600" letter-spacing="0.8">
    <rect x="32" y="220" width="128" height="30" rx="6" fill="#ffffff" fill-opacity="0.06" stroke="#525252" stroke-opacity="0.75" stroke-width="1"/>
    <text x="96" y="239.5" text-anchor="middle" fill="#b8b8b8">3D &amp; GAME DEV</text>

    <rect x="169" y="220" width="132" height="30" rx="6" fill="#ffffff" fill-opacity="0.06" stroke="#525252" stroke-opacity="0.75" stroke-width="1"/>
    <text x="235" y="239.5" text-anchor="middle" fill="#e5e5e5">WEB &amp; TOOLS</text>

    <rect x="310" y="220" width="146" height="30" rx="6" fill="#ffffff" fill-opacity="0.06" stroke="#525252" stroke-opacity="0.75" stroke-width="1"/>
    <text x="383" y="239.5" text-anchor="middle" fill="#e5e5e5">GAMER • WRITER</text>
  </g>

  <line x1="468" y1="74" x2="468" y2="250" stroke="#2c2c2c" stroke-width="1.2" stroke-dasharray="4 5"/>

  {''.join(stat_svg)}

  <line x1="28" y1="266" x2="812" y2="266" stroke="#2c2c2c" stroke-width="1"/>
  <text x="32" y="288" fill="#9e9e9e" font-family="{MONO_FONT}" font-size="12" letter-spacing="0.8">UID: 235229556  //  REGION: GITHUB  //  MODE: BUILD &amp; EXPLORE</text>

  <g transform="translate(744,279)">
    <rect x="0" y="0" width="14" height="6" rx="1.5" fill="#00ff66">
      <animate attributeName="opacity" values="1;0.45;1" dur="3.4s" begin="0s" {EASE} repeatCount="indefinite"/>
    </rect>
    <rect x="18" y="0" width="14" height="6" rx="1.5" fill="#d4d4d4" fill-opacity="0.65">
      <animate attributeName="opacity" values="0.9;0.35;0.9" dur="3.4s" begin="0.4s" {EASE} repeatCount="indefinite"/>
    </rect>
    <rect x="36" y="0" width="14" height="6" rx="1.5" fill="#737373" fill-opacity="0.55">
      <animate attributeName="opacity" values="0.9;0.35;0.9" dur="3.4s" begin="0.8s" {EASE} repeatCount="indefinite"/>
    </rect>
    <rect x="54" y="0" width="14" height="6" rx="1.5" fill="#404040" fill-opacity="0.55">
      <animate attributeName="opacity" values="0.7;0.25;0.7" dur="3.4s" begin="1.2s" {EASE} repeatCount="indefinite"/>
    </rect>
  </g>
</svg>
"""


def build_quest(cfg):
    title = cfg["title"]
    tag = cfg["tag"]
    badge = cfg["badge"]
    accent = cfg["accent"]
    top_stroke = cfg["top_stroke"]
    bg_a = cfg["bg_a"]
    bg_b = cfg["bg_b"]
    bcol = cfg["bcol"]
    btxt = cfg["btxt"]
    sweep_begin = cfg["sweep_begin"]
    l1 = cfg["l1"]
    l2 = cfg["l2"]
    stack = cfg["stack"]
    pills = cfg["pills"]
    glow_cx = cfg["glow_cx"]
    aria = cfg["aria"]
    pill_svgs = [
        f'<rect x="{px}" y="178" width="{pw}" height="30" rx="5" fill="#ffffff" fill-opacity="0.05" stroke="#454545" stroke-opacity="0.85" stroke-width="1"/>'
        f'<text x="{px + pw / 2}" y="198" text-anchor="middle" fill="{pfg}" font-family="{MONO_FONT}" font-size="12" font-weight="600">{pt}</text>'
        for px, pw, pt, pbg, pfg in pills
    ]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="412" height="270" viewBox="0 0 412 270" role="img" aria-label="{aria}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_a}"/>
      <stop offset="100%" stop-color="{bg_b}"/>
    </linearGradient>
    <linearGradient id="bd" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{top_stroke}" stop-opacity="0.72"/>
      <stop offset="55%" stop-color="#2c2c2c" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#525252" stop-opacity="0.5"/>
    </linearGradient>
    <radialGradient id="gl" cx="{glow_cx}" cy="15%" r="55%">
      <stop offset="0%" stop-color="{top_stroke}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{top_stroke}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cl">
      <path d="M 14 1 L 398 1 L 411 14 L 411 256 L 398 269 L 14 269 L 1 256 L 1 14 Z"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cl)">
    <rect width="412" height="270" fill="url(#bg)"/>
    <rect width="412" height="270" fill="url(#gl)">
      <animate attributeName="opacity" values="0.65;1;0.65" dur="5.6s" begin="{sweep_begin}" {EASE} repeatCount="indefinite"/>
    </rect>
    <rect x="-140" y="0" width="90" height="270" fill="#ffffff" fill-opacity="0.03" transform="skewX(-18)">
      <animate attributeName="x" values="-140;560;560" keyTimes="0;0.36;1" dur="8.0s" begin="{sweep_begin}" {EASE_SWEEP} repeatCount="indefinite"/>
    </rect>
  </g>
  <path d="M 14 1 L 398 1 L 411 14 L 411 256 L 398 269 L 14 269 L 1 256 L 1 14 Z" fill="none" stroke="url(#bd)" stroke-width="1.4"/>
  <path d="M 1 36 L 1 14 L 14 1 L 42 1" fill="none" stroke="{top_stroke}" stroke-width="2.2" stroke-linecap="round">
    <animate attributeName="stroke-opacity" values="1;0.6;1" dur="4.4s" begin="{sweep_begin}" {EASE} repeatCount="indefinite"/>
  </path>

  <polygon points="24,29 29,24 34,29 29,34" fill="{accent}"/>
  {c700.to_path(tag, 42, 34, 12.2, accent, letter_spacing=1.3)}

  <rect x="308" y="16" width="80" height="26" rx="5" fill="#ffffff" fill-opacity="0.06" stroke="{bcol}" stroke-opacity="0.55" stroke-width="1"/>
  <text x="348" y="33.5" text-anchor="middle" fill="{btxt}" font-family="{MONO_FONT}" font-size="11.5" font-weight="700" letter-spacing="0.8">{badge}</text>

  <line x1="24" y1="54" x2="388" y2="54" stroke="#383838" stroke-width="1.2"/>

  {c700.to_path(title, 24, 96, 26, "#f5f5f5", letter_spacing=1.8)}
  <g fill="#d4d4d4" font-family="{UI_FONT}" font-size="15.5">
    <text x="24" y="130">{l1}</text>
    <text x="24" y="155">{l2}</text>
  </g>

  {''.join(pill_svgs)}

  <line x1="24" y1="226" x2="388" y2="226" stroke="#2c2c2c" stroke-width="1"/>
  <text x="24" y="250" fill="#c7c7c7" font-family="{MONO_FONT}" font-size="12.2" letter-spacing="0.3">{stack}</text>
</svg>
"""


QUESTS = {
    "quest-voidlink.svg": {
        "title": "VOIDLINK",
        "tag": "QUEST 01 // SYSTEMS",
        "badge": "PUBLIC",
        "accent": "#00ff66",
        "top_stroke": "#00ff66",
        "bg_a": "#060606",
        "bg_b": "#101010",
        "bcol": "#00ff66",
        "btxt": "#00ff66",
        "sweep_begin": "0s",
        "glow_cx": "15%",
        "l1": "LAN remote desktop, system monitor &amp;",
        "l2": "chunked file transfer for Win &amp; Android.",
        "stack": "Python · Java · DXGI · OpenCV · Camera2",
        "pills": [
            (24, 126, "REMOTE DESK", "#00ff66", "#b8b8b8"),
            (158, 108, "TLS PIN", "#d4d4d4", "#e5e5e5"),
            (274, 114, "OPEN SRC ↗", "#d4d4d4", "#e5e5e5"),
        ],
        "aria": "VoidLink — Public LAN Remote Desktop &amp; File Transfer Quest Card",
    },
    "quest-elemental.svg": {
        "title": "ELEMENTAL SIM",
        "tag": "QUEST 02 // 3D GRAPHICS",
        "badge": "PUBLIC",
        "accent": "#00ff66",
        "top_stroke": "#00ff66",
        "bg_a": "#070707",
        "bg_b": "#121212",
        "bcol": "#00ff66",
        "btxt": "#00ff66",
        "sweep_begin": "2.4s",
        "glow_cx": "85%",
        "l1": "Interactive 3D elemental reaction",
        "l2": "simulator rendered in real-time WebGL2.",
        "stack": "JavaScript · Three.js · Vite · Electron",
        "pills": [
            (24, 108, "THREE.JS", "#00ff66", "#b8b8b8"),
            (140, 102, "WEBGL2", "#d4d4d4", "#e5e5e5"),
            (250, 138, "OPEN SRC ↗", "#d4d4d4", "#e5e5e5"),
        ],
        "aria": "Elemental Reaction Simulator — Public 3D WebGL2 Quest Card",
    },
    "quest-forenfuse.svg": {
        "title": "FORENFUSE",
        "tag": "QUEST 03 // RESEARCH",
        "badge": "PRIVATE",
        "accent": "#a3a3a3",
        "top_stroke": "#525252",
        "bg_a": "#070707",
        "bg_b": "#121212",
        "bcol": "#525252",
        "btxt": "#a3a3a3",
        "sweep_begin": "4.2s",
        "glow_cx": "15%",
        "l1": "Multi-branch feature fusion for image",
        "l2": "manipulation detection &amp; localization.",
        "stack": "PyTorch · ConvNeXtV2 · SwinV2 · DINOv2",
        "pills": [
            (24, 108, "89.4% ACC", "#00ff66", "#b8b8b8"),
            (140, 108, "96.1% AUC", "#d4d4d4", "#e5e5e5"),
            (256, 108, "41.8% IoU", "#d4d4d4", "#e5e5e5"),
        ],
        "aria": "ForenFuse — Private AI Research Quest Card",
    },
    "quest-prismnest.svg": {
        "title": "PRISMNEST",
        "tag": "QUEST 04 // WEB APP",
        "badge": "PRIVATE",
        "accent": "#a3a3a3",
        "top_stroke": "#525252",
        "bg_a": "#060606",
        "bg_b": "#101010",
        "bcol": "#525252",
        "btxt": "#a3a3a3",
        "sweep_begin": "6.0s",
        "glow_cx": "85%",
        "l1": "Creative social feed platform built",
        "l2": "for artists with feeds, profiles &amp; auth.",
        "stack": "PHP · JavaScript · HTML/CSS · Firebase",
        "pills": [
            (24, 118, "SOCIAL FEED", "#00ff66", "#b8b8b8"),
            (150, 102, "PROFILES", "#d4d4d4", "#e5e5e5"),
            (260, 126, "FIREBASE", "#d4d4d4", "#e5e5e5"),
        ],
        "aria": "PrismNest — Private Social Feed Web App Quest Card",
    },
}


def build_heading(text, accent="#00ff66", delay="0s"):
    w = c700.measure(text, 18.5, 3.0)
    pill_w = 34 + w + 18
    lx = pill_w + 14
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="36" viewBox="0 0 840 36" role="img" aria-label="{text}">
  <defs>
    <linearGradient id="hg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.75"/>
      <stop offset="45%" stop-color="#2c2c2c" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#2c2c2c" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glint" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{accent}" stop-opacity="1"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="hlClip"><rect x="{lx:.1f}" y="15" width="{840 - lx:.1f}" height="6"/></clipPath>
  </defs>
  <rect x="0.75" y="1.75" width="{pill_w:.1f}" height="32.5" rx="6" fill="#0a0a0a" stroke="#383838" stroke-width="1.2"/>
  <polygon points="10,18 17,11 24,18 17,25" fill="{accent}"/>
  {c700.to_path(text, 36, 24.5, 18.5, "#f5f5f5", letter_spacing=3.0)}
  <rect x="{lx:.1f}" y="17.5" width="{840 - lx:.1f}" height="1.4" fill="url(#hg)"/>
  <g clip-path="url(#hlClip)">
    <rect x="{lx - 100:.1f}" y="16.8" width="100" height="2.8" rx="1.4" fill="url(#glint)">
      <animate attributeName="x" values="{lx - 100:.1f};840;840" keyTimes="0;0.34;1" dur="6.2s" begin="{delay}" {EASE_SWEEP} repeatCount="indefinite"/>
    </rect>
  </g>
</svg>
"""


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    files = {
        "player-card.svg": build_player_card(),
        "heading-loadout.svg": build_heading("LOADOUT", "#00ff66", "0s"),
        "heading-builds.svg": build_heading("ACTIVE BUILDS", "#00ff66", "1.4s"),
        "heading-stats.svg": build_heading("SERVER STATS", "#00ff66", "2.8s"),
        "heading-comms.svg": build_heading("COMMS", "#00ff66", "4.2s"),
    }
    for name, cfg in QUESTS.items():
        files[name] = build_quest(cfg)
    for name, content in files.items():
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"WROTE {name} ({len(content.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()

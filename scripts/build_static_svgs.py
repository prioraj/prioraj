#!/usr/bin/env python3
"""Generate spacious, naturally readable emerald-green Voidborn HUD SVGs using Cinzel vector paths."""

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
        ("CLASS", "Developer &amp; AI Researcher", "#f0f5f1"),
        ("SUBCLASS", "Artist  •  Gamer", "#f0f5f1"),
        ("FOCUS", "Computer Vision &amp; Forensics", "#f0f5f1"),
        ("LOADOUT", "Python · PyTorch · C · JS · PHP", "#f0f5f1"),
        ("QUEST", "ForenFuse  &amp;  PrismNest", "#5ef08e"),
    ]
    stat_svg = []
    for idx, (k, v, col) in enumerate(rows):
        y = 104 + idx * 34
        stat_svg.append(c600.to_path(k, 488, y, 12.2, "#72f29c", letter_spacing=1.2))
        stat_svg.append(
            f'<text x="598" y="{y}" fill="{col}" font-family="{UI_FONT}" font-size="15.2" font-weight="500">{v}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="306" viewBox="0 0 840 306" role="img" aria-label="Prioraj Sinha — @prioraj // Voidborn Player Profile">
  <defs>
    <linearGradient id="cardBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070908"/>
      <stop offset="55%" stop-color="#0b0e0c"/>
      <stop offset="100%" stop-color="#111914"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00ff66" stop-opacity="0.65"/>
      <stop offset="50%" stop-color="#1e3326" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#12b854" stop-opacity="0.7"/>
    </linearGradient>
    <radialGradient id="glowLeft" cx="12%" cy="18%" r="45%">
      <stop offset="0%" stop-color="#1fd660" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#1fd660" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glowRight" cx="88%" cy="85%" r="45%">
      <stop offset="0%" stop-color="#12b854" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#12b854" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#22e56b" stroke-width="0.5" stroke-opacity="0.06"/>
    </pattern>
    <clipPath id="cardClip">
      <path d="M 18 1 L 822 1 L 839 18 L 839 288 L 822 305 L 18 305 L 1 288 L 1 18 Z"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cardClip)">
    <rect width="840" height="306" fill="url(#cardBg)"/>
    <rect width="840" height="306" fill="url(#grid)"/>
    <rect width="840" height="306" fill="url(#glowLeft)">
      <animate attributeName="opacity" values="0.65;1;0.65" dur="5.2s" repeatCount="indefinite"/>
    </rect>
    <rect width="840" height="306" fill="url(#glowRight)">
      <animate attributeName="opacity" values="1;0.6;1" dur="5.8s" repeatCount="indefinite"/>
    </rect>
    <rect x="0" y="-40" width="840" height="38" fill="#00ff66" fill-opacity="0.045">
      <animate attributeName="y" values="-40;320" dur="6.8s" repeatCount="indefinite"/>
    </rect>
  </g>
  <path d="M 18 1 L 822 1 L 839 18 L 839 288 L 822 305 L 18 305 L 1 288 L 1 18 Z" fill="none" stroke="url(#borderGrad)" stroke-width="1.5"/>
  <path d="M 1 48 L 1 18 L 18 1 L 58 1" fill="none" stroke="#00ff66" stroke-width="2.5" stroke-linecap="round"><animate attributeName="stroke-opacity" values="1;0.45;1" dur="3.2s" repeatCount="indefinite"/></path>
  <path d="M 839 258 L 839 288 L 822 305 L 782 305" fill="none" stroke="#00ff66" stroke-width="2.5" stroke-linecap="round"><animate attributeName="stroke-opacity" values="0.45;1;0.45" dur="3.2s" repeatCount="indefinite"/></path>

  <polygon points="32,31 38,25 44,31 38,37" fill="#00ff66"><animate attributeName="opacity" values="1;0.3;1" dur="2.6s" repeatCount="indefinite"/></polygon>
  {c700.to_path("PLAYER PROFILE", 55, 36, 14, "#00ff66", letter_spacing=2.2)}
  <circle cx="670" cy="31" r="4.5" fill="#00ff66">
    <animate attributeName="opacity" values="1;0.45;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <circle cx="670" cy="31" r="4.5" fill="none" stroke="#00ff66" stroke-width="1.3">
    <animate attributeName="r" values="4.5;11" dur="2.4s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.7;0" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text x="686" y="36" fill="#b8f5cc" font-family="{MONO_FONT}" font-size="13" letter-spacing="1">STATUS: ONLINE</text>

  <line x1="28" y1="56" x2="812" y2="56" stroke="#1e3326" stroke-width="1.2"/>

  {c700.to_path("PRIORAJ SINHA", 32, 114, 34, "#f0f5f1", letter_spacing=2.0)}
  {c600.to_path("@PRIORAJ  //  VOIDBORN", 34, 144, 13.5, "#22e56b", letter_spacing=1.6)}
  <text x="34" y="180" fill="#cbd5e1" font-family="{UI_FONT}" font-size="15.5">Building vision models, web apps,</text>
  <text x="34" y="203" fill="#cbd5e1" font-family="{UI_FONT}" font-size="15.5">and dark-mode interfaces.</text>

  <g font-family="{UI_FONT}" font-size="12" font-weight="600" letter-spacing="0.8">
    <rect x="32" y="220" width="128" height="30" rx="6" fill="#1fd660" fill-opacity="0.12" stroke="#00ff66" stroke-opacity="0.5" stroke-width="1"><animate attributeName="stroke-opacity" values="0.35;0.95;0.35" dur="4s" begin="0s" repeatCount="indefinite"/></rect>
    <text x="96" y="239.5" text-anchor="middle" fill="#72f29c">CSE STUDENT</text>

    <rect x="169" y="220" width="132" height="30" rx="6" fill="#12b854" fill-opacity="0.14" stroke="#22e56b" stroke-opacity="0.5" stroke-width="1"><animate attributeName="stroke-opacity" values="0.35;0.95;0.35" dur="4s" begin="1.3s" repeatCount="indefinite"/></rect>
    <text x="235" y="239.5" text-anchor="middle" fill="#5ef08e">AI / CV &amp; WEB</text>

    <rect x="310" y="220" width="146" height="30" rx="6" fill="#0c8c3f" fill-opacity="0.16" stroke="#5cff8a" stroke-opacity="0.45" stroke-width="1"><animate attributeName="stroke-opacity" values="0.35;0.95;0.35" dur="4s" begin="2.6s" repeatCount="indefinite"/></rect>
    <text x="383" y="239.5" text-anchor="middle" fill="#98f7b8">ARTIST • GAMER</text>
  </g>

  <line x1="468" y1="74" x2="468" y2="250" stroke="#1e3326" stroke-width="1.2" stroke-dasharray="4 5"/>

  {''.join(stat_svg)}

  <line x1="28" y1="266" x2="812" y2="266" stroke="#1e3326" stroke-width="1"/>
  <text x="32" y="288" fill="#6d8074" font-family="{MONO_FONT}" font-size="12" letter-spacing="0.8">UID: 235229556  //  REGION: GITHUB  //  MODE: BUILD &amp; EXPLORE</text>

  <g transform="translate(744,279)">
    <rect x="0" y="0" width="14" height="6" rx="1.5" fill="#00ff66">
      <animate attributeName="opacity" values="1;0.35;1" dur="2.8s" begin="0s" repeatCount="indefinite"/>
    </rect>
    <rect x="18" y="0" width="14" height="6" rx="1.5" fill="#22e56b" fill-opacity="0.85">
      <animate attributeName="opacity" values="0.85;0.25;0.85" dur="2.8s" begin="0.35s" repeatCount="indefinite"/>
    </rect>
    <rect x="36" y="0" width="14" height="6" rx="1.5" fill="#12b854" fill-opacity="0.9">
      <animate attributeName="opacity" values="0.95;0.3;0.95" dur="2.8s" begin="0.7s" repeatCount="indefinite"/>
    </rect>
    <rect x="54" y="0" width="14" height="6" rx="1.5" fill="#0c8c3f" fill-opacity="0.6">
      <animate attributeName="opacity" values="0.65;0.18;0.65" dur="2.8s" begin="1.05s" repeatCount="indefinite"/>
    </rect>
  </g>
</svg>
"""


def build_quest(is_ff):
    title = "FORENFUSE" if is_ff else "PRISMNEST"
    tag = "QUEST 01 // RESEARCH" if is_ff else "QUEST 02 // WEB APP"
    badge = "PRIVATE" if is_ff else "PUBLIC"
    accent = "#22e56b" if is_ff else "#00ff66"
    top_stroke = "#12b854" if is_ff else "#00ff66"
    bg_a = "#080b09" if is_ff else "#070a08"
    bg_b = "#111914" if is_ff else "#0f1511"
    bcol = "#12b854" if is_ff else "#1fd660"
    btxt = "#b8f5cc" if is_ff else "#c8facc"
    delay = "0s" if is_ff else "1.2s"
    l1 = "Multi-branch feature fusion for image" if is_ff else "Creative social feed platform built"
    l2 = "manipulation detection &amp; localization." if is_ff else "for artists with feeds, profiles &amp; auth."
    stack = "PyTorch · ConvNeXtV2 · SwinV2 · DINOv2" if is_ff else "PHP · JavaScript · HTML/CSS · Firebase"
    pills = (
        [
            (24, 108, "89.4% ACC", "#00ff66", "#72f29c"),
            (140, 108, "96.1% AUC", "#12b854", "#5ef08e"),
            (256, 108, "41.8% IoU", "#5cff8a", "#98f7b8"),
        ]
        if is_ff
        else [
            (24, 118, "SOCIAL FEED", "#00ff66", "#72f29c"),
            (150, 102, "PROFILES", "#12b854", "#5ef08e"),
            (260, 126, "OPEN SRC ↗", "#5cff8a", "#98f7b8"),
        ]
    )
    pill_svgs = []
    for px, pw, pt, pbg, pfg in pills:
        pill_svgs.append(
            f'<rect x="{px}" y="178" width="{pw}" height="30" rx="5" fill="{pbg}" fill-opacity="0.12" stroke="{pbg}" stroke-opacity="0.45" stroke-width="1"/>'
            f'<text x="{px + pw / 2}" y="198" text-anchor="middle" fill="{pfg}" font-family="{MONO_FONT}" font-size="12" font-weight="600">{pt}</text>'
        )
    sub_note = f'<text x="386" y="198" text-anchor="end" fill="#6d8074" font-family="{MONO_FONT}" font-size="10.5"></text>'
    aria = "ForenFuse — Private AI Research Quest Card" if is_ff else "PrismNest — Open Source Web App Quest Card"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="412" height="270" viewBox="0 0 412 270" role="img" aria-label="{aria}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg_a}"/>
      <stop offset="100%" stop-color="{bg_b}"/>
    </linearGradient>
    <linearGradient id="bd" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{top_stroke}" stop-opacity="0.72"/>
      <stop offset="55%" stop-color="#1e3326" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#1fd660" stop-opacity="0.45"/>
    </linearGradient>
    <radialGradient id="gl" cx="{'15%' if is_ff else '85%'}" cy="15%" r="55%">
      <stop offset="0%" stop-color="{top_stroke}" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="{top_stroke}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cl">
      <path d="M 14 1 L 398 1 L 411 14 L 411 256 L 398 269 L 14 269 L 1 256 L 1 14 Z"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cl)">
    <rect width="412" height="270" fill="url(#bg)"/>
    <rect width="412" height="270" fill="url(#gl)">
      <animate attributeName="opacity" values="0.65;1;0.65" dur="5.0s" begin="{delay}" repeatCount="indefinite"/>
    </rect>
    <rect x="-120" y="0" width="90" height="270" fill="#00ff66" fill-opacity="0.045" transform="skewX(-18)">
      <animate attributeName="x" values="-140;560" dur="6.4s" begin="{delay}" repeatCount="indefinite"/>
    </rect>
  </g>
  <path d="M 14 1 L 398 1 L 411 14 L 411 256 L 398 269 L 14 269 L 1 256 L 1 14 Z" fill="none" stroke="url(#bd)" stroke-width="1.4"/>
  <path d="M 1 36 L 1 14 L 14 1 L 42 1" fill="none" stroke="{top_stroke}" stroke-width="2.2" stroke-linecap="round"><animate attributeName="stroke-opacity" values="1;0.4;1" dur="3.4s" begin="{delay}" repeatCount="indefinite"/></path>

  <polygon points="24,29 29,24 34,29 29,34" fill="{accent}">
    <animate attributeName="opacity" values="1;0.35;1" dur="3s" begin="{delay}" repeatCount="indefinite"/>
  </polygon>
  {c700.to_path(tag, 42, 34, 12.2, accent, letter_spacing=1.3)}

  <rect x="308" y="16" width="80" height="26" rx="5" fill="{bcol}" fill-opacity="0.18" stroke="{bcol}" stroke-opacity="0.55" stroke-width="1"><animate attributeName="stroke-opacity" values="0.35;0.95;0.35" dur="3.2s" begin="{delay}" repeatCount="indefinite"/></rect>
  <text x="348" y="33.5" text-anchor="middle" fill="{btxt}" font-family="{MONO_FONT}" font-size="11.5" font-weight="700" letter-spacing="0.8">{badge}</text>

  <line x1="24" y1="54" x2="388" y2="54" stroke="#1e3326" stroke-width="1.2"/>

  {c700.to_path(title, 24, 96, 26, "#f0f5f1", letter_spacing=1.8)}
  <g fill="#cbd5e1" font-family="{UI_FONT}" font-size="15.5">
    <text x="24" y="130">{l1}</text>
    <text x="24" y="155">{l2}</text>
  </g>

  {''.join(pill_svgs)}
  {sub_note}

  <line x1="24" y1="226" x2="388" y2="226" stroke="#1e3326" stroke-width="1"/>
  <text x="24" y="250" fill="#72f29c" fill-opacity="0.85" font-family="{MONO_FONT}" font-size="12.2" letter-spacing="0.3">{stack}</text>
</svg>
"""


def build_heading(text, accent="#00ff66"):
    w = c700.measure(text, 18.5, 3.0)
    lx = 34 + w + 18
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="36" viewBox="0 0 840 36" role="img" aria-label="{text}">
  <defs>
    <linearGradient id="hg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.75"/>
      <stop offset="45%" stop-color="#1e3326" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#1e3326" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <clipPath id="hlClip"><rect x="{lx:.1f}" y="15" width="{840 - lx:.1f}" height="6"/></clipPath>
  <polygon points="4,18 12,10 20,18 12,26" fill="{accent}">
    <animate attributeName="opacity" values="1;0.35;1" dur="2.8s" repeatCount="indefinite"/>
  </polygon>
  {c700.to_path(text, 34, 24.5, 18.5, "#f0f5f1", letter_spacing=3.0)}
  <rect x="{lx:.1f}" y="17.5" width="{840 - lx:.1f}" height="1.4" fill="url(#hg)"/>
  <g clip-path="url(#hlClip)">
    <rect x="{lx - 90:.1f}" y="16.8" width="90" height="2.8" rx="1.4" fill="{accent}" fill-opacity="0.85">
      <animate attributeName="x" values="{lx - 90:.1f};840" dur="4.4s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;0.95;0.6;0" dur="4.4s" repeatCount="indefinite"/>
    </rect>
  </g>
</svg>
"""


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    files = {
        "player-card.svg": build_player_card(),
        "quest-forenfuse.svg": build_quest(True),
        "quest-prismnest.svg": build_quest(False),
        "heading-loadout.svg": build_heading("LOADOUT", "#00ff66"),
        "heading-builds.svg": build_heading("ACTIVE BUILDS", "#22e56b"),
        "heading-stats.svg": build_heading("SERVER STATS", "#00ff66"),
        "heading-comms.svg": build_heading("COMMS", "#22e56b"),
    }
    for name, content in files.items():
        path = os.path.join(OUT_DIR, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"WROTE {name} ({len(content.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()

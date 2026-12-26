#!/usr/bin/env python3
"""Generate refined Viper HUD stats & activity SVGs with hex mesh & spline-eased motion."""

from datetime import datetime, timezone
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from svg_font import VectorFont

FONT_DIR = os.environ.get("FONT_DIR", os.path.join(HERE, "fonts"))
c600 = VectorFont(os.path.join(FONT_DIR, "Cinzel-600.ttf"))
c700 = VectorFont(os.path.join(FONT_DIR, "Cinzel-700.ttf"))

UI_FONT = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,Roboto,Helvetica,Arial,sans-serif"
MONO_FONT = "'Cascadia Code','JetBrains Mono',Consolas,ui-monospace,SFMono-Regular,Menlo,monospace"
EASE = 'calcMode="spline" keySplines="0.42 0 0.58 1;0.42 0 0.58 1"'
EASE_SWEEP = 'calcMode="spline" keySplines="0.4 0 0.2 1;0 0 1 1"'

HEX_PATTERN = """<pattern id="viperHex" width="60" height="34.64" patternUnits="userSpaceOnUse">
      <path d="M 10 0 L 30 0 L 40 17.32 L 30 34.64 L 10 34.64 L 0 17.32 Z M 40 17.32 L 60 17.32 M 60 17.32 L 70 0 M 60 17.32 L 70 34.64"
            fill="none" stroke="#00ff66" stroke-width="1.1" stroke-opacity="0.68"/>
    </pattern>"""

USERNAME = os.environ.get("GH_USERNAME", "prioraj")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = os.environ.get("OUT_DIR", "assets")

EXCLUDED_LANGS = {"Jupyter Notebook"}
EXTRA_LANG_BYTES = {"C": 61748}

LANG_COLORS = {
    "Python": "#5cff8a",
    "JavaScript": "#eab308",
    "TypeScript": "#38bdf8",
    "PHP": "#a78bfa",
    "HTML": "#fb923c",
    "CSS": "#22e56b",
    "C": "#00ff66",
    "C++": "#f472b6",
    "Java": "#f59e0b",
    "Shell": "#72f29c",
}
DEFAULT_COLOR = "#9ca3af"

HEAT_COLORS = {
    0: "#111713",
    1: "#0a3d20",
    2: "#0c8c3f",
    3: "#1fd660",
    4: "#00ff66",
}


def api_get(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": f"{USERNAME}-profile-stats"}
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def api_graphql(query, variables=None):
    headers = {
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "User-Agent": f"{USERNAME}-profile-stats",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    body = {"query": query}
    if variables:
        body["variables"] = variables
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps(body).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_stats():
    user = api_get(f"https://api.github.com/users/{USERNAME}")
    repos = api_get(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")
    own_repos = [r for r in repos if not r.get("fork")]

    total_stars = sum(r.get("stargazers_count", 0) for r in own_repos)
    lang_bytes = {}
    for r in own_repos:
        try:
            langs = api_get(r["languages_url"])
        except Exception:
            langs = {}
        for k, v in langs.items():
            lang_bytes[k] = lang_bytes.get(k, 0) + v

    commits = prs = issues = total_contribs = 0
    weeks = []
    if TOKEN:
        gql = """
        query($login: String!) {
          user(login: $login) {
            contributionsCollection {
              totalCommitContributions
              restrictedContributionsCount
              totalPullRequestContributions
              totalIssueContributions
              contributionCalendar {
                totalContributions
                weeks {
                  contributionDays {
                    date
                    contributionCount
                    weekday
                  }
                }
              }
            }
          }
        }
        """
        try:
            data = api_graphql(gql, {"login": USERNAME}).get("data", {}).get("user", {})
            cc = data.get("contributionsCollection", {})
            commits = cc.get("totalCommitContributions", 0) + cc.get("restrictedContributionsCount", 0)
            prs = cc.get("totalPullRequestContributions", 0)
            issues = cc.get("totalIssueContributions", 0)
            cal = cc.get("contributionCalendar", {})
            total_contribs = cal.get("totalContributions", 0)
            weeks = cal.get("weeks", [])
        except Exception as e:
            print(f"GraphQL warning: {e}")

    return {
        "public_repos": user.get("public_repos", len(own_repos)),
        "followers": user.get("followers", 0),
        "stars": total_stars,
        "commits": commits,
        "prs": prs,
        "issues": issues,
        "total_contributions": total_contribs,
        "weeks": weeks,
        "lang_bytes": lang_bytes,
    }


def fmt(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def render_server_stats(stats, updated_str):
    tiles = [
        ("COMMITS", fmt(stats["commits"]), "#00ff66"),
        ("REPOS", fmt(stats["public_repos"]), "#5ef08e"),
        ("STARS", fmt(stats["stars"]), "#72f29c"),
        ("PULL REQ", fmt(stats["prs"]), "#22e56b"),
        ("ISSUES", fmt(stats["issues"]), "#5cff8a"),
        ("FOLLOWERS", fmt(stats["followers"]), "#f0f5f1"),
    ]
    tile_svgs = []
    for idx, (label, val, color) in enumerate(tiles):
        col = idx % 3
        row = idx // 3
        x = 22 + col * 126
        y = 70 + row * 80
        # Keep KPI tiles crisp & static for effortless reading; only COMMITS gets a subtle accent glow
        stroke = "#1e3326"
        border_el = f'<rect width="116" height="68" rx="8" fill="#0e1510" fill-opacity="0.88" stroke="{stroke}" stroke-width="1.1"/>'
        if idx == 0:
            border_el = (
                '<rect width="116" height="68" rx="8" fill="#0e1510" fill-opacity="0.88" stroke="#00ff66" stroke-width="1.1">'
                f'<animate attributeName="stroke-opacity" values="0.3;0.85;0.3" dur="4.2s" {EASE} repeatCount="indefinite"/>'
                '</rect>'
            )
        tile_svgs.append(
            f'<g transform="translate({x},{y})">'
            f'{border_el}'
            f'{c600.to_path(label, 58, 23, 10.5, "#72f29c", anchor="middle", letter_spacing=0.9)}'
            f'{c700.to_path(val, 58, 54, 24, color, anchor="middle", letter_spacing=0.8)}'
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="412" height="270" viewBox="0 0 412 270" role="img" aria-label="Prioraj Server Stats">
  <defs>
    <linearGradient id="bgSS" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070a08"/>
      <stop offset="100%" stop-color="#0f1511"/>
    </linearGradient>
    <linearGradient id="bdSS" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00ff66" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#12b854" stop-opacity="0.55"/>
    </linearGradient>
    <radialGradient id="hxMaskSSGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="1"/>
      <stop offset="45%" stop-color="#ffffff" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <mask id="hxMaskSS">
      <rect width="412" height="270" fill="#000000"/>
      <circle cx="500" cy="-70" r="200" fill="url(#hxMaskSSGrad)">
        <animate attributeName="cx" values="500;-90;-90" keyTimes="0;0.58;1" dur="8.0s" begin="0.6s" calcMode="spline" keySplines="0.42 0 0.58 1;0 0 1 1" repeatCount="indefinite"/>
        <animate attributeName="cy" values="-70;340;340" keyTimes="0;0.58;1" dur="8.0s" begin="0.6s" calcMode="spline" keySplines="0.42 0 0.58 1;0 0 1 1" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.1;0.48;0.6;1" dur="8.0s" begin="0.6s" repeatCount="indefinite"/>
      </circle>
    </mask>
    <clipPath id="clSS">
      <path d="M 14 1 L 398 1 L 411 14 L 411 256 L 398 269 L 14 269 L 1 256 L 1 14 Z"/>
    </clipPath>
  </defs>
  <g clip-path="url(#clSS)">
    <rect width="412" height="270" fill="url(#bgSS)"/>
    <rect width="412" height="270" fill="url(#viperHex)" mask="url(#hxMaskSS)"/>
  </g>
  <path d="M 14 1 L 398 1 L 411 14 L 411 256 L 398 269 L 14 269 L 1 256 L 1 14 Z" fill="none" stroke="url(#bdSS)" stroke-width="1.4"/>
  <path d="M 1 36 L 1 14 L 14 1 L 42 1" fill="none" stroke="#00ff66" stroke-width="2.2" stroke-linecap="round">
    <animate attributeName="stroke-opacity" values="1;0.6;1" dur="4.2s" {EASE} repeatCount="indefinite"/>
  </path>

  <polygon points="24,29 29,24 34,29 29,34" fill="#00ff66"/>
  {c700.to_path("SERVER STATS", 42, 34, 12.8, "#00ff66", letter_spacing=1.5)}
  <circle cx="326" cy="29" r="3.8" fill="#00ff66">
    <animate attributeName="opacity" values="1;0.55;1" dur="2.6s" {EASE} repeatCount="indefinite"/>
  </circle>
  <circle cx="326" cy="29" r="3.8" fill="none" stroke="#00ff66" stroke-width="1.2">
    <animate attributeName="r" values="3.8;10" dur="2.6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.72;0" dur="2.6s" repeatCount="indefinite"/>
  </circle>
  <text x="338" y="33.5" fill="#b8f5cc" font-family="{MONO_FONT}" font-size="11.5" letter-spacing="0.6">LIVE</text>
  <line x1="22" y1="52" x2="390" y2="52" stroke="#1e3326" stroke-width="1.2"/>

  {''.join(tile_svgs)}

  <line x1="22" y1="230" x2="390" y2="230" stroke="#1e3326" stroke-width="1"/>
  <text x="24" y="252" fill="#6d8074" font-family="{MONO_FONT}" font-size="11.5" letter-spacing="0.5">@{USERNAME}  //  GITHUB</text>
  <text x="388" y="252" text-anchor="end" fill="#6d8074" font-family="{MONO_FONT}" font-size="11.5">{updated_str}</text>
</svg>
"""


def render_top_langs(stats, updated_str):
    raw_langs = dict(stats.get("lang_bytes", {}))
    added_extra = []
    for k, v in EXTRA_LANG_BYTES.items():
        if k not in raw_langs:
            raw_langs[k] = v
            added_extra.append(k)
    filtered = {k: v for k, v in raw_langs.items() if k not in EXCLUDED_LANGS}
    source = filtered if filtered else raw_langs

    items = sorted(source.items(), key=lambda kv: kv[1], reverse=True)
    top = items[:6]
    total = sum(v for _, v in top) or 1

    bar_w = 364.0
    bx = 24.0
    segments = []
    for name, val in top:
        sw = max(3.0, (val / total) * bar_w)
        col = LANG_COLORS.get(name, DEFAULT_COLOR)
        segments.append(f'<rect x="{bx:.1f}" y="72" width="{sw:.1f}" height="14" fill="{col}"/>')
        bx += sw

    legend = []
    for idx, (name, val) in enumerate(top):
        pct = (val / total) * 100.0
        lx = 24 + (idx % 2) * 198
        ly = 122 + (idx // 2) * 34
        col = LANG_COLORS.get(name, DEFAULT_COLOR)
        short = name if len(name) <= 13 else name[:12] + "…"
        legend.append(
            f'<g transform="translate({lx},{ly})">'
            f'<circle cx="6" cy="-5" r="5.5" fill="{col}"/>'
            f'<text x="19" y="0" fill="#f0f5f1" font-family="{UI_FONT}" font-size="14.5" font-weight="500">{short}</text>'
            f'<text x="166" y="0" text-anchor="end" fill="#b8f5cc" font-family="{MONO_FONT}" font-size="13.5">{pct:.1f}%</text>'
            f"</g>"
        )

    if not top:
        legend.append(
            f'<text x="206" y="148" text-anchor="middle" fill="#6d8074" font-family="{MONO_FONT}" font-size="13">NO PUBLIC CODE YET</text>'
        )

    footer_left = f"PUBLIC + {'/'.join(added_extra)}" if added_extra else "PUBLIC CODE"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="412" height="270" viewBox="0 0 412 270" role="img" aria-label="Prioraj Top Languages">
  <defs>
    <linearGradient id="bgTL" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#080b09"/>
      <stop offset="100%" stop-color="#111914"/>
    </linearGradient>
    <linearGradient id="bdTL" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#12b854" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#00ff66" stop-opacity="0.55"/>
    </linearGradient>
    <linearGradient id="barShimmer" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="hxMaskTLGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="1"/>
      <stop offset="45%" stop-color="#ffffff" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <mask id="hxMaskTL">
      <rect width="412" height="270" fill="#000000"/>
      <circle cx="-90" cy="340" r="200" fill="url(#hxMaskTLGrad)">
        <animate attributeName="cx" values="-90;500;500" keyTimes="0;0.58;1" dur="8.0s" begin="3.4s" calcMode="spline" keySplines="0.42 0 0.58 1;0 0 1 1" repeatCount="indefinite"/>
        <animate attributeName="cy" values="340;-70;-70" keyTimes="0;0.58;1" dur="8.0s" begin="3.4s" calcMode="spline" keySplines="0.42 0 0.58 1;0 0 1 1" repeatCount="indefinite"/>
        <animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;0.1;0.48;0.6;1" dur="8.0s" begin="3.4s" repeatCount="indefinite"/>
      </circle>
    </mask>
    <clipPath id="clTL">
      <path d="M 14 1 L 398 1 L 411 14 L 411 256 L 398 269 L 14 269 L 1 256 L 1 14 Z"/>
    </clipPath>
    <clipPath id="barClip">
      <rect x="24" y="72" width="364" height="14" rx="7"/>
    </clipPath>
  </defs>
  <g clip-path="url(#clTL)">
    <rect width="412" height="270" fill="url(#bgTL)"/>
    <rect width="412" height="270" fill="url(#viperHex)" mask="url(#hxMaskTL)"/>
  </g>
  <path d="M 14 1 L 398 1 L 411 14 L 411 256 L 398 269 L 14 269 L 1 256 L 1 14 Z" fill="none" stroke="url(#bdTL)" stroke-width="1.4"/>
  <path d="M 1 36 L 1 14 L 14 1 L 42 1" fill="none" stroke="#12b854" stroke-width="2.2" stroke-linecap="round">
    <animate attributeName="stroke-opacity" values="0.6;1;0.6" dur="4.2s" {EASE} repeatCount="indefinite"/>
  </path>

  <polygon points="24,29 29,24 34,29 29,34" fill="#22e56b"/>
  {c700.to_path("TOP LANGUAGES", 42, 34, 12.8, "#22e56b", letter_spacing=1.5)}
  <line x1="22" y1="52" x2="390" y2="52" stroke="#1e3326" stroke-width="1.2"/>

  <rect x="24" y="72" width="364" height="14" rx="7" fill="#141e17"/>
  <g clip-path="url(#barClip)">
    {''.join(segments)}
    <rect x="-100" y="72" width="96" height="14" fill="url(#barShimmer)">
      <animate attributeName="x" values="-100;410;410" keyTimes="0;0.36;1" dur="6.0s" {EASE_SWEEP} repeatCount="indefinite"/>
    </rect>
  </g>

  {''.join(legend)}

  <line x1="22" y1="230" x2="390" y2="230" stroke="#1e3326" stroke-width="1"/>
  <text x="24" y="252" fill="#6d8074" font-family="{MONO_FONT}" font-size="11.5" letter-spacing="0.4">{footer_left} · EXCL. IPYNB</text>
  <text x="388" y="252" text-anchor="end" fill="#6d8074" font-family="{MONO_FONT}" font-size="11.5">{updated_str}</text>
</svg>
"""


def _contrib_level(count, max_count):
    if count <= 0:
        return 0
    if max_count <= 4:
        return min(4, count)
    ratio = count / max_count
    if ratio <= 0.25:
        return 1
    if ratio <= 0.50:
        return 2
    if ratio <= 0.75:
        return 3
    return 4


def render_activity_grid(stats, updated_str):
    weeks = stats.get("weeks", [])[-53:]
    total_contribs = stats.get("total_contributions", stats.get("commits", 0))

    max_count = 0
    for w in weeks:
        for d in w.get("contributionDays", []):
            c = d.get("contributionCount", 0)
            if c > max_count:
                max_count = c

    cell, gap = 11.2, 3.8
    pitch = cell + gap
    grid_x, grid_y = 24.0, 82.0
    offset_cols = max(0, 53 - len(weeks))

    month_names = ["", "JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    month_labels, rects = [], []
    last_month = None
    active_count = 0

    for w_idx, w in enumerate(weeks):
        col = w_idx + offset_cols
        x = grid_x + col * pitch
        days = w.get("contributionDays", [])
        if days:
            d0_date = days[0].get("date", "")
            if len(d0_date) >= 7:
                m_num = int(d0_date[5:7])
                if m_num != last_month and col <= 50:
                    last_month = m_num
                    if col >= 2:
                        month_labels.append(
                            f'<text x="{x:.1f}" y="71" fill="#72f29c" fill-opacity="0.8" font-family="{MONO_FONT}" font-size="11" letter-spacing="0.4">{month_names[m_num]}</text>'
                        )
        for d in days:
            wd = int(d.get("weekday", 0))
            count = int(d.get("contributionCount", 0))
            lvl = _contrib_level(count, max_count)
            color = HEAT_COLORS[lvl]
            y = grid_y + wd * pitch
            if lvl > 0:
                active_count += 1
                delay = (col * 0.08 + wd * 0.14) % 4.0
                rects.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{color}">'
                    f'<title>{d.get("date", "")}: {count} contribution(s)</title>'
                    f'<animate attributeName="opacity" values="1;0.65;1" dur="4.0s" begin="{delay:.2f}s" {EASE} repeatCount="indefinite"/>'
                    f"</rect>"
                )
            else:
                rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{color}"/>')

    if not weeks:
        for col in range(53):
            x = grid_x + col * pitch
            for wd in range(7):
                rects.append(f'<rect x="{x:.1f}" y="{grid_y + wd * pitch:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="#111713"/>')

    legend_swatches = [
        f'<rect x="{696 + i * 16}" y="22" width="12" height="12" rx="2.5" fill="{HEAT_COLORS[i]}"/>' for i in range(5)
    ]
    grid_w = 53 * pitch - gap
    grid_h = 7 * pitch - gap

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="240" viewBox="0 0 840 240" role="img" aria-label="Prioraj Contribution Activity Grid">
  <defs>
    <linearGradient id="bgAG" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070908"/>
      <stop offset="55%" stop-color="#0b0e0c"/>
      <stop offset="100%" stop-color="#111914"/>
    </linearGradient>
    <linearGradient id="bdAG" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00ff66" stop-opacity="0.6"/>
      <stop offset="50%" stop-color="#1e3326" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#12b854" stop-opacity="0.65"/>
    </linearGradient>
    <linearGradient id="scanAG" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00ff66" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00ff66" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#12b854" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clAG">
      <path d="M 16 1 L 824 1 L 839 16 L 839 224 L 824 239 L 16 239 L 1 224 L 1 16 Z"/>
    </clipPath>
    <clipPath id="gridClip">
      <rect x="{grid_x:.1f}" y="{grid_y:.1f}" width="{grid_w:.1f}" height="{grid_h:.1f}" rx="3"/>
    </clipPath>
  </defs>

  <g clip-path="url(#clAG)"><rect width="840" height="240" fill="url(#bgAG)"/></g>
  <path d="M 16 1 L 824 1 L 839 16 L 839 224 L 824 239 L 16 239 L 1 224 L 1 16 Z" fill="none" stroke="url(#bdAG)" stroke-width="1.4"/>
  <path d="M 1 40 L 1 16 L 16 1 L 50 1" fill="none" stroke="#00ff66" stroke-width="2.4" stroke-linecap="round">
    <animate attributeName="stroke-opacity" values="1;0.6;1" dur="4.4s" {EASE} repeatCount="indefinite"/>
  </path>
  <path d="M 839 200 L 839 224 L 824 239 L 790 239" fill="none" stroke="#00ff66" stroke-width="2.4" stroke-linecap="round">
    <animate attributeName="stroke-opacity" values="0.6;1;0.6" dur="4.4s" {EASE} repeatCount="indefinite"/>
  </path>

  <polygon points="24,29 29,24 34,29 29,34" fill="#00ff66"/>
  {c700.to_path("ACTIVITY MATRIX", 44, 34, 13.5, "#00ff66", letter_spacing=1.8)}
  {c600.to_path(f"{total_contribs} CONTRIBUTIONS", 252, 34, 12.2, "#b8f5cc", letter_spacing=1.1)}
  <text x="686" y="33" text-anchor="end" fill="#6d8074" font-family="{MONO_FONT}" font-size="11">LESS</text>
  {''.join(legend_swatches)}
  <text x="784" y="33" fill="#6d8074" font-family="{MONO_FONT}" font-size="11">MORE</text>

  <line x1="24" y1="50" x2="816" y2="50" stroke="#1e3326" stroke-width="1.2"/>

  {''.join(month_labels)}
  <g>{''.join(rects)}</g>

  <g clip-path="url(#gridClip)">
    <rect x="-120" y="{grid_y:.1f}" width="110" height="{grid_h:.1f}" fill="url(#scanAG)">
      <animate attributeName="x" values="-120;840;840" keyTimes="0;0.42;1" dur="9.0s" {EASE_SWEEP} repeatCount="indefinite"/>
    </rect>
  </g>

  <line x1="24" y1="198" x2="816" y2="198" stroke="#1e3326" stroke-width="1"/>
  <text x="24" y="220" fill="#6d8074" font-family="{MONO_FONT}" font-size="12" letter-spacing="0.6">ACTIVE DAYS: {active_count}  //  AUTO-SYNCED DAILY</text>
  <text x="816" y="220" text-anchor="end" fill="#6d8074" font-family="{MONO_FONT}" font-size="12">UPD {updated_str}</text>
</svg>
"""


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    stats = fetch_stats()
    updated_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    for fname, content in [
        ("server-stats.svg", render_server_stats(stats, updated_str)),
        ("top-langs.svg", render_top_langs(stats, updated_str)),
        ("activity-grid.svg", render_activity_grid(stats, updated_str)),
    ]:
        with open(os.path.join(OUT_DIR, fname), "w", encoding="utf-8") as f:
            f.write(content)
    print(f"Updated Viper hex SVGs: repos={stats['public_repos']} commits={stats['commits']} contribs={stats['total_contributions']}")


if __name__ == "__main__":
    main()

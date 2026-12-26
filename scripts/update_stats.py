#!/usr/bin/env python3
"""Generate animated Voidborn HUD SVG stats & activity cards using Cinzel vector paths."""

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

USERNAME = os.environ.get("GH_USERNAME", "prioraj")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
OUT_DIR = os.environ.get("OUT_DIR", "assets")

# Exclude notebook JSON blobs (embedded base64 plots skew byte counts heavily)
EXCLUDED_LANGS = {"Jupyter Notebook"}
# Measured byte count from private repo Structured-Programming-C (auto-skipped once public)
EXTRA_LANG_BYTES = {"C": 61748}

LANG_COLORS = {
    "Python": "#00e5ff",
    "JavaScript": "#f7df1e",
    "TypeScript": "#3178c6",
    "Jupyter Notebook": "#8b5cf6",
    "PHP": "#a78bfa",
    "HTML": "#f97316",
    "CSS": "#38bdf8",
    "C": "#67e8f9",
    "C++": "#ec4899",
    "Java": "#f59e0b",
    "Shell": "#3fb950",
    "SCSS": "#f472b6",
    "Hack": "#c4b5fd",
}
DEFAULT_COLOR = "#8b949e"

HEAT_COLORS = {
    0: "#13192b",
    1: "#0c4a6e",
    2: "#0891b2",
    3: "#6e2cf4",
    4: "#00e5ff",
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
        ("COMMITS", fmt(stats["commits"]), "#00e5ff", "LAST 12M"),
        ("REPOS", fmt(stats["public_repos"]), "#c4b5fd", "PUBLIC"),
        ("STARS", fmt(stats["stars"]), "#67e8f9", "EARNED"),
        ("PULL REQ", fmt(stats["prs"]), "#a78bfa", "TOTAL"),
        ("ISSUES", fmt(stats["issues"]), "#7dd3fc", "LOGGED"),
        ("FOLLOWERS", fmt(stats["followers"]), "#e6edf3", "NETWORK"),
    ]
    tile_svgs = []
    for idx, (label, val, color, sub) in enumerate(tiles):
        col = idx % 3
        row = idx // 3
        x = 22 + col * 134
        y = 54 + row * 56
        tile_svgs.append(
            f'<g transform="translate({x},{y})">'
            f'<rect width="124" height="46" rx="6" fill="#13192b" fill-opacity="0.72" stroke="#263052" stroke-width="1"/>'
            f'{c600.to_path(label, 12, 17, 8.8, "#7d8590", letter_spacing=0.9)}'
            f'{c700.to_path(val, 12, 37, 17.5, color, letter_spacing=0.8)}'
            f'<text x="112" y="35" text-anchor="end" fill="#4b5563" font-family="{MONO_FONT}" font-size="8">{sub}</text>'
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="436" height="196" viewBox="0 0 436 196" role="img" aria-label="Prioraj Server Stats">
  <defs>
    <linearGradient id="bgSS" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0a0e1a"/>
      <stop offset="100%" stop-color="#111226"/>
    </linearGradient>
    <linearGradient id="bdSS" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00e5ff" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#6e2cf4" stop-opacity="0.55"/>
    </linearGradient>
    <clipPath id="clSS">
      <path d="M 14 1 L 422 1 L 435 14 L 435 182 L 422 195 L 14 195 L 1 182 L 1 14 Z"/>
    </clipPath>
  </defs>
  <g clip-path="url(#clSS)"><rect width="436" height="196" fill="url(#bgSS)"/></g>
  <path d="M 14 1 L 422 1 L 435 14 L 435 182 L 422 195 L 14 195 L 1 182 L 1 14 Z" fill="none" stroke="url(#bdSS)" stroke-width="1.3"/>
  <path d="M 1 32 L 1 14 L 14 1 L 36 1" fill="none" stroke="#00e5ff" stroke-width="2" stroke-linecap="round"/>

  <polygon points="22,24 26,20 30,24 26,28" fill="#00e5ff"/>
  {c700.to_path("SERVER STATS", 37, 28, 10.5, "#00e5ff", letter_spacing=1.6)}
  <circle cx="332" cy="24" r="3" fill="#3fb950">
    <animate attributeName="opacity" values="1;0.45;1" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <circle cx="332" cy="24" r="3" fill="none" stroke="#3fb950" stroke-width="1">
    <animate attributeName="r" values="3;8" dur="2.2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.7;0" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text x="342" y="28" fill="#7d8590" font-family="{MONO_FONT}" font-size="9.2" letter-spacing="0.8">SYNCED LIVE</text>
  <line x1="22" y1="42" x2="414" y2="42" stroke="#2d3748" stroke-opacity="0.65" stroke-width="1"/>

  {''.join(tile_svgs)}

  <line x1="22" y1="168" x2="414" y2="168" stroke="#2d3748" stroke-opacity="0.45" stroke-width="1"/>
  <text x="22" y="183" fill="#6e7681" font-family="{MONO_FONT}" font-size="9" letter-spacing="0.7">HOST: GITHUB.COM  //  @{USERNAME}</text>
  <text x="414" y="183" text-anchor="end" fill="#6e7681" font-family="{MONO_FONT}" font-size="9" letter-spacing="0.6">UPD {updated_str}</text>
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
    excluded_note = bool(filtered) and len(filtered) < len(raw_langs)
    source = filtered if filtered else raw_langs

    items = sorted(source.items(), key=lambda kv: kv[1], reverse=True)
    top = items[:6]
    total = sum(v for _, v in top) or 1

    bar_w = 392.0
    bx = 22.0
    segments = []
    for name, val in top:
        sw = max(2.0, (val / total) * bar_w)
        col = LANG_COLORS.get(name, DEFAULT_COLOR)
        segments.append(f'<rect x="{bx:.1f}" y="58" width="{sw:.1f}" height="10" fill="{col}"/>')
        bx += sw

    legend = []
    for idx, (name, val) in enumerate(top):
        pct = (val / total) * 100.0
        lx = 22 + (idx % 2) * 202
        ly = 98 + (idx // 2) * 25
        col = LANG_COLORS.get(name, DEFAULT_COLOR)
        short = name if len(name) <= 16 else name[:15] + "…"
        legend.append(
            f'<g transform="translate({lx},{ly})">'
            f'<circle cx="5" cy="-4" r="4.5" fill="{col}"/>'
            f'<text x="16" y="0" fill="#e6edf3" font-family="{UI_FONT}" font-size="12.2" font-weight="500">{short}</text>'
            f'<text x="184" y="0" text-anchor="end" fill="#9da7b3" font-family="{MONO_FONT}" font-size="11">{pct:.1f}%</text>'
            f"</g>"
        )

    if not top:
        legend.append(
            f'<text x="218" y="122" text-anchor="middle" fill="#7d8590" font-family="{MONO_FONT}" font-size="11">NO PUBLIC CODE DETECTED YET</text>'
        )

    if added_extra and excluded_note:
        footer_left = f"PUBLIC + {'/'.join(added_extra)}  //  EXCL. NOTEBOOKS"
    elif excluded_note:
        footer_left = "SOURCE CODE  //  EXCL. NOTEBOOKS"
    else:
        footer_left = "AUTO-UPDATED DAILY  //  NO 3RD-PARTY API"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="436" height="196" viewBox="0 0 436 196" role="img" aria-label="Prioraj Top Languages">
  <defs>
    <linearGradient id="bgTL" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0d1020"/>
      <stop offset="100%" stop-color="#14102b"/>
    </linearGradient>
    <linearGradient id="bdTL" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6e2cf4" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#00e5ff" stop-opacity="0.5"/>
    </linearGradient>
    <linearGradient id="barShimmer" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clTL">
      <path d="M 14 1 L 422 1 L 435 14 L 435 182 L 422 195 L 14 195 L 1 182 L 1 14 Z"/>
    </clipPath>
    <clipPath id="barClip">
      <rect x="22" y="58" width="392" height="10" rx="5"/>
    </clipPath>
  </defs>
  <g clip-path="url(#clTL)"><rect width="436" height="196" fill="url(#bgTL)"/></g>
  <path d="M 14 1 L 422 1 L 435 14 L 435 182 L 422 195 L 14 195 L 1 182 L 1 14 Z" fill="none" stroke="url(#bdTL)" stroke-width="1.3"/>
  <path d="M 1 32 L 1 14 L 14 1 L 36 1" fill="none" stroke="#8b5cf6" stroke-width="2" stroke-linecap="round"/>

  <polygon points="22,24 26,20 30,24 26,28" fill="#a78bfa"/>
  {c700.to_path("TOP LANGUAGES", 37, 28, 10.5, "#a78bfa", letter_spacing=1.6)}
  <text x="414" y="28" text-anchor="end" fill="#7d8590" font-family="{MONO_FONT}" font-size="9.2" letter-spacing="0.8">PUBLIC CODE</text>
  <line x1="22" y1="42" x2="414" y2="42" stroke="#2d3748" stroke-opacity="0.65" stroke-width="1"/>

  <rect x="22" y="58" width="392" height="10" rx="5" fill="#1f2937"/>
  <g clip-path="url(#barClip)">
    {''.join(segments)}
    <rect x="-100" y="58" width="90" height="10" fill="url(#barShimmer)">
      <animate attributeName="x" values="-100;430" dur="4.2s" repeatCount="indefinite"/>
    </rect>
  </g>

  {''.join(legend)}

  <line x1="22" y1="168" x2="414" y2="168" stroke="#2d3748" stroke-opacity="0.45" stroke-width="1"/>
  <text x="22" y="183" fill="#6e7681" font-family="{MONO_FONT}" font-size="9" letter-spacing="0.6">{footer_left}</text>
  <text x="414" y="183" text-anchor="end" fill="#6e7681" font-family="{MONO_FONT}" font-size="9" letter-spacing="0.6">UPD {updated_str}</text>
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

    cell, gap = 12.0, 4.0
    pitch = cell + gap
    grid_x, grid_y = 28.0, 66.0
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
                            f'<text x="{x:.1f}" y="57" fill="#6e7681" font-family="{MONO_FONT}" font-size="8.5" letter-spacing="0.5">{month_names[m_num]}</text>'
                        )
        for d in days:
            wd = int(d.get("weekday", 0))
            count = int(d.get("contributionCount", 0))
            lvl = _contrib_level(count, max_count)
            color = HEAT_COLORS[lvl]
            y = grid_y + wd * pitch
            if lvl > 0:
                active_count += 1
                delay = (col * 0.08 + wd * 0.14) % 3.6
                stroke_attr = f' stroke="{color}" stroke-opacity="0.45" stroke-width="0.6"' if lvl >= 3 else ""
                rects.append(
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{color}"{stroke_attr}>'
                    f'<title>{d.get("date", "")}: {count} contribution(s)</title>'
                    f'<animate attributeName="opacity" values="1;0.62;1" dur="3.6s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
                    f"</rect>"
                )
            else:
                rects.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="{color}"/>')

    if not weeks:
        for col in range(53):
            x = grid_x + col * pitch
            for wd in range(7):
                rects.append(f'<rect x="{x:.1f}" y="{grid_y + wd * pitch:.1f}" width="{cell}" height="{cell}" rx="2.5" fill="#13192b"/>')

    legend_swatches = [
        f'<rect x="{774 + i * 14}" y="19" width="10" height="10" rx="2" fill="{HEAT_COLORS[i]}"/>' for i in range(5)
    ]
    grid_w = 53 * pitch - gap
    grid_h = 7 * pitch - gap

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="214" viewBox="0 0 900 214" role="img" aria-label="Prioraj Contribution Activity Grid">
  <defs>
    <linearGradient id="bgAG" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0a0e1a"/>
      <stop offset="55%" stop-color="#0d1117"/>
      <stop offset="100%" stop-color="#131129"/>
    </linearGradient>
    <linearGradient id="bdAG" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00e5ff" stop-opacity="0.5"/>
      <stop offset="50%" stop-color="#2a3354" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#6e2cf4" stop-opacity="0.6"/>
    </linearGradient>
    <linearGradient id="scanAG" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00e5ff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00e5ff" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#6e2cf4" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clAG">
      <path d="M 16 1 L 884 1 L 899 16 L 899 198 L 884 213 L 16 213 L 1 198 L 1 16 Z"/>
    </clipPath>
    <clipPath id="gridClip">
      <rect x="{grid_x:.1f}" y="{grid_y:.1f}" width="{grid_w:.1f}" height="{grid_h:.1f}" rx="3"/>
    </clipPath>
  </defs>

  <g clip-path="url(#clAG)"><rect width="900" height="214" fill="url(#bgAG)"/></g>
  <path d="M 16 1 L 884 1 L 899 16 L 899 198 L 884 213 L 16 213 L 1 198 L 1 16 Z" fill="none" stroke="url(#bdAG)" stroke-width="1.3"/>
  <path d="M 1 36 L 1 16 L 16 1 L 46 1" fill="none" stroke="#00e5ff" stroke-width="2" stroke-linecap="round"/>
  <path d="M 899 178 L 899 198 L 884 213 L 854 213" fill="none" stroke="#6e2cf4" stroke-width="2" stroke-linecap="round"/>

  <polygon points="28,25 32,21 36,25 32,29" fill="#00e5ff"/>
  {c700.to_path("ACTIVITY MATRIX // 365D", 44, 29, 10.5, "#00e5ff", letter_spacing=1.5)}
  {c600.to_path(f"{total_contribs} CONTRIBUTIONS", 300, 29, 10, "#c4b5fd", letter_spacing=1.1)}
  <text x="765" y="28" text-anchor="end" fill="#6e7681" font-family="{MONO_FONT}" font-size="8.5" letter-spacing="0.8">LESS</text>
  {''.join(legend_swatches)}
  <text x="850" y="28" fill="#6e7681" font-family="{MONO_FONT}" font-size="8.5" letter-spacing="0.8">MORE</text>

  <line x1="28" y1="42" x2="872" y2="42" stroke="#2d3748" stroke-opacity="0.65" stroke-width="1"/>

  {''.join(month_labels)}
  <g>{''.join(rects)}</g>

  <g clip-path="url(#gridClip)">
    <rect x="-120" y="{grid_y:.1f}" width="110" height="{grid_h:.1f}" fill="url(#scanAG)">
      <animate attributeName="x" values="-120;900" dur="7.5s" repeatCount="indefinite"/>
    </rect>
  </g>

  <line x1="28" y1="186" x2="872" y2="186" stroke="#2d3748" stroke-opacity="0.45" stroke-width="1"/>
  <text x="28" y="201" fill="#6e7681" font-family="{MONO_FONT}" font-size="9" letter-spacing="0.7">ACTIVE DAYS: {active_count}  //  AUTO-SYNCED DAILY</text>
  <text x="872" y="201" text-anchor="end" fill="#6e7681" font-family="{MONO_FONT}" font-size="9" letter-spacing="0.6">UPD {updated_str}</text>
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
    print(f"Updated Cinzel SVGs: repos={stats['public_repos']} commits={stats['commits']} contribs={stats['total_contributions']}")


if __name__ == "__main__":
    main()

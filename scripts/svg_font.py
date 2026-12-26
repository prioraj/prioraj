#!/usr/bin/env python3
"""Pure-Python text-to-SVG-path renderer using fontTools (compact 1-decimal rounded coords)."""

import re
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

_NUM_RE = re.compile(r"-?\d+\.\d{2,}")


def _round_cmds(cmds):
    return _NUM_RE.sub(lambda m: f"{float(m.group(0)):.1f}".rstrip("0").rstrip("."), cmds)


class VectorFont:
    def __init__(self, ttf_path):
        self.font = TTFont(ttf_path)
        self.upm = self.font["head"].unitsPerEm
        self.cmap = self.font.getBestCmap()
        self.glyph_set = self.font.getGlyphSet()
        self.hmtx = self.font["hmtx"].metrics
        self._kern = self._load_kern()

    def _load_kern(self):
        table = {}
        if "kern" in self.font:
            for st in self.font["kern"].kernTables:
                if hasattr(st, "kernTable"):
                    for pair, val in st.kernTable.items():
                        table[pair] = val
        return table

    def measure(self, text, font_size, letter_spacing=0.0):
        scale = font_size / self.upm
        x = 0.0
        prev_g = None
        for idx, ch in enumerate(text):
            cp = ord(ch)
            gname = self.cmap.get(cp) or self.cmap.get(ord("?")) or ".notdef"
            if prev_g is not None:
                x += self._kern.get((prev_g, gname), 0) * scale
            adv = self.hmtx.get(gname, (self.upm * 0.5, 0))[0] * scale
            x += adv
            if idx < len(text) - 1:
                x += letter_spacing
            prev_g = gname
        return x

    def to_path(self, text, x, y, font_size, fill="#f0f6fc", anchor="start", letter_spacing=0.0, opacity=None):
        scale = font_size / self.upm
        total_w = self.measure(text, font_size, letter_spacing)
        if anchor == "middle":
            cur_x = x - total_w / 2.0
        elif anchor == "end":
            cur_x = x - total_w
        else:
            cur_x = x

        pen = SVGPathPen(self.glyph_set)
        prev_g = None
        for idx, ch in enumerate(text):
            cp = ord(ch)
            gname = self.cmap.get(cp)
            if not gname:
                cur_x += self.upm * 0.35 * scale + letter_spacing
                prev_g = None
                continue
            if prev_g is not None:
                cur_x += self._kern.get((prev_g, gname), 0) * scale
            glyph = self.glyph_set[gname]
            tpen = TransformPen(pen, (scale, 0, 0, -scale, cur_x, y))
            glyph.draw(tpen)
            cur_x += self.hmtx.get(gname, (self.upm * 0.5, 0))[0] * scale
            if idx < len(text) - 1:
                cur_x += letter_spacing
            prev_g = gname

        d = _round_cmds(pen.getCommands())
        if not d:
            return ""
        op_attr = f' fill-opacity="{opacity}"' if opacity is not None else ""
        return f'<path d="{d}" fill="{fill}"{op_attr}/>'

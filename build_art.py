"""Draws warehouse.svg. The forklift comes from the Soko course so both sites match."""
from pathlib import Path
import re

here = Path(__file__).resolve().parent
course = (here.parent / "倉庫" / "1号" / "index.html").read_text(encoding="utf8")
art = re.search(r"<template id=art><svg[^>]*>(.*?)</svg>", course, re.S).group(1)
art = art.split("/>", 2)[2]  # drop the round backdrop and the floor line

def box(x, y, w, h, c):
    m = x + w / 2
    return (f'<path fill="{c}" d="M{x} {y}h{w}v{h}h-{w}z"/>'
            f'<path stroke="#fff2cc" stroke-width="5" d="M{m} {y}v{h*.32:.0f}"/>')

colors = ["#eb9551", "#ffce91", "#d9803f", "#ffb45f"]
shelves = ""
for r, y in enumerate((158, 206, 254)):
    x = 262
    for i, w in enumerate((30, 40, 28, 38, 32, 42, 30, 34, 28)):
        h = (30, 24, 34, 28)[(i + r * 2) % 4]
        if (i + r) % 5 != 3:
            shelves += box(x, y - h, w, h, colors[(i * 3 + r) % 4])
        x += w + 7
    shelves += f'<path stroke="#0f4a45" stroke-width="6" d="M250 {y+3}H632"/>'
shelves += '<path stroke="#0f4a45" stroke-width="6" d="M255 112V290M380 112V290M505 112V290M628 112V290"/>'

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 320" fill="none">
<defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="#143540"/><stop offset="1" stop-color="#2d6a70"/></linearGradient>
<linearGradient id="l" x2="0" y2="1"><stop stop-color="#ffe3ad"/><stop offset="1" stop-color="#f6b765"/></linearGradient></defs>
<path fill="url(#s)" d="M0 0h680v320H0z"/>
<circle cx="116" cy="82" r="36" fill="#ffe3ad"/>
<g fill="#ffe3ad"><circle cx="46" cy="42" r="2"/><circle cx="196" cy="34" r="2.5"/><circle cx="178" cy="120" r="1.8"/><circle cx="296" cy="22" r="2"/><circle cx="34" cy="138" r="2"/><circle cx="632" cy="24" r="2.5"/></g>
<path fill="#22535c" d="M0 236l64-34 58 26 70-44 60 40v96H0z"/>
<path fill="#1a434d" d="M0 266l90-30 90 22 70-18v80H0z"/>
<path fill="#0f766a" d="M204 98 442 30 680 98v222H204z"/>
<path fill="#ffb45f" d="M192 94 442 22 692 94v14L442 37 192 108z"/>
<path fill="#e6f2ea" d="M412 58h60v24h-60z"/><path stroke="#0f766a" stroke-width="4" d="M421 66h42M421 74h28"/>
<path fill="url(#l)" d="M240 108h404v186H240z"/>
{shelves}
<path stroke="#0a3b3a" stroke-width="10" d="M240 294V106H644V294"/>
<path fill="#0d2730" d="M0 290h680v30H0z"/><path stroke="#ffce91" stroke-width="4" stroke-dasharray="30 18" d="M0 306h680"/>
<g transform="translate(66 98)">{art}</g>
</svg>'''
(here / "warehouse.svg").write_text(svg, encoding="utf8", newline="\n")

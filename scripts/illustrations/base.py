"""Primitif ilustrasi artikel RAC: kanvas SVG 1600x1200 (4:3); area aman kartu 16:10 = y 100..1100."""
import math
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from textpath import text, width

W, H = 1600, 1200
NAVY9, NAVY95, NAVY7, NAVY5, NAVY3 = '#0d1b2a', '#070f18', '#12233b', '#2a4467', '#7b95b8'
RED, RED4, RED7 = '#e30613', '#fa3844', '#bf0510'
WHITE, STEEL2, STEEL3 = '#ffffff', '#d1d5db', '#9ca3af'


def frame(body, label=None):
    pat = ''.join(
        f'<line x1="{x}" y1="0" x2="{x - 700}" y2="{H}" stroke="{WHITE}" stroke-opacity="0.035" stroke-width="2"/>'
        for x in range(-200, W + 900, 60)
    )
    lab = ''
    if label:
        tw = width(label, 40, 3)
        lab = (
            f'<rect x="120" y="140" width="{tw + 64}" height="76" rx="38" fill="{RED}"/>'
            + text(label, 152, 194, 40, WHITE, track=3)
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY7}"/><stop offset="0.55" stop-color="{NAVY9}"/><stop offset="1" stop-color="{NAVY95}"/></linearGradient>
<radialGradient id="glow" cx="0.72" cy="0.38" r="0.6"><stop offset="0" stop-color="{RED}" stop-opacity="0.22"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>{pat}<rect width="{W}" height="{H}" fill="url(#glow)"/>
<rect x="0" y="{H - 14}" width="{W}" height="14" fill="{RED}"/>
{body}{lab}
</svg>'''


# ---------- primitif ----------
def facade(x, y, w, h, cols=6, rows=9, lit=()):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{NAVY7}" stroke="{NAVY5}" stroke-width="6"/>']
    cw, rh = w / cols, h / rows
    for r in range(rows):
        for c in range(cols):
            op = 0.5 if (r, c) in lit else 0.14
            s.append(f'<rect x="{x + c * cw + 8:.1f}" y="{y + r * rh + 8:.1f}" width="{cw - 16:.1f}" height="{rh - 16:.1f}" fill="{NAVY3}" fill-opacity="{op}"/>')
    s.append(f'<rect x="{x - 20}" y="{y - 26}" width="{w + 40}" height="26" fill="{NAVY5}"/>')
    return ''.join(s)


def anchor(x, y):
    return f'<rect x="{x - 26}" y="{y - 14}" width="52" height="28" rx="6" fill="{STEEL3}"/><circle cx="{x}" cy="{y + 22}" r="12" fill="none" stroke="{STEEL2}" stroke-width="7"/>'


def rope(x1, y1, x2, y2, color=WHITE, w=7, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{d}/>'


def tech(x, y, s=1.0, helmet=RED, flip=False):
    """Teknisi menggantung: (x,y) = titik harness (sambungan tali)."""
    f = -1 if flip else 1
    g = [
        # kaki
        f'<path d="M{-14} {40} L{-30} {110} L{-10} {150}" fill="none" stroke="{NAVY3}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<path d="M{14} {40} L{40} {100} L{70} {120}" fill="none" stroke="{NAVY3}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
        f'<rect x="-14" y="146" width="26" height="12" rx="5" fill="{STEEL2}"/><rect x="62" y="114" width="26" height="12" rx="5" fill="{STEEL2}"/>',
        # badan
        f'<rect x="-30" y="-70" width="60" height="118" rx="26" fill="{STEEL2}"/>',
        # harness
        f'<path d="M-24 -60 L18 30 M24 -60 L-18 30" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>',
        f'<rect x="-34" y="18" width="68" height="16" rx="8" fill="{RED}"/>',
        # lengan memegang tali
        f'<path d="M-22 -50 L-4 -110" stroke="{STEEL2}" stroke-width="18" stroke-linecap="round"/>',
        f'<path d="M22 -50 L44 -6" stroke="{STEEL2}" stroke-width="18" stroke-linecap="round"/>',
        # kepala + helm
        f'<circle cx="0" cy="-104" r="30" fill="#f1c7a5"/>',
        f'<path d="M-36 -108 A36 36 0 0 1 36 -108 L40 -100 L-40 -100 Z" fill="{helmet}"/>',
        f'<rect x="-6" y="-146" width="12" height="10" rx="3" fill="{WHITE}" fill-opacity="0.7"/>',
        # perangkat (descender) di tali
        f'<rect x="-12" y="-30" width="24" height="44" rx="8" fill="{NAVY9}" stroke="{STEEL3}" stroke-width="4"/>',
    ]
    return f'<g transform="translate({x} {y}) scale({s * f} {s})">{"".join(g)}</g>'


def scaffold(x, y, w, h, bays=3, levels=5, op=1.0):
    s = [f'<g opacity="{op}">']
    bw, lh = w / bays, h / levels
    for i in range(bays + 1):
        s.append(rope(x + i * bw, y, x + i * bw, y + h, STEEL3, 10))
    for j in range(levels + 1):
        s.append(f'<rect x="{x - 10}" y="{y + j * lh - 8:.1f}" width="{w + 20}" height="16" fill="{STEEL3}"/>')
        if j < levels:
            for i in range(bays):
                a, b = (x + i * bw, x + (i + 1) * bw) if (i + j) % 2 else (x + (i + 1) * bw, x + i * bw)
                s.append(rope(a, y + j * lh, b, y + (j + 1) * lh, NAVY3, 6))
    s.append('</g>')
    return ''.join(s)


def certificate(x, y, w, h, title, accent=RED, seal=True):
    lines = ''.join(
        f'<rect x="{x + 50}" y="{y + 150 + i * 46}" width="{w - 100 - (i % 2) * 80}" height="14" rx="7" fill="{STEEL2}"/>'
        for i in range(4)
    )
    tw = width(title, 52, 2)
    size = 52 if tw < w - 80 else 52 * (w - 80) / tw
    sl = ''
    if seal:
        cx, cy = x + w - 90, y + h - 90
        pts = ' '.join(
            f'{cx + (48 if k % 2 == 0 else 38) * math.cos(math.pi * k / 12):.1f},{cy + (48 if k % 2 == 0 else 38) * math.sin(math.pi * k / 12):.1f}'
            for k in range(24)
        )
        sl = (
            f'<path d="M{cx - 26} {cy + 30} L{cx - 36} {cy + 100} L{cx} {cy + 80} L{cx + 36} {cy + 100} L{cx + 26} {cy + 30} Z" fill="{RED7}"/>'
            f'<polygon points="{pts}" fill="{accent}"/><circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="{WHITE}" stroke-width="5"/>'
        )
    return (
        f'<rect x="{x + 14}" y="{y + 18}" width="{w}" height="{h}" rx="22" fill="{NAVY95}" fill-opacity="0.6"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{WHITE}"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="12" fill="{accent}"/><rect x="{x}" y="{y + 12}" width="{w}" height="12" fill="{accent}"/>'
        + text(title, x + 50, y + 112, size, NAVY9, track=2)
        + lines
        + f'<rect x="{x + 50}" y="{y + h - 80}" width="180" height="10" rx="5" fill="{NAVY3}"/>'
        + sl
    )


def check(x, y, s=1.0, color=RED):
    return f'<path d="M{x} {y} l{18 * s} {18 * s} l{34 * s} {-38 * s}" fill="none" stroke="{color}" stroke-width="{10 * s}" stroke-linecap="round" stroke-linejoin="round"/>'


def carabiner(x, y, s=1.0, color=STEEL2, rot=0):
    return (
        f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
        f'<rect x="-46" y="-80" width="92" height="160" rx="46" fill="none" stroke="{color}" stroke-width="16"/>'
        f'<rect x="30" y="-40" width="20" height="70" fill="{NAVY9}"/><line x1="40" y1="-44" x2="34" y2="30" stroke="{RED}" stroke-width="12" stroke-linecap="round"/>'
        f'</g>'
    )


def helmet(x, y, s=1.0):
    return (
        f'<g transform="translate({x} {y}) scale({s})">'
        f'<path d="M-110 30 A110 110 0 0 1 110 30 Z" fill="{RED}"/>'
        f'<rect x="-130" y="24" width="260" height="22" rx="11" fill="{RED7}"/>'
        f'<path d="M-16 -78 h32 v50 h-32 Z" fill="{WHITE}" fill-opacity="0.85"/>'
        f'<path d="M-70 46 Q0 110 70 46" fill="none" stroke="{STEEL2}" stroke-width="10"/>'
        f'</g>'
    )


def tower(x, y, w, h):
    """Menara rangka (bangunan tinggi)."""
    s = []
    top_w = w * 0.25
    lx0, rx0, lx1, rx1 = x, x + w, x + (w - top_w) / 2, x + (w + top_w) / 2
    s.append(rope(lx0, y + h, lx1, y, STEEL3, 12))
    s.append(rope(rx0, y + h, rx1, y, STEEL3, 12))
    n = 8
    for i in range(n + 1):
        t = i / n
        yy = y + h - t * h
        a = lx0 + (lx1 - lx0) * t
        b = rx0 + (rx1 - rx0) * t
        s.append(rope(a, yy, b, yy, STEEL3, 7))
        if i < n:
            t2 = (i + 1) / n
            yy2 = y + h - t2 * h
            a2 = lx0 + (lx1 - lx0) * t2
            b2 = rx0 + (rx1 - rx0) * t2
            s.append(rope(a, yy, b2, yy2, NAVY3, 5))
            s.append(rope(b, yy, a2, yy2, NAVY3, 5))
    # lengan menara
    s.append(rope(lx1 - 140, y + 60, rx1 + 140, y + 60, STEEL3, 12))
    s.append(rope(lx1 - 90, y + 170, rx1 + 90, y + 170, STEEL3, 10))
    for xx in (lx1 - 140, rx1 + 140, lx1 - 90, rx1 + 90):
        yy = y + 60 if abs(xx - (lx1 - 140)) < 1 or abs(xx - (rx1 + 140)) < 1 else y + 170
        s.append(rope(xx, yy, xx, yy + 46, STEEL2, 5))
        s.append(f'<rect x="{xx - 10}" y="{yy + 44}" width="20" height="30" rx="6" fill="{STEEL2}"/>')
    return ''.join(s)


def chip(x, y, label, fill=WHITE, color=NAVY9, size=40):
    tw = width(label, size, 2)
    return f'<rect x="{x - tw / 2 - 30}" y="{y - size - 18}" width="{tw + 60}" height="{size + 40}" rx="{(size + 40) / 2}" fill="{fill}"/>' + text(label, x, y, size, color, 'middle', 2)

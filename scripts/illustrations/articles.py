"""Ilustrasi merek RAC untuk setiap artikel blog.

Pemakaian (dari root repo):
  python3 scripts/illustrations/articles.py            # semua artikel
  python3 scripts/illustrations/articles.py slug-a ... # artikel tertentu
  node scripts/illustrations/render.mjs                # SVG -> src/assets/images/artikel/<slug>.jpg

Artikel baru: tambahkan fungsi yang mengembalikan frame(body, 'LABEL') lalu daftarkan di ARTS dengan slug versi ID.
Label harus netral bahasa (dipakai versi ID & EN).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from base import *  # noqa: F401,F403
from textpath import text, width  # noqa: F401

def what_is():
    b = facade(760, 300, 600, 800, lit={(1, 2), (2, 2), (3, 2), (4, 3), (6, 1)})
    b += anchor(1000, 250) + anchor(1120, 250)
    b += rope(1000, 272, 1010, 650) + rope(1120, 272, 1035, 650, RED)
    b += rope(1010, 650, 1010, 1100, WHITE, 5, '2 16') + rope(1035, 650, 1045, 1100, RED, 5, '2 16')
    b += tech(1020, 690, 1.25)
    # badge dua tali
    b += f'<circle cx="420" cy="640" r="190" fill="{NAVY7}" stroke="{NAVY5}" stroke-width="6"/>'
    b += rope(360, 500, 360, 780, WHITE, 14) + rope(480, 500, 480, 780, RED, 14)
    b += f'<circle cx="360" cy="500" r="18" fill="{STEEL3}"/><circle cx="480" cy="500" r="18" fill="{STEEL3}"/>'
    b += carabiner(420, 700, 0.55, STEEL2, 0)
    return frame(b, 'ROPE ACCESS')


def vs_scaffold():
    b = scaffold(150, 300, 520, 760, 3, 6, 0.55)
    b += facade(980, 310, 480, 800, cols=5, rows=9, lit={(2, 1), (5, 3)})
    b += anchor(1150, 262) + anchor(1260, 262)
    b += rope(1150, 284, 1150, 700) + rope(1260, 284, 1180, 700, RED)
    b += tech(1160, 740, 1.15)
    # bar biaya
    b += f'<rect x="720" y="560" width="90" height="480" rx="14" fill="{STEEL3}" fill-opacity="0.75"/>'
    b += f'<rect x="840" y="840" width="90" height="200" rx="14" fill="{RED}"/>'
    b += f'<path d="M885 610 v150 m-40 -44 l40 44 l40 -44" fill="none" stroke="{RED4}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    b += text('Rp', 765, 530, 46, STEEL2, 'middle')
    return frame(b, 'BIAYA · COST')


def career():
    b = ''
    xs = [(260, 900, 'TKPK 1'), (700, 720, 'TKPK 2'), (1140, 540, 'TKPK 3')]
    for i, (x, top, lab) in enumerate(xs):
        b += f'<rect x="{x - 170}" y="{top}" width="340" height="{1100 - top}" rx="18" fill="{NAVY7}" stroke="{NAVY5}" stroke-width="6"/>'
        b += f'<rect x="{x - 170}" y="{top}" width="340" height="22" rx="11" fill="{RED if i == 2 else NAVY3}"/>'
    # tali naik dari kiri bawah ke kanan atas
    b += f'<path d="M160 1060 C 420 980, 520 780, 700 640 S 1020 460, 1300 320" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round" stroke-dasharray="4 26"/>'
    b += f'<path d="M1272 300 l46 14 l-22 42" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    b += tech(1140, 420, 0.85)
    for i, (x, top, lab) in enumerate(xs):
        b += chip(x, top + 140, lab, WHITE if i < 2 else RED, NAVY9 if i < 2 else WHITE, 44)
    b += anchor(1140, 250) + rope(1140, 272, 1140, 380)
    return frame(b, 'KARIER · CAREER')


def ppe():
    b = helmet(470, 560, 1.6)
    b += carabiner(1000, 520, 1.3, STEEL2, 18) + carabiner(1220, 600, 1.1, STEEL3, -12)
    # gulungan tali
    for r in (170, 135, 100, 65):
        b += f'<ellipse cx="760" cy="880" rx="{r * 1.5}" ry="{r * 0.55}" fill="none" stroke="{WHITE if r % 2 else RED}" stroke-width="16"/>'
    # kaca pembesar
    b += f'<circle cx="1180" cy="900" r="110" fill="{NAVY3}" fill-opacity="0.18" stroke="{WHITE}" stroke-width="18"/>'
    b += rope(1258, 978, 1360, 1080, WHITE, 30)
    b += check(1130, 900, 1.5)
    return frame(b, 'APD · PPE')


def certification_choice():
    b = certificate(170, 330, 560, 680, 'TKPK') + certificate(870, 330, 560, 680, 'TKBT', NAVY5)
    b += f'<circle cx="800" cy="670" r="70" fill="{RED}"/>' + text('?', 800, 700, 90, WHITE, 'middle')
    return frame(b, 'KEMNAKER RI')


def kemnaker_bnsp():
    b = certificate(160, 330, 560, 680, 'KEMNAKER') + certificate(880, 330, 560, 680, 'BNSP', NAVY5)
    b += f'<circle cx="800" cy="670" r="74" fill="{WHITE}"/>' + text('VS', 800, 690, 56, RED, 'middle', 2)
    return frame(b, 'SERTIFIKAT K3')


def tkbt():
    b = tower(560, 240, 480, 860)
    b += tech(700, 860, 0.8) + tech(905, 470, 0.8, flip=True)
    b += rope(700, 790, 712, 240, WHITE, 5, '2 14') + rope(905, 400, 880, 240, RED, 5, '2 14')
    b += chip(330, 860, 'TKBT 1', WHITE, NAVY9, 46) + chip(1250, 480, 'TKBT 2', RED, WHITE, 46)
    b += rope(470, 840, 610, 840, WHITE, 6, '4 14') + rope(1020, 460, 1110, 460, RED, 6, '4 14')
    return frame(b, 'TKBT')


def rescue():
    b = facade(150, 230, 520, 880, cols=5, rows=9, lit={(3, 2)})
    b += anchor(940, 190) + anchor(1060, 190)
    b += f'<rect x="760" y="160" width="460" height="22" rx="8" fill="{NAVY5}"/>'
    b += rope(940, 212, 960, 560) + rope(1060, 212, 1000, 560, RED)
    b += tech(970, 600, 1.0)
    b += rope(1000, 640, 1010, 760, RED, 7)
    b += tech(1010, 800, 1.0, helmet=WHITE, flip=True)
    # palang medis
    b += f'<circle cx="1330" cy="640" r="120" fill="{RED}"/><rect x="1310" y="580" width="40" height="120" rx="8" fill="{WHITE}"/><rect x="1270" y="620" width="120" height="40" rx="8" fill="{WHITE}"/>'
    # jam (uji waktu)
    b += f'<circle cx="1330" cy="930" r="90" fill="none" stroke="{WHITE}" stroke-width="14"/><path d="M1330 930 v-52 m0 52 l40 24" stroke="{WHITE}" stroke-width="12" stroke-linecap="round"/>'
    return frame(b, 'RESCUE')


def audit():
    # papan klip
    x, y, w, h = 420, 260, 640, 820
    b = f'<rect x="{x + 16}" y="{y + 20}" width="{w}" height="{h}" rx="30" fill="{NAVY95}" fill-opacity="0.6"/>'
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="{WHITE}"/>'
    b += f'<rect x="{x + w / 2 - 120}" y="{y - 40}" width="240" height="90" rx="20" fill="{STEEL3}"/>'
    for i in range(5):
        yy = y + 170 + i * 130
        done = i < 4
        b += f'<rect x="{x + 60}" y="{yy - 40}" width="64" height="64" rx="12" fill="none" stroke="{NAVY5}" stroke-width="8"/>'
        if done:
            b += check(x + 72, yy - 10, 0.9)
        b += f'<rect x="{x + 160}" y="{yy - 20}" width="{360 - (i % 3) * 60}" height="20" rx="10" fill="{STEEL2}"/>'
    b += helmet(1260, 900, 0.9)
    b += f'<circle cx="1250" cy="470" r="110" fill="{RED}"/>' + text('K3', 1250, 500, 84, WHITE, 'middle', 2)
    return frame(b, 'AUDIT K3')


def doc(x, y, w, h, title, rows=6):
    b = f'<rect x="{x + 16}" y="{y + 20}" width="{w}" height="{h}" rx="22" fill="{NAVY95}" fill-opacity="0.6"/>'
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{WHITE}"/>'
    b += f'<path d="M{x + w - 110} {y} h110 v110 Z" fill="{STEEL2}"/>'
    b += text(title, x + 50, y + 110, 56, NAVY9, track=2)
    for i in range(rows):
        b += f'<rect x="{x + 50}" y="{y + 170 + i * 52}" width="{w - 120 - (i % 3) * 60}" height="14" rx="7" fill="{STEEL2}"/>'
    return b


def permenaker():
    b = doc(150, 270, 560, 780, '9/2016', 9)
    b += f'<rect x="150" y="270" width="560" height="22" rx="11" fill="{RED}"/>'
    labels = ['1', '2', '3', '4', '5']
    for i, l in enumerate(labels):
        y = 300 + i * 150
        b += f'<rect x="830" y="{y}" width="620" height="110" rx="24" fill="{NAVY7}" stroke="{NAVY5}" stroke-width="5"/>'
        b += f'<circle cx="900" cy="{y + 55}" r="38" fill="{RED}"/>' + text(l, 900, y + 72, 46, WHITE, 'middle')
        b += f'<rect x="970" y="{y + 40}" width="{380 - (i % 3) * 70}" height="16" rx="8" fill="{STEEL2}"/>'
        b += f'<rect x="970" y="{y + 68}" width="{220 - (i % 2) * 50}" height="12" rx="6" fill="{NAVY3}"/>'
        b += check(1380, y + 58, 0.8)
    return frame(b, 'PERMENAKER')


def descender(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<rect x="-60" y="-120" width="120" height="240" rx="50" fill="{STEEL2}"/>'
            f'<rect x="-36" y="-90" width="72" height="150" rx="30" fill="{NAVY7}"/>'
            f'<circle cx="0" cy="-40" r="20" fill="{STEEL3}"/><circle cx="0" cy="30" r="20" fill="{STEEL3}"/>'
            f'<path d="M50 -60 L150 -150" stroke="{RED}" stroke-width="26" stroke-linecap="round"/>'
            f'<circle cx="0" cy="96" r="14" fill="{NAVY9}"/></g>')


def ascender(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-40 -130 h80 v170 a40 40 0 0 1 -80 0 Z" fill="{NAVY3}"/>'
            f'<rect x="-30" y="-120" width="34" height="120" rx="10" fill="{NAVY7}"/>'
            f'<path d="M40 -60 q90 20 80 140 q-10 80 -90 70" fill="none" stroke="{RED}" stroke-width="30" stroke-linecap="round"/>'
            f'</g>')


def equipment():
    b = helmet(360, 470, 1.1)
    b += descender(760, 560, 1.0) + ascender(1100, 560, 1.0)
    b += carabiner(1380, 560, 0.9, STEEL2, 15)
    for r in (150, 115, 80):
        b += f'<ellipse cx="470" cy="900" rx="{r * 1.5}" ry="{r * 0.5}" fill="none" stroke="{WHITE if r != 115 else RED}" stroke-width="16"/>'
    # harness sederhana
    b += f'<g transform="translate(1050 930)"><path d="M-160 -90 Q0 40 160 -90" fill="none" stroke="{RED}" stroke-width="26" stroke-linecap="round"/>'
    b += f'<path d="M-150 -60 Q-180 60 -90 110 M150 -60 Q180 60 90 110" fill="none" stroke="{RED7}" stroke-width="22" stroke-linecap="round"/>'
    b += f'<circle cx="0" cy="-30" r="26" fill="none" stroke="{STEEL2}" stroke-width="10"/></g>'
    return frame(b, 'GEAR')


def harness_fig():
    # torso siluet dengan harness
    cx = 760
    b = f'<circle cx="{cx}" cy="300" r="80" fill="{NAVY5}"/>'
    b += f'<path d="M{cx - 190} 1100 L{cx - 170} 470 Q{cx} 380 {cx + 170} 470 L{cx + 190} 1100 Z" fill="{NAVY5}"/>'
    b += f'<path d="M{cx - 120} 430 L{cx - 60} 760 M{cx + 120} 430 L{cx + 60} 760" stroke="{RED}" stroke-width="34" stroke-linecap="round"/>'
    b += f'<rect x="{cx - 150}" y="600" width="300" height="36" rx="18" fill="{RED}"/>'
    b += f'<path d="M{cx - 60} 760 Q{cx - 160} 900 {cx - 120} 1060 M{cx + 60} 760 Q{cx + 160} 900 {cx + 120} 1060" fill="none" stroke="{RED}" stroke-width="34" stroke-linecap="round"/>'
    b += f'<rect x="{cx - 170}" y="860" width="340" height="36" rx="18" fill="{RED7}"/>'
    b += f'<circle cx="{cx}" cy="618" r="30" fill="none" stroke="{STEEL2}" stroke-width="12"/>'
    b += f'<circle cx="{cx}" cy="760" r="34" fill="none" stroke="{STEEL2}" stroke-width="12"/>'
    b += chip(1200, 640, 'A', WHITE, NAVY9, 60) + rope(1150, 620, cx + 40, 620, WHITE, 6, '4 14')
    b += f'<circle cx="1260" cy="900" r="100" fill="{RED}"/>' + check(1210, 910, 1.6, WHITE)
    return frame(b, 'HARNESS')


def salary():
    b = ''
    for i, h in enumerate([280, 420, 600]):
        x = 380 + i * 300
        b += f'<rect x="{x}" y="{1060 - h}" width="200" height="{h}" rx="20" fill="{RED if i == 2 else NAVY5}"/>'
        b += text(f'TKPK {i + 1}', x + 100, 1040 - h - 30, 44, WHITE, 'middle', 2)
    b += f'<path d="M330 900 L700 740 L980 620 L1300 380" fill="none" stroke="{WHITE}" stroke-width="12" stroke-linecap="round" stroke-dasharray="4 24"/>'
    b += f'<path d="M1262 368 l50 6 l-14 48" fill="none" stroke="{WHITE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    b += f'<circle cx="1330" cy="760" r="120" fill="{WHITE}"/>' + text('Rp', 1330, 790, 84, RED, 'middle')
    return frame(b, 'GAJI · SALARY')


def irata():
    b = certificate(160, 330, 560, 680, 'IRATA', NAVY5) + certificate(880, 330, 560, 680, 'TKPK')
    # globe pada IRATA
    b += f'<circle cx="420" cy="760" r="0" fill="none"/>'
    b += f'<circle cx="800" cy="670" r="74" fill="{WHITE}"/>' + text('VS', 800, 690, 56, RED, 'middle', 2)
    return frame(b, 'INTERNATIONAL · KEMNAKER')


def gondola():
    b = facade(560, 300, 480, 800, cols=5, rows=9, lit={(2, 1), (4, 3)})
    # gondola kiri
    b += f'<rect x="300" y="250" width="320" height="40" rx="10" fill="{STEEL3}"/>'
    b += rope(340, 290, 340, 620, STEEL2, 6) + rope(520, 290, 520, 620, STEEL2, 6)
    b += f'<rect x="300" y="620" width="260" height="110" rx="10" fill="{STEEL3}"/><rect x="300" y="620" width="260" height="20" fill="{STEEL2}"/>'
    b += f'<circle cx="380" cy="590" r="22" fill="#f1c7a5"/><path d="M354 586 a26 26 0 0 1 52 0 Z" fill="{WHITE}"/>'
    # rope access kanan
    b += anchor(940, 262) + anchor(1010, 262)
    b += rope(940, 284, 1060, 640) + rope(1010, 284, 1080, 640, RED)
    b += tech(1075, 690, 0.9)
    b += f'<circle cx="1330" cy="560" r="80" fill="{RED}"/>' + text('VS', 1330, 580, 54, WHITE, 'middle', 2)
    return frame(b, 'GONDOLA · ROPE')


def anchors():
    b = f'<rect x="100" y="620" width="1400" height="480" fill="{NAVY7}"/><rect x="100" y="590" width="1400" height="40" fill="{NAVY5}"/>'
    for i in range(6):
        b += f'<rect x="{150 + i * 230}" y="700" width="190" height="120" fill="{NAVY3}" fill-opacity="0.15"/>'
    # dua angkur
    for x, col in ((560, WHITE), (1040, RED)):
        b += f'<rect x="{x - 60}" y="560" width="120" height="40" rx="8" fill="{STEEL3}"/>'
        b += f'<circle cx="{x}" cy="520" r="44" fill="none" stroke="{STEEL2}" stroke-width="18"/>'
        b += carabiner(x, 420, 0.5, STEEL2, 0)
    b += rope(560, 460, 760, 1100, WHITE, 9) + rope(1040, 460, 840, 1100, RED, 9)
    b += chip(800, 330, '12 kN', RED, WHITE, 48)
    return frame(b, 'ANCHOR')


def training_choice():
    b = tower(150, 300, 420, 800)
    x, y, w, h = 760, 270, 640, 800
    b += f'<rect x="{x + 16}" y="{y + 20}" width="{w}" height="{h}" rx="30" fill="{NAVY95}" fill-opacity="0.6"/>'
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="{WHITE}"/>'
    for i in range(7):
        yy = y + 110 + i * 100
        b += f'<rect x="{x + 50}" y="{yy - 36}" width="56" height="56" rx="12" fill="none" stroke="{NAVY5}" stroke-width="7"/>'
        b += check(x + 60, yy - 10, 0.8)
        b += f'<rect x="{x + 140}" y="{yy - 18}" width="{380 - (i % 3) * 70}" height="18" rx="9" fill="{STEEL2}"/>'
    return frame(b, 'PJK3 · KEMNAKER')


def fall_systems():
    b = ''
    titles = ['RESTRAINT', 'POSITIONING', 'ARREST']
    for i, t in enumerate(titles):
        x = 160 + i * 440
        b += f'<rect x="{x}" y="320" width="400" height="760" rx="26" fill="{NAVY7}" stroke="{NAVY5}" stroke-width="6"/>'
        b += text(t, x + 200, 400, 40 if len(t) < 10 else 34, WHITE, 'middle', 2)
    # 1 restraint: atap + tepi, orang ditahan
    x = 160
    b += f'<rect x="{x + 20}" y="760" width="300" height="24" fill="{STEEL3}"/>'
    b += f'<path d="M{x + 320} 784 v260" stroke="{RED}" stroke-width="8" stroke-dasharray="6 14"/>'
    b += f'<circle cx="{x + 60}" cy="740" r="18" fill="{STEEL2}"/>' + rope(x + 60, 740, x + 200, 640, WHITE, 6)
    b += tech(x + 210, 560, 0.55)
    b += f'<rect x="{x + 260}" y="700" width="10" height="60" fill="{RED}"/>'
    # 2 positioning: tiang + lanyard
    x = 600
    b += f'<rect x="{x + 230}" y="460" width="40" height="600" fill="{STEEL3}"/>'
    b += tech(x + 160, 700, 0.6)
    b += f'<path d="M{x + 160} 690 Q{x + 270} 640 {x + 250} 720" fill="none" stroke="{RED}" stroke-width="10"/>'
    # 3 arrest: angkur + lanyard + jarak bebas
    x = 1040
    b += anchor(x + 200, 470) + rope(x + 200, 492, x + 200, 640, RED, 8)
    b += tech(x + 200, 690, 0.6)
    b += f'<path d="M{x + 330} 520 v460 m-24 -36 l24 36 l24 -36 M{x + 306} 556 l24 -36 l24 36" fill="none" stroke="{WHITE}" stroke-width="8" stroke-linecap="round"/>'
    b += f'<rect x="{x + 40}" y="1000" width="320" height="16" fill="{STEEL3}"/>'
    return frame(b, 'FALL PROTECTION')


def suspension():
    b = f'<rect x="560" y="200" width="700" height="24" rx="8" fill="{NAVY5}"/>'
    b += anchor(900, 250) + rope(900, 272, 905, 600, RED, 8)
    b += tech(905, 640, 1.25)
    b += f'<circle cx="370" cy="560" r="170" fill="none" stroke="{WHITE}" stroke-width="22"/>'
    b += f'<path d="M370 560 v-110 m0 110 l80 50" stroke="{RED}" stroke-width="18" stroke-linecap="round"/>'
    b += f'<path d="M1330 760 l110 190 h-220 Z" fill="{RED}"/>' + text('!', 1330, 925, 120, WHITE, 'middle')
    b += f'<path d="M820 980 q85 40 170 0" fill="none" stroke="{STEEL3}" stroke-width="10" stroke-dasharray="4 18"/>'
    return frame(b, 'SUSPENSION')


def prepare_tkpk1():
    x, y, w, h = 160, 280, 560, 780
    b = f'<rect x="{x + 16}" y="{y + 20}" width="{w}" height="{h}" rx="30" fill="{NAVY95}" fill-opacity="0.6"/>'
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="{WHITE}"/>'
    b += f'<rect x="{x + w / 2 - 110}" y="{y - 40}" width="220" height="86" rx="20" fill="{STEEL3}"/>'
    for i in range(6):
        yy = y + 130 + i * 105
        b += f'<rect x="{x + 50}" y="{yy - 34}" width="56" height="56" rx="12" fill="none" stroke="{NAVY5}" stroke-width="7"/>'
        if i < 5:
            b += check(x + 60, yy - 8, 0.8)
        b += f'<rect x="{x + 140}" y="{yy - 16}" width="{330 - (i % 3) * 60}" height="18" rx="9" fill="{STEEL2}"/>'
    b += helmet(1080, 520, 1.3)
    # sepatu safety
    b += f'<path d="M880 900 h170 v-110 h90 v110 q120 10 150 70 v40 h-410 Z" fill="{NAVY3}"/>'
    b += f'<rect x="880" y="980" width="410" height="34" rx="12" fill="{RED}"/>'
    return frame(b, 'TKPK 1')


def industrial():
    # tangki
    b = f'<rect x="180" y="560" width="620" height="520" fill="{NAVY7}" stroke="{NAVY5}" stroke-width="6"/>'
    b += f'<path d="M180 560 Q490 430 800 560 Z" fill="{NAVY5}"/>'
    for i in range(1, 5):
        b += f'<line x1="180" y1="{560 + i * 104}" x2="800" y2="{560 + i * 104}" stroke="{NAVY3}" stroke-opacity="0.35" stroke-width="4"/>'
    b += anchor(470, 470) + rope(470, 492, 560, 760) + rope(510, 488, 585, 760, RED)
    b += tech(575, 800, 0.85)
    # cerobong
    b += f'<path d="M1040 1080 L1080 300 h140 L1260 1080 Z" fill="{NAVY7}" stroke="{NAVY5}" stroke-width="6"/>'
    for yy in (380, 460):
        b += f'<rect x="1072" y="{yy}" width="156" height="26" fill="{RED}"/>'
    b += f'<ellipse cx="1180" cy="250" rx="70" ry="36" fill="{STEEL3}" fill-opacity="0.35"/>'
    b += f'<ellipse cx="1240" cy="200" rx="50" ry="26" fill="{STEEL3}" fill-opacity="0.25"/>'
    b += f'<circle cx="1390" cy="760" r="90" fill="none" stroke="{WHITE}" stroke-width="16"/>' + rope(1454, 824, 1520, 890, WHITE, 24)
    return frame(b, 'INDUSTRY')


def knots():
    b = ''
    # tali vertikal dengan tiga simpul bergaya
    for x, col in ((420, WHITE), (800, RED), (1180, WHITE)):
        b += rope(x, 260, x, 1080, col, 14)
    # figure eight
    b += f'<path d="M420 430 c120 0 120 160 0 160 c-120 0 -120 160 0 160 c120 0 120 -160 0 -160 c-120 0 -120 -160 0 -160" fill="none" stroke="{WHITE}" stroke-width="22"/>'
    b += f'<ellipse cx="420" cy="860" rx="60" ry="90" fill="none" stroke="{WHITE}" stroke-width="18"/>'
    # butterfly
    b += f'<path d="M800 520 c160 -40 160 220 0 160 c-160 60 -160 -200 0 -160" fill="none" stroke="{RED}" stroke-width="22"/>'
    b += f'<ellipse cx="800" cy="440" rx="70" ry="80" fill="none" stroke="{RED}" stroke-width="18"/>'
    # stopper knot di ujung
    b += f'<rect x="1140" y="900" width="80" height="120" rx="34" fill="{WHITE}"/>'
    b += f'<path d="M1140 930 h80 M1140 965 h80 M1140 1000 h80" stroke="{NAVY7}" stroke-width="8"/>'
    b += chip(420, 330, '8', WHITE, NAVY9, 44) + chip(800, 330, 'BUTTERFLY', RED, WHITE, 34) + chip(1180, 330, 'STOPPER', WHITE, NAVY9, 34)
    return frame(b, 'KNOTS')


def permit():
    x, y, w, h = 200, 260, 640, 820
    b = f'<rect x="{x + 16}" y="{y + 20}" width="{w}" height="{h}" rx="26" fill="{NAVY95}" fill-opacity="0.6"/>'
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="{WHITE}"/>'
    b += f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="12" fill="{RED}"/><rect x="{x}" y="{y + 12}" width="{w}" height="12" fill="{RED}"/>'
    b += text('PERMIT', x + 50, y + 120, 60, NAVY9, track=3)
    for i in range(5):
        yy = y + 210 + i * 90
        b += check(x + 55, yy, 0.75)
        b += f'<rect x="{x + 130}" y="{yy - 18}" width="{400 - (i % 3) * 70}" height="18" rx="9" fill="{STEEL2}"/>'
    b += f'<path d="M{x + 60} {y + h - 110} c40 -50 70 30 110 -10 s60 -40 90 10" fill="none" stroke="{NAVY5}" stroke-width="7"/>'
    b += f'<rect x="{x + 50}" y="{y + h - 80}" width="260" height="6" fill="{NAVY3}"/>'
    b += f'<rect x="{x + 360}" y="{y + h - 80}" width="230" height="6" fill="{NAVY3}"/>'
    # angin & helm
    for i, yy in enumerate((430, 510, 590)):
        b += f'<path d="M1000 {yy} h{260 - i * 50} q60 0 60 -40 t-60 -40" fill="none" stroke="{WHITE}" stroke-width="14" stroke-linecap="round"/>'
    b += helmet(1180, 900, 1.0)
    return frame(b, 'PERMIT')


def inhouse():
    # papan tulis + tiga peserta
    b = f'<rect x="180" y="300" width="760" height="460" rx="20" fill="{NAVY7}" stroke="{NAVY5}" stroke-width="8"/>'
    b += text('TKPK · TKBT', 240, 410, 64, WHITE, track=3)
    for i in range(3):
        b += f'<rect x="240" y="{470 + i * 70}" width="{520 - i * 90}" height="20" rx="10" fill="{STEEL3}"/>'
    b += check(780, 650, 1.4)
    for k, x in enumerate((300, 560, 820)):
        b += f'<circle cx="{x}" cy="880" r="46" fill="#f1c7a5"/>'
        b += f'<path d="M{x - 52} 880 a52 52 0 0 1 104 0 Z" fill="{RED if k == 1 else WHITE}"/>'
        b += f'<rect x="{x - 70}" y="940" width="140" height="160" rx="50" fill="{STEEL2}"/>'
    b += tower(1080, 300, 340, 780)
    return frame(b, 'IN-HOUSE')


def weather():
    b = facade(160, 420, 460, 680, cols=4, rows=7, lit={(2, 1)})
    b += anchor(500, 380) + rope(500, 402, 520, 720) + rope(560, 402, 545, 720, RED)
    b += tech(535, 760, 0.85)
    # awan
    b += f'<g fill="{STEEL3}"><circle cx="980" cy="380" r="110"/><circle cx="1120" cy="330" r="140"/><circle cx="1270" cy="390" r="100"/><rect x="900" y="380" width="460" height="110" rx="55"/></g>'
    b += f'<path d="M1110 500 l-60 150 h70 l-50 160 l140 -200 h-80 l50 -110 Z" fill="{RED}"/>'
    for x in (940, 1000, 1240, 1300, 1180):
        b += rope(x, 540, x - 30, 620, WHITE, 8)
    for i, yy in enumerate((880, 950)):
        b += f'<path d="M820 {yy} h{360 - i * 80} q60 0 60 -40 t-60 -40" fill="none" stroke="{WHITE}" stroke-width="14" stroke-linecap="round"/>'
    return frame(b, 'WEATHER')


def rope_care():
    for r, c in ((210, WHITE), (165, RED), (120, WHITE), (75, RED)):
        pass
    b = ''
    for r in (200, 160, 120, 80):
        b += f'<ellipse cx="560" cy="700" rx="{r * 1.5}" ry="{r * 0.6}" fill="none" stroke="{WHITE if r % 80 else RED}" stroke-width="18"/>'
    b += f'<circle cx="900" cy="520" r="130" fill="{NAVY3}" fill-opacity="0.18" stroke="{WHITE}" stroke-width="20"/>' + rope(992, 612, 1100, 720, WHITE, 32)
    b += check(845, 525, 1.6)
    # ember
    b += f'<path d="M1150 760 h300 l-40 300 h-220 Z" fill="{NAVY5}"/><rect x="1140" y="740" width="320" height="34" rx="12" fill="{STEEL3}"/>'
    b += f'<path d="M1170 760 q130 -160 260 0" fill="none" stroke="{STEEL2}" stroke-width="10"/>'
    for x, y in ((1230, 700), (1300, 670), (1370, 705)):
        b += f'<circle cx="{x}" cy="{y}" r="18" fill="{WHITE}" fill-opacity="0.8"/>'
    b += f'<circle cx="1330" cy="380" r="80" fill="{RED}"/>' + text('UV', 1330, 405, 64, WHITE, 'middle', 2)
    b += rope(1270, 320, 1390, 440, WHITE, 12)
    return frame(b, 'ROPE CARE')


def vendor():
    b = facade(1040, 300, 380, 800, cols=4, rows=9, lit={(3, 2)})
    b += anchor(1200, 262) + rope(1200, 284, 1215, 640) + rope(1260, 284, 1240, 640, RED)
    b += tech(1230, 680, 0.75)
    # map dokumen
    b += f'<path d="M160 360 h220 l40 50 h400 v640 h-660 Z" fill="{RED7}"/>'
    b += f'<rect x="200" y="420" width="560" height="620" rx="16" fill="{WHITE}"/>'
    for i in range(8):
        yy = 490 + i * 70
        b += check(235, yy, 0.6)
        b += f'<rect x="300" y="{yy - 14}" width="{380 - (i % 3) * 70}" height="16" rx="8" fill="{STEEL2}"/>'
    b += chip(480, 380, '8', RED, WHITE, 44)
    return frame(b, 'VENDOR')


def glossary():
    # buku terbuka
    b = f'<path d="M800 380 C 650 320 360 320 220 360 V 1020 C 360 980 650 980 800 1040 Z" fill="{WHITE}"/>'
    b += f'<path d="M800 380 C 950 320 1240 320 1380 360 V 1020 C 1240 980 950 980 800 1040 Z" fill="{STEEL2}"/>'
    b += rope(800, 380, 800, 1040, NAVY5, 8)
    b += text('A–Z', 510, 520, 110, NAVY9, 'middle', 4)
    for i in range(4):
        b += f'<rect x="300" y="{600 + i * 80}" width="{420 - (i % 2) * 90}" height="18" rx="9" fill="{STEEL3}"/>'
    b += carabiner(960, 640, 0.9, NAVY5, 10) + helmet(1180, 600, 0.75)
    b += f'<path d="M920 900 q80 -80 160 0 t160 0" fill="none" stroke="{RED}" stroke-width="16"/>'
    return frame(b, 'GLOSSARY')


def verify_cert():
    b = certificate(220, 300, 760, 560, 'K3', RED)
    # kaca pembesar
    b += f'<circle cx="1120" cy="640" r="190" fill="{NAVY7}" fill-opacity="0.6" stroke="{WHITE}" stroke-width="30"/>'
    b += f'<line x1="1255" y1="775" x2="1420" y2="940" stroke="{WHITE}" stroke-width="54" stroke-linecap="round"/>'
    b += check(1120, 640, 1.4)
    b += chip(600, 960, 'ID · No. · EXP', WHITE, NAVY9, 40)
    return frame(b, 'VERIFY')


def fitness():
    b = helmet(420, 520, 1.6)
    # garis detak jantung
    b += f'<path d="M160 860 H520 L580 760 L650 980 L720 700 L780 860 H1000" fill="none" stroke="{RED}" stroke-width="18" stroke-linejoin="round" stroke-linecap="round"/>'
    # papan klip
    x, y = 1020, 300
    b += f'<rect x="{x}" y="{y}" width="420" height="600" rx="26" fill="{WHITE}"/>'
    b += f'<rect x="{x + 130}" y="{y - 34}" width="160" height="70" rx="16" fill="{STEEL3}"/>'
    for i in range(5):
        yy = y + 120 + i * 95
        b += check(x + 60, yy, 0.6)
        b += f'<rect x="{x + 120}" y="{yy - 10}" width="{240 - (i % 2) * 60}" height="18" rx="9" fill="{STEEL2}"/>'
    return frame(b, 'FIT TO WORK')


def ladder():
    b = facade(820, 260, 600, 840, cols=5, rows=8)
    # tangga sandar (sudut ~75 derajat)
    x0, y0, x1, y1 = 600, 1090, 820, 300
    for dx in (0, 110):
        b += f'<line x1="{x0 + dx}" y1="{y0}" x2="{x1 + dx}" y2="{y1}" stroke="{RED}" stroke-width="22" stroke-linecap="round"/>'
    for i in range(1, 10):
        t = i / 10
        xa, ya = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        b += f'<line x1="{xa:.0f}" y1="{ya:.0f}" x2="{xa + 110:.0f}" y2="{ya:.0f}" stroke="{WHITE}" stroke-width="14"/>'
    # penanda sudut 1:4
    b += f'<path d="M600 1090 H820 V900" fill="none" stroke="{STEEL3}" stroke-width="6" stroke-dasharray="18 14"/>'
    b += f'<circle cx="340" cy="700" r="150" fill="{RED}"/>' + text('75°', 340, 735, 96, WHITE, 'middle', 2)
    b += chip(340, 960, '1 : 4', WHITE, NAVY9, 52)
    return frame(b, 'LADDER')


def pickoff():
    b = facade(150, 260, 520, 840, cols=5, rows=9)
    b += f'<rect x="760" y="160" width="520" height="22" rx="8" fill="{NAVY5}"/>'
    b += anchor(900, 190) + anchor(1000, 190) + anchor(1130, 190) + anchor(1230, 190)
    # tali korban
    b += rope(900, 212, 930, 720) + rope(1000, 212, 970, 720, RED)
    b += tech(950, 760, 0.95, helmet=WHITE)
    # tali penolong
    b += rope(1130, 212, 1110, 620) + rope(1230, 212, 1170, 620, RED)
    b += tech(1140, 660, 0.95, flip=True)
    b += rope(1140, 700, 960, 790, STEEL2, 8, '16 12')
    return frame(b, 'PICK-OFF')


def supervisor():
    b = facade(820, 300, 600, 800, cols=5, rows=8)
    b += anchor(980, 262) + anchor(1260, 262)
    b += rope(980, 284, 990, 640) + rope(1020, 284, 1010, 640, RED)
    b += tech(1000, 680, 0.75)
    b += rope(1260, 284, 1250, 520) + rope(1300, 284, 1280, 520, RED)
    b += tech(1265, 560, 0.75, helmet=WHITE, flip=True)
    # papan rencana kerja
    b += f'<rect x="200" y="380" width="480" height="620" rx="26" fill="{WHITE}"/>'
    b += f'<rect x="340" y="346" width="200" height="70" rx="16" fill="{STEEL3}"/>'
    for i in range(5):
        yy = 500 + i * 95
        b += check(260, yy, 0.6)
        b += f'<rect x="320" y="{yy - 10}" width="{300 - (i % 2) * 80}" height="18" rx="9" fill="{STEEL2}"/>'
    b += chip(440, 1040, 'TKPK 3', RED, WHITE, 44)
    return frame(b, 'SUPERVISOR')


ARTS = {
    'apa-itu-rope-access': what_is,
    'inspeksi-tanpa-perancah': vs_scaffold,
    'karier-akses-tali-indonesia': career,
    'memeriksa-apd-akses-tali': ppe,
    'memilih-sertifikasi-akses-tali': certification_choice,
    'sertifikasi-k3-kemnaker-vs-bnsp': kemnaker_bnsp,
    'perbedaan-tkbt-1-dan-tkbt-2': tkbt,
    'rencana-penyelamatan-yang-teruji': rescue,
    'kesiapan-audit-k3-ketinggian': audit,
    'permenaker-9-tahun-2016-k3-ketinggian': permenaker,
    'peralatan-rope-access-dan-fungsinya': equipment,
    'cara-memakai-full-body-harness': harness_fig,
    'gaji-teknisi-rope-access': salary,
    'sertifikat-irata-vs-tkpk-kemnaker': irata,
    'rope-access-vs-gondola': gondola,
    'titik-angkur-rope-access': anchors,
    'cara-memilih-tempat-pelatihan-rope-access': training_choice,
    'fall-arrest-vs-fall-restraint': fall_systems,
    'suspension-trauma-bahaya-tergantung-di-harness': suspension,
    'persiapan-ikut-pelatihan-tkpk-1': prepare_tkpk1,
    'rope-access-industri-tangki-cerobong-menara': industrial,
    'simpul-dasar-rope-access': knots,
    'izin-kerja-di-ketinggian': permit,
    'pelatihan-k3-ketinggian-in-house-perusahaan': inhouse,
    'bekerja-di-ketinggian-saat-cuaca-buruk': weather,
    'perawatan-tali-rope-access': rope_care,
    'cara-memilih-vendor-rope-access': vendor,
    'istilah-rope-access': glossary,
    'cara-cek-keaslian-sertifikat-k3-ketinggian': verify_cert,
    'syarat-kesehatan-pekerja-ketinggian': fitness,
    'cara-aman-bekerja-dengan-tangga': ladder,
    'dasar-penyelamatan-rekan-di-tali': pickoff,
    'tugas-dan-tanggung-jawab-tkpk-tingkat-3': supervisor,
}


if __name__ == '__main__':
    out = Path(__file__).resolve().parent / 'out'
    out.mkdir(exist_ok=True)
    wanted = sys.argv[1:] or list(ARTS)
    for slug in wanted:
        if slug not in ARTS:
            sys.exit(f'Slug tidak dikenal: {slug}. Tambahkan dulu ke ARTS.')
        (out / f'{slug}.svg').write_text(ARTS[slug]())
        print(f'out/{slug}.svg')

"""Ubah teks menjadi path SVG memakai font merek Archivo (tanpa bergantung font sistem)."""
import io
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from pathlib import Path

_FONT = Path(__file__).resolve().parents[2] / 'src/assets/fonts/archivo-latin-wdth112.woff2'
_f=TTFont(_FONT)
if 'fvar' in _f:
    axes={a.axisTag:a for a in _f['fvar'].axes}
    loc={'wght':800} if 'wght' in axes else {}
    _f=instantiateVariableFont(_f,loc)
_gs=_f.getGlyphSet(); _cmap=_f.getBestCmap(); _upm=_f['head'].unitsPerEm; _hm=_f['hmtx']
def width(text,size,track=0):
    w=0
    for ch in text:
        g=_cmap.get(ord(ch)); w+=_hm[g][0]*size/_upm+track if g else size*0.3
    return w-track if text else 0
def text(t,x,y,size,fill,anchor='start',track=0):
    if anchor=='middle': x-=width(t,size,track)/2
    elif anchor=='end': x-=width(t,size,track)
    s=size/_upm; out=[]
    for ch in t:
        g=_cmap.get(ord(ch))
        if not g: x+=size*0.3; continue
        pen=SVGPathPen(_gs); tp=TransformPen(pen,(s,0,0,-s,x,y)); _gs[g].draw(tp)
        d=pen.getCommands()
        if d: out.append(d)
        x+=_hm[g][0]*s+track
    return f'<path fill="{fill}" d="{" ".join(out)}"/>'

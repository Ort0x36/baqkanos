"""Logo da Baqkano's redesenhado em vetor (SVG), a partir do selo do Instagram (docs/ig/logo.jpg):
círculo preto, aros dourados, BAQKANO'S em arco no topo, escudo com as cores de Portugal e da Irlanda,
pastéis de nata no escudo, fitas com as bandeiras, "PORTUGAL & IRELAND / IN EVERY BITE" embaixo e trevos.
As letras viram curvas (Zilla Slab Bold, fontTools) para o SVG não depender de fonte.
Uso: from logo import marca  ->  string <svg>. Rodar direto grava ../logo.svg."""
import math, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

HERE = pathlib.Path(__file__).resolve().parent
FONTE = TTFont(str(HERE / "fontes-logo" / "ZillaSlab-Bold.ttf"))
GS = FONTE.getGlyphSet(); CMAP = FONTE.getBestCmap(); UPM = FONTE["head"].unitsPerEm
HMTX = FONTE["hmtx"]


def r1(s):
    import re
    return re.sub(r"-?\d+\.\d+", lambda m: ("%.1f" % float(m.group())).rstrip("0").rstrip("."), s)


def glifo(ch):
    nome = CMAP[ord(ch)]
    pen = SVGPathPen(GS); GS[nome].draw(pen)
    return pen.getCommands(), HMTX[nome][0]


def arco(texto, tam, raio, cx=100, cy=100, embaixo=False, track=0.0, fill="#F4E7C8", extra=""):
    """Texto em arco centrado no topo (ou embaixo, legível da esquerda para a direita)."""
    s = tam / UPM
    itens = [glifo(c) for c in texto]
    adv = [a * s + track for _, a in itens]
    total = sum(adv) - track
    cap = 0.7 * tam
    r_ref = raio if not embaixo else raio + cap * 0.0
    pos = -total / 2; out = []
    for (d, a), w in zip(itens, adv):
        meio = pos + a * s / 2
        th = math.degrees(meio / r_ref)
        if d.strip():
            if not embaixo:
                tr = f"translate({cx} {cy}) rotate({th:.2f}) translate({-a*s/2:.2f} {-raio:.2f}) scale({s:.4f} {-s:.4f})"
            else:
                tr = f"translate({cx} {cy}) rotate({-th:.2f}) translate({-a*s/2:.2f} {raio+cap:.2f}) scale({s:.4f} {-s:.4f})"
            out.append(f'<path transform="{tr}" d="{r1(d)}"/>')
        pos += w
    return f'<g style="fill:{fill}" {extra}>' + "".join(out) + "</g>"


def nata(x, y, k=1.0, girar=0):
    """Pastel de nata visto de cima, levemente inclinado: copo de massa, borda folhada, creme e manchas queimadas."""
    rx, ry = 15 * k, 9.6 * k
    return (f'<g transform="translate({x} {y}) rotate({girar})">'
            f'<path d="M{-rx:.1f} 0 L{-rx*.86:.1f} {7*k:.1f} Q0 {13*k:.1f} {rx*.86:.1f} {7*k:.1f} L{rx:.1f} 0 Z" fill="#A9652A"/>'
            f'<path d="M{-rx*.6:.1f} {6.5*k:.1f} l1 {3.2*k:.1f} M{-rx*.2:.1f} {8.2*k:.1f} l.4 {3.4*k:.1f} M{rx*.2:.1f} {8.2*k:.1f} l-.4 {3.4*k:.1f} M{rx*.6:.1f} {6.5*k:.1f} l-1 {3.2*k:.1f}" stroke="#7A4219" stroke-width=".9"/>'
            f'<ellipse rx="{rx:.1f}" ry="{ry:.1f}" fill="#D39243"/>'
            f'<ellipse rx="{rx*.98:.1f}" ry="{ry*.95:.1f}" fill="none" stroke="#8C4F1E" stroke-width=".8"/>'
            f'<ellipse cy="{.6*k:.1f}" rx="{rx*.74:.1f}" ry="{ry*.66:.1f}" fill="#F3C65C"/>'
            f'<path d="M{-5*k:.1f} {-1*k:.1f} q2 -3 5 -1.4 q3 1.6 1 3.6 q-3 2.4 -5.4 .4 z" fill="#5A2A0E"/>'
            f'<circle cx="{5.6*k:.1f}" cy="{1.8*k:.1f}" r="{1.6*k:.1f}" fill="#6B3412"/>'
            f'<circle cx="{-1*k:.1f}" cy="{3.4*k:.1f}" r="{1.1*k:.1f}" fill="#7A3E15"/>'
            f'<circle cx="{3.4*k:.1f}" cy="{-3*k:.1f}" r="{.9*k:.1f}" fill="#7A3E15"/>'
            '</g>')


def trevo(x, y, k=1.0):
    f = "#2E9B4C"
    return (f'<g transform="translate({x} {y}) scale({k})" style="fill:{f}">'
            '<circle cx="0" cy="-2.6" r="2.3"/><circle cx="-2.4" cy=".4" r="2.3"/><circle cx="2.4" cy=".4" r="2.3"/>'
            '<path d="M-.4 1 L.4 1 L1.3 5.4 L.6 5.6 Z"/></g>')


def marca(com_id="bq"):
    i = com_id
    esc = "M66 60 H134 V98 Q134 132 100 150 Q66 132 66 98 Z"
    partes = [
        f'<svg viewBox="0 0 200 200" aria-hidden="true">',
        f'<defs><clipPath id="{i}-esc"><path d="{esc}"/></clipPath>'
        f'<clipPath id="{i}-esq"><rect x="0" y="0" width="100" height="200"/></clipPath>'
        f'<pattern id="{i}-az" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#C9D5EA"/>'
        f'<path d="M4.5 1 L5.5 3.5 L8 4.5 L5.5 5.5 L4.5 8 L3.5 5.5 L1 4.5 L3.5 3.5 Z" fill="#2453A6"/><circle cx="0" cy="0" r="1.5" fill="#2453A6"/><circle cx="9" cy="0" r="1.5" fill="#2453A6"/><circle cx="0" cy="9" r="1.5" fill="#2453A6"/><circle cx="9" cy="9" r="1.5" fill="#2453A6"/></pattern></defs>',
        '<circle cx="100" cy="100" r="99" fill="#0D0B08"/>',
        '<circle cx="100" cy="100" r="95" fill="none" stroke="#C9973E" stroke-width="2.2"/>',
        '<circle cx="100" cy="100" r="90.5" fill="none" stroke="#C9973E" stroke-width=".8"/>',
        # disco interno: azulejo à esquerda, verde celta à direita
        '<circle cx="100" cy="100" r="60" fill="#123A28"/>',
        f'<circle cx="100" cy="100" r="60" fill="url(#{i}-az)" clip-path="url(#{i}-esq)" opacity=".62"/>',
        '<g fill="none" stroke="#C9973E" stroke-width="1.1" opacity=".9"><circle cx="146" cy="74" r="4"/><circle cx="152" cy="84" r="4"/><circle cx="143" cy="84" r="4"/><circle cx="148" cy="118" r="4"/><circle cx="141" cy="127" r="4"/><circle cx="151" cy="128" r="4"/></g>',
        '<circle cx="100" cy="100" r="60" fill="none" stroke="#C9973E" stroke-width="1.6"/>',
        # fitas com as bandeiras
        '<path d="M14 96 Q26 90 40 95 L62 92 L62 124 L40 127 Q26 122 14 128 Z" fill="#0B6B35"/>',
        '<path d="M28 92.6 Q34 92 40 95 L62 92 L62 124 L40 127 Q34 124.4 28 124.6 Z" fill="#D2232A"/>',
        '<circle cx="31" cy="109" r="6.4" fill="#F2C53D"/><path d="M27.6 105.4 h6.8 v4.6 q0 3.6 -3.4 4.6 q-3.4 -1 -3.4 -4.6 z" fill="#fff" stroke="#D2232A" stroke-width=".9"/>',
        '<path d="M186 96 Q174 90 160 95 L138 92 L138 124 L160 127 Q174 122 186 128 Z" fill="#F08A2B"/>',
        '<path d="M172.6 92 Q166 92.6 160 95 L138 92 L138 124 L160 127 Q166 124.4 172.6 124.4 Z" fill="#fff"/>',
        '<path d="M159.4 94.8 L138 92 L138 124 L159.4 126.8 Q156 110 159.4 94.8 Z" fill="#169B62"/>',
        # escudo
        f'<g clip-path="url(#{i}-esc)"><rect x="66" y="58" width="14" height="94" fill="#0B6B35"/><rect x="80" y="58" width="20" height="94" fill="#D2232A"/>'
        '<rect x="100" y="58" width="11.4" height="94" fill="#169B62"/><rect x="111.4" y="58" width="11.3" height="94" fill="#F7F3EA"/><rect x="122.7" y="58" width="11.3" height="94" fill="#F08A2B"/></g>',
        f'<path d="{esc}" fill="none" stroke="#C9973E" stroke-width="2.4"/>',
        nata(100, 82, 1.18), nata(80, 101, 1.18, -6), nata(120, 101, 1.18, 6), nata(100, 116, 1.34),
        arco("BAQKANO’S", 27, 68, track=1.2, extra='stroke="#C9973E" stroke-width="22" paint-order="stroke"'),
        arco("PORTUGAL & IRELAND", 11.2, 63.5, embaixo=True, track=.5, fill="#DDB45E"),
        arco("IN EVERY BITE", 9.4, 76, embaixo=True, track=.9, fill="#DDB45E"),
        trevo(40, 150, .9), trevo(160, 150, .9),
        '</svg>',
    ]
    return "".join(partes)


if __name__ == "__main__":
    svg = marca().replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1).replace(' aria-hidden="true"', "")
    (HERE.parent / "logo.svg").write_text(svg, encoding="utf-8")
    print("logo.svg", len(svg) // 1024, "KB")

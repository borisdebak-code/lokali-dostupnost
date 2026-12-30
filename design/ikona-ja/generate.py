"""Prijedlozi ikone: lik 'JA' iz loga Kaj Ja Znam u fokusu, ruke drže pivo i pribor.
Koordinate lika prepisane su iz loga (isti oblici, mjerilo ~2x). Pokreni: python3 design/ikona-ja/generate.py"""
import os

PLUM, YELLOW, CREAM, LIGHT = '#650F4C', '#FFB951', '#FFF4DE', '#A04A86'
OUT = os.path.dirname(os.path.abspath(__file__))

# Lik iz loga: J (bez lijeve ruke), A (bez desne ruke), glava-osmerokut
J = [(140, 308), (235, 497), (308, 495), (305, 243), (387, 236), (395, 577), (180, 577), (90, 378)]
A = [(418, 578), (475, 243), (533, 236), (595, 500), (627, 500), (697, 310), (760, 318), (745, 378),
     (662, 578), (540, 578), (527, 522), (495, 522), (488, 578)]
A_HOLE = [(497, 462), (522, 462), (509, 372)]
HEAD = [(365, 62), (430, 52), (472, 95), (470, 150), (422, 192), (357, 180), (335, 118)]
L_SHOULDER, R_SHOULDER = (118, 343), (726, 346)


def poly(pts, fill, extra=''):
    return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{fill}" {extra}/>'


def arm(pts, color, w=68):
    d = 'M' + ' L'.join(f'{x} {y}' for x, y in pts)
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="miter" stroke-miterlimit="3"/>'


def figure(color, hole_bg, larm, rarm, head=None):
    return (arm([L_SHOULDER] + larm, color) + arm([R_SHOULDER] + rarm, color) + poly(J, color) + poly(A, color)
            + poly(A_HOLE, hole_bg) + poly(HEAD, head or color))


def pint(x, y, h, rot, beer, outline, foam=CREAM, brain=False):
    """Pinta; (x, y) = sredina dna, h = visina."""
    w = h * 0.72
    b = w * 0.78
    body = (f'<path d="M{-w/2} {-h} L{w/2} {-h} L{b/2} 0 L{-b/2} 0 Z" fill="{beer}" stroke="{outline}" '
            f'stroke-width="{h*0.07}" stroke-linejoin="round"/>')
    shine = f'<path d="M{w*0.3} {-h*0.82} L{b*0.28} {-h*0.12}" stroke="{CREAM}" stroke-width="{h*0.06}" stroke-linecap="round" opacity=".55"/>'
    r = w * 0.2
    bumps = [(-w*0.36, -h, r), (-w*0.12, -h-r*0.55, r*1.15), (w*0.14, -h-r*0.5, r*1.1), (w*0.38, -h, r*0.95), (0, -h+r*0.2, r)]
    fm = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{rr}" fill="{foam}"/>' for cx, cy, rr in bumps)
    fm += f'<path d="M{-w*0.42} {-h} Q{-w*0.42} {-h*0.8} {-w*0.32} {-h*0.78} Q{-w*0.24} {-h*0.8} {-w*0.24} {-h*0.95} Z" fill="{foam}"/>'
    if brain:
        s = f'stroke="#E2C48E" stroke-width="{h*0.04}" fill="none" stroke-linecap="round"'
        fm += (f'<path d="M0 {-h-r*1.6} C{-r*0.3} {-h-r*0.6},{r*0.3} {-h-r*0.1},0 {-h+r*0.9}" {s}/>'
               f'<path d="M{-w*0.3} {-h-r*0.6} C{-w*0.18} {-h-r*0.3},{-w*0.3} {-h+r*0.2},{-w*0.16} {-h+r*0.5}" {s}/>'
               f'<path d="M{w*0.3} {-h-r*0.6} C{w*0.18} {-h-r*0.3},{w*0.3} {-h+r*0.2},{w*0.16} {-h+r*0.5}" {s}/>')
    return f'<g transform="translate({x} {y}) rotate({rot})">{body}{shine}{fm}</g>'


def cutlery(x, y, h, rot, color, spread=11):
    """Vilica i nož prekriženi; (x, y) = točka gdje ih ruka drži."""
    s = h / 300
    fork = ''.join(f'<rect x="{(i-1.5)*21*s - 6.5*s}" y="{-300*s}" width="{13*s}" height="{75*s}" rx="{6.5*s}" fill="{color}"/>' for i in range(4))
    fork += f'<path d="M{-42*s} {-240*s} Q{-42*s} {-185*s} 0 {-178*s} Q{42*s} {-185*s} {42*s} {-240*s} Z" fill="{color}"/>'
    fork += f'<rect x="{-15*s}" y="{-190*s}" width="{30*s}" height="{230*s}" rx="{11*s}" fill="{color}"/>'
    knife = f'<path d="M{-12*s} {-300*s} C{44*s} {-285*s},{40*s} {-190*s},{18*s} {-150*s} L{-18*s} {-150*s} Z" fill="{color}"/>'
    knife += f'<rect x="{-17*s}" y="{-155*s}" width="{34*s}" height="{195*s}" rx="{13*s}" fill="{color}"/>'
    return (f'<g transform="translate({x} {y}) rotate({rot})"><g transform="rotate({-spread})">{fork}</g>'
            f'<g transform="rotate({spread})">{knife}</g></g>')


def icon(bg, body, box=(-240, -90, 1290, 760), split=None):
    x0, y0, w, h = box
    s = min(1024 / w, 1024 / h) * 0.94
    tx, ty = 512 - (x0 + w / 2) * s, 512 - (y0 + h / 2) * s
    back = f'<rect width="1024" height="1024" fill="{bg}"/>'
    if split:
        back += f'<rect x="{512}" width="512" height="1024" fill="{split}"/>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">{back}'
            f'<g transform="translate({tx} {ty}) scale({s})">{body}</g></svg>')


UP_L = [(30, 343), (30, 140)]          # lijeva ruka: lakat pa gore
UP_R = [(815, 346), (815, 140)]        # desna ruka: lakat pa gore
BOX = (-130, -170, 1080, 790)


# 1) Konobar: ruke kratko u stranu, dlanovi gore, na njima pivo i pribor
v1 = icon(PLUM, figure(YELLOW, PLUM, [(20, 343), (20, 300)], [(825, 346), (825, 300)])
          + pint(20, 300, 250, 0, YELLOW, CREAM, brain=True) + cutlery(825, 305, 300, 0, CREAM),
          box=(-140, -40, 1100, 660))

# 2) Nazdravlje: ruke podignute, pivo nagnuto kao za zdravicu
v2 = icon(PLUM, figure(YELLOW, PLUM, UP_L, UP_R)
          + pint(40, 150, 260, -12, YELLOW, CREAM, brain=True) + cutlery(815, 150, 300, 10, CREAM), box=BOX)

# 3) Kao plakat: pozadina pola-pola, J ljubičast na žutom, A žut na ljubičastom, glava podijeljena
half = 432
clipL = f'<clipPath id="L"><rect x="-1000" y="-1000" width="{1000+half}" height="3000"/></clipPath>'
clipR = f'<clipPath id="R"><rect x="{half}" y="-1000" width="3000" height="3000"/></clipPath>'
v3_body = (f'<defs>{clipL}{clipR}</defs><g clip-path="url(#L)">{figure(PLUM, YELLOW, UP_L, UP_R)}</g>'
           f'<g clip-path="url(#R)">{figure(YELLOW, PLUM, UP_L, UP_R)}</g>'
           + pint(40, 150, 260, -12, PLUM, CREAM, foam=CREAM, brain=True) + cutlery(815, 150, 300, 10, YELLOW))
s3 = min(1024 / BOX[2], 1024 / BOX[3]) * 0.94
split_x = 512 + (half - (BOX[0] + BOX[2] / 2)) * s3
v3 = icon(YELLOW, v3_body, box=BOX).replace(
    f'<rect width="1024" height="1024" fill="{YELLOW}"/>',
    f'<rect width="1024" height="1024" fill="{YELLOW}"/><rect x="{split_x}" width="{1024-split_x}" height="1024" fill="{PLUM}"/>')

# 4) Žuta pozadina, ljubičasti lik, ruke gore
v4 = icon(YELLOW, figure(PLUM, YELLOW, UP_L, UP_R)
          + pint(40, 150, 260, -12, PLUM, CREAM, foam=CREAM, brain=True) + cutlery(815, 150, 300, 10, PLUM), box=BOX)

for i, s in enumerate([v1, v2, v3, v4], 1):
    with open(os.path.join(OUT, f'prijedlog_{i}.svg'), 'w') as f:
        f.write(s)
print('ok')

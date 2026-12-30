"""Genera el logo de Cambio Radical. Letras dibujadas a mano, sin tipografías externas."""
import math, os
AZUL, NOCHE, ROJO, BLANCO = '#0033A0', '#0A1F52', '#D52B1E', '#FFFFFF'
OUT = os.path.join(os.path.dirname(__file__), '..', 'assets')

def P(s): return [tuple(map(float, p.split(','))) for p in s.split()]
STAR = [(42+17*(1 if i%2==0 else .42)*math.sin(i*math.pi/5), 44-17*(1 if i%2==0 else .42)*math.cos(i*math.pi/5)) for i in range(10)]
UP   = P('42,22 57,42 48,42 48,60 36,60 36,42 27,42')
DOWN = P('42,62 27,42 36,42 36,24 48,24 48,42 57,42')
A = P('20,0 64,0 78,80 84,80 84,100 50,100 50,80 53,80 52,72 32,72 31,80 34,80 34,100 0,100 0,80 6,80')
G = {
 'I': (38, [P('0,0 38,0 38,20 32,20 32,80 38,80 38,100 0,100 0,80 6,80 6,20 0,20')]),
 'L': (62, [P('0,0 38,0 38,20 32,20 32,78 44,78 44,60 62,60 62,100 0,100 0,80 6,80 6,20 0,20')]),
 'D': (72, [P('0,0 60,0 72,12 72,88 60,100 0,100 0,80 6,80 6,20 0,20'), P('32,21 46,21 46,79 32,79')]),
 'O': (70, [P('12,0 58,0 70,12 70,88 58,100 12,100 0,88 0,12'), P('27,21 43,21 43,79 27,79')]),
 'C': (68, [P('12,0 56,0 68,12 68,38 43,38 43,21 26,21 26,79 43,79 43,62 68,62 68,88 56,100 12,100 0,88 0,12')]),
 'B': (70, [P('0,0 58,0 70,12 70,42 62,50 70,58 70,88 58,100 0,100 0,80 6,80 6,20 0,20'), P('32,20 45,20 45,41 32,41'), P('32,59 45,59 45,80 32,80')]),
 'R': (76, [P('0,0 60,0 72,12 72,46 62,55 70,64 70,80 76,80 76,100 46,100 46,63 32,63 32,80 38,80 38,100 0,100 0,80 6,80 6,20 0,20'), P('32,20 46,20 46,44 32,44')]),
 'M': (96, [P('0,0 30,0 48,44 66,0 96,0 96,20 90,20 90,80 96,80 96,100 62,100 62,80 66,80 66,46 54,76 42,76 30,46 30,80 34,80 34,100 0,100 0,80 6,80 6,20 0,20')]),
 'a': (84, [A, STAR]), 'u': (84, [A, UP]), 'd': (84, [A, DOWN]),
}
def word(w, x, y, sx, sy, gap=6):
    d = ''
    for ch in w:
        adv, polys = G[ch]
        for p in polys:
            d += 'M' + 'L'.join(f'{x+px*sx:.1f} {y+py*sy:.1f}' for px, py in p) + 'Z'
        x += (adv+gap)*sx
    return d, x-gap*sx

def logo():
    big, xr = word('RdDICdL', 40, 190, 1.45, 1.95, 9)
    W = xr-40
    sm, sr = word('CaMBIO', 0, 0, .98, 1.0)
    x0 = 40+(W-sr)/2
    sm, _ = word('CaMBIO', x0, 62, .98, 1.0)
    box = f'M52 40H{xr-12:.1f}V182H52Z'
    def estrella(cx, cy, r):
        return 'M' + 'L'.join(f'{cx+r*(1 if i%2==0 else .4)*math.sin(i*math.pi/5):.1f} {cy-r*(1 if i%2==0 else .4)*math.cos(i*math.pi/5):.1f}' for i in range(10)) + 'Z'
    m = (x0-52)/2                       # centro del espacio libre a cada lado de CAMBIO
    lados = estrella(52+m, 116, 50) + estrella(xr-12-m, 116, 50)
    sil = box+big
    j = 'stroke-linejoin="round"'
    body = f'''<g transform="translate(0 40) skewY(-3)">
<path d="{sil}" fill="{NOCHE}" stroke="{NOCHE}" stroke-width="52" {j}/>
<path d="{sil}" fill="{BLANCO}" stroke="{BLANCO}" stroke-width="30" {j}/>
<path d="{box}" fill="{ROJO}"/>
<path d="{lados}{sm}" fill="{BLANCO}" fill-rule="evenodd"/>
<path d="{big}" fill="{AZUL}" fill-rule="evenodd"/>
</g>'''
    return body, xr+40, 460
body, w, h = logo()
def svg(w, h, inner, vb=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w:.0f} {h:.0f}"}" role="img" aria-label="Cambio Radical">{inner}</svg>\n'
open(f'{OUT}/logo.svg', 'w').write(svg(w, h, body))
# Favicon: caja roja y A con flecha
a, _ = word('d', 7, 8, .595, .48)
open(f'{OUT}/favicon.svg', 'w').write(svg(64, 64, f'<rect width="64" height="64" rx="10" fill="{ROJO}"/><path d="{a}" fill="{BLANCO}" fill-rule="evenodd"/>'))
print(w, h)

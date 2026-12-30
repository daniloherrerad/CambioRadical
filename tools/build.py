"""Genera index.html y metodologia/index.html desde data/cifras.json. Uso: python3 tools/build.py"""
import json, os
from html import escape as e
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
D = json.load(open(f'{R}/data/cifras.json'))
APORTE = 'https://app.reveniu.com/wp/checkout-custom-link/2O59Bc8JlvEC97c2IlGSEKhlH4GQngRX'
DESC = 'Kast prometió un cambio radical en la calidad de vida para el 11 de marzo. Cuenta regresiva y las cifras de cómo vamos.'
def link(t, u): return f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
def head(t, path, desc=DESC): return f'''<!DOCTYPE html>
<html lang="es">
<head>
<!-- Google Analytics: crear propiedad para cambioradical.cl y agregar el código aquí -->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://cambioradical.cl{path}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://cambioradical.cl/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A1F52">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Archivo:wght@400;600;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
</head>
'''
nav = ''.join(f'<a href="/#{i}">{n}</a>' for i, n in [('dichos','Promesas'),('aprobacion','Aprobación')]+[(c['id'],c['nombre']) for c in D['capitulos']])
bar = f'''<header class="bar"><div class="w"><a class="logo" href="/"><img src="/assets/logo.svg" alt="Cambio Radical" width="860" height="460"></a><nav aria-label="Secciones">{nav}</nav><a class="btn" href="{APORTE}" target="_blank" rel="noopener">Haz tu aporte</a></div></header>'''
otros = ''.join(f'<li>{link(n,u)}</li>' for n, u in [('Renuncias Kast','https://renunciaskast.cl'),('Despidos Kast','https://despidoskast.cl'),('Liberados Kast','https://liberadoskast.cl'),('Recortes Hacienda','https://recorteshacienda.cl'),('Presupuesto Kast','https://presupuestokast.cl')])
foot = f'''<footer><div class="w"><div><img src="/assets/logo.svg" alt="" width="860" height="460"><p>Un proyecto de {link("Danilo Herrera","https://daniloherrera.cl")}. Sitio crítico, sin relación con el gobierno ni con partidos.</p><p><a href="/metodologia/">Cómo elegimos las cifras</a></p></div><div><h2>Más proyectos</h2><ul>{otros}</ul></div><div><h2>Ayúdanos a seguir</h2><p>Reunir y verificar estos datos toma tiempo.</p><a class="btn" href="{APORTE}" target="_blank" rel="noopener">Haz tu aporte</a></div></div></footer>'''

def cifra(c):
    antes = f'<p class="antes">Antes: {e(c["antes"])}</p>' if c.get('antes') else ''
    return f'<article class="cifra"><p class="n">{e(c["n"])}</p><h3>{e(c["t"])}</h3>{antes}<p>{e(c["d"])}</p><p class="f">{link(c["f"],c["url"])}</p></article>'
caps = ''.join(f'<section class="cap" id="{c["id"]}"><div class="w"><p class="placa">{e(c["nombre"])}</p><h2>{e(c["titulo"])}</h2><div class="cifras">{"".join(map(cifra,c["cifras"]))}</div></div></section>' for c in D['capitulos'])
desde = ''.join(f'<li><h3>{e(x["que"])}</h3><p class="cambio"><span>{e(x["antes"])}</span><i aria-label="pasó a">→</i><strong>{e(x["ahora"])}</strong></p><p class="f">{link(x["pie"],x["url"])}</p></li>' for x in D['desde_la_promesa'])
pc = lambda v: f'{v:g}'.replace('.', ',')+'%'
aprob = ''.join(f'''<li><h3>{e(x["e"])}</h3><div class="pista"><span class="tramo" style="left:{x["b"]/60*100:.1f}%;right:{100-x["a"]/60*100:.1f}%"></span><span class="pt a" style="left:{x["a"]/60*100:.1f}%"><b>{pc(x["a"])}</b></span><span class="pt b" style="left:{x["b"]/60*100:.1f}%"><b>{pc(x["b"])}</b></span></div><p class="f">Lo desaprueba el {x["des"]}. {link("Ver encuesta",x["url"])}</p></li>''' for x in D['aprobacion'])
def dicho(x):
    b = f'<div class="barra" role="img" aria-label="{pc(x["barra"])} de avance"><span style="width:{x["barra"]}%"></span></div>' if 'barra' in x else ''
    return f'<li><div><p class="lbl">Dijo</p><h3>{e(x["dijo"])}</h3></div><div><p class="lbl">Pasó</p><p class="paso">{e(x["paso"])}</p>{b}<p class="f">{" ".join(link(t,u) for t,u in x["f"])}</p></div><p class="sello">{e(x["sello"])}</p></li>'
dichos = ''.join(map(dicho, D['dichos']))

idx = head('Cambio Radical | La cuenta regresiva de Kast', '/') + f'''<body>
{bar}
<main>
<section class="reloj"><div class="w">
  <h1>Falta para el <em>cambio radical</em> que prometió Kast</h1>
  <div class="cuenta" id="cuenta" role="timer" aria-label="Cuenta regresiva al 11 de marzo de 2027 a las 10:00">
    <div><b id="d">--</b><span>días</span></div><div><b id="h">--</b><span>horas</span></div><div><b id="m">--</b><span>minutos</span></div><div><b id="s">--</b><span>segundos</span></div>
  </div>
  <p class="plazo">Vence el jueves 11 de marzo de 2027 a las 10:00 horas</p>
  <div class="citas">
    <blockquote><p>«Tenemos hoy día una fecha que es el 11 de marzo, donde cumplimos un año y vamos a dar cuenta de cómo ha habido un cambio radical en lo que es la calidad de vida de nuestros compatriotas»</p><footer>José Antonio Kast, 23 de noviembre de 2026. {link("Ex-Ante","https://www.ex-ante.cl/politica/frase-kast-que-sorprendio-al-gabinete/")}</footer></blockquote>
    <blockquote class="resp"><p>«En economía las cosas no ocurren así»</p><footer>Jorge Quiroz, su ministro de Hacienda, seis días después. {link("El Dínamo","https://www.eldinamo.cl/politica/2026/11/29/compromiso-100-dias-quiroz-dice-en-economia-no-es-tan-facil/")}</footer></blockquote>
  </div>
</div></section>
<section class="desde"><div class="w"><h2>Qué ha cambiado desde que lo prometió</h2><ul>{desde}</ul></div></section>
<section class="dichos" id="dichos"><div class="w"><p class="placa">Promesas</p><h2>Lo que dijo y lo que pasó</h2><ul>{dichos}</ul></div></section>
<section class="aprob" id="aprobacion"><div class="w"><p class="placa">Aprobación</p><h2>Perdió a casi dos de cada tres que lo aprobaban</h2><p class="ley"><span class="ka"></span>Primera medición, marzo <span class="kb"></span>Última, diciembre</p><ul>{aprob}</ul></div></section>
{caps}
</main>
{foot}
<script>
(function () {{
  // 11 de marzo de 2027, 10:00 en Santiago (horario de verano, UTC-3)
  var fin = Date.UTC(2027, 2, 11, 13, 0, 0), $ = function (i) {{ return document.getElementById(i); }};
  var p = function (n) {{ return (n < 10 ? '0' : '') + n; }}, t;
  function tic() {{
    var r = Math.max(0, Math.floor((fin - Date.now()) / 1000));
    $('d').textContent = Math.floor(r / 86400); $('h').textContent = p(Math.floor(r / 3600) % 24);
    $('m').textContent = p(Math.floor(r / 60) % 60); $('s').textContent = p(r % 60);
    if (!r) {{ clearInterval(t); document.querySelector('h1').innerHTML = 'Se cumplió el plazo del <em>cambio radical</em>'; document.querySelector('.plazo').textContent = 'Venció el 11 de marzo de 2027 a las 10:00 horas'; }}
  }}
  t = setInterval(tic, 1000); tic();
}})();
</script>
</body>
</html>
'''
open(f'{R}/index.html', 'w').write(idx)
met = head('Cómo elegimos las cifras | Cambio Radical', '/metodologia/', 'Criterio de selección y fuentes de Cambio Radical.') + f'''<body>
{bar}
<main class="texto"><div class="w"><h1>Cómo elegimos las cifras</h1>
<p>El 23 de noviembre de 2026, José Antonio Kast fijó el 11 de marzo de 2027 como fecha para mostrar un cambio radical en la calidad de vida. Este sitio lleva la cuenta de lo que no ha cambiado o ha empeorado.</p>
<h2>Es una selección crítica</h2>
<p>No es un balance completo del gobierno. Reunimos las cifras adversas y dejamos fuera las que mejoran. El gobierno tiene sus propios canales para difundir esas.</p>
<h2>Los datos son reales</h2>
<p>Cada cifra enlaza a su fuente: organismos públicos, encuestas publicadas o medios que las reportan. Los totales de renuncias, despidos y rebajas de condena vienen de nuestros propios registros.</p>
<h2>Con qué comparamos</h2>
<p>Con el último dato antes del 11 de marzo de 2026 o con el mismo período del año anterior. En cada caso decimos cuál. Que una cifra haya empeorado en este gobierno no significa que el gobierno sea su única causa.</p>
<h2>Si algo está mal, lo corregimos</h2>
<p>Actualizado el {D["actualizado"]}.</p></div></main>
{foot}
</body>
</html>
'''
open(f'{R}/metodologia/index.html', 'w').write(met)
assert '—' not in idx+met

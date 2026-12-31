"""Genera index.html y metodologia/index.html desde data/cifras.json. Uso: python3 tools/build.py"""
import json, os, re
from html import escape as e
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
PREVIA = True   # True: index.html es la portada en construcción. False: publica el sitio completo.
D = json.load(open(f'{R}/data/cifras.json'))
APORTE = 'https://app.reveniu.com/wp/checkout-custom-link/2O59Bc8JlvEC97c2IlGSEKhlH4GQngRX'
DESC = 'Kast prometió un cambio radical en la calidad de vida para el 11 de marzo. Cuenta regresiva y las cifras de cómo vamos.'
import hashlib
CSSV = hashlib.md5(open(f'{R}/assets/site.css','rb').read()).hexdigest()[:8]
def link(t, u): return f'<a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a>'
def head(t, path, desc=DESC): return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-WW95BCCYYQ"></script>
<script data-ga>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-WW95BCCYYQ');</script>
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
<link rel="stylesheet" href="/assets/site.css?v={CSSV}">
</head>
'''
nav = ''.join(f'<a href="/#{i}">{n}</a>' for i, n in [('dichos','Promesas'),('aprobacion','Aprobación')]+[(c['id'],c['nombre']) for c in D['capitulos']])
bar = f'''<header class="bar"><div class="w"><a class="logo" href="/"><img src="/assets/logo.svg" alt="Cambio Radical" width="860" height="460"></a><nav aria-label="Secciones">{nav}</nav><a class="btn" href="{APORTE}" target="_blank" rel="noopener">Haz tu aporte</a></div></header>'''
otros = ''.join(f'<li>{link(n,u)}</li>' for n, u in [('Renuncias Kast','https://renunciaskast.cl'),('Despidos Kast','https://despidoskast.cl'),('Liberados Kast','https://liberadoskast.cl'),('Recortes Hacienda','https://recorteshacienda.cl'),('Presupuesto Kast','https://presupuestokast.cl')])
foot = f'''<footer><div class="w"><div><img src="/assets/logo.svg" alt="" width="860" height="460"><p>Un proyecto de {link("Danilo Herrera","https://daniloherrera.cl")}. Sin relación con el gobierno.</p><p><a href="/metodologia/">Cómo elegimos las cifras</a></p></div><div><h2>Más proyectos</h2><ul>{otros}</ul></div><div><h2>Ayúdanos a seguir</h2><p>Reunir y verificar estos datos toma tiempo.</p><a class="btn" href="{APORTE}" target="_blank" rel="noopener">Haz tu aporte</a></div></div></footer>'''

MES = ['','ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic']
LARGO = ['','enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
def fmt(v, c):
    t = f'{v:,.{c.get("dec",0)}f}'.replace(',', '_').replace('.', ',').replace('_', '.')
    return c.get('pre','') + t + c.get('u','')
def puntos(c):
    S = c['serie']; xs = [m for m,_ in S]; ys = [v for _,v in S]
    a, b = xs[0], xs[-1]; lo, hi = min(ys), max(ys); hi += (hi-lo)*.05; lo -= (hi-lo)*.05
    X = lambda m: (m-a)/(b-a)*100
    Y = lambda v: (hi-v)/(hi-lo)*100
    linea = ' '.join(f'{X(m):.1f},{Y(v):.1f}' for m,v in S)
    cero = f'<span class="cero" style="top:{Y(0):.1f}%"></span>' if c.get('cero') else ''
    pts = ''
    for i,(m,v) in enumerate(S):
        k = 'ini' if i == 0 else 'fin' if i == len(S)-1 else ''
        lado = ' izq' if X(m) > 60 else ' der' if X(m) < 40 else ''
        baja = (i == 0 and S[1][1] > v) or (i == len(S)-1 and S[-2][1] > v)
        k += ' abajo' if k and baja else ''
        rot = f'<b>{fmt(v,c)}</b>' if k else ''
        pts += f'<span class="p {k}{lado}" style="left:{X(m):.1f}%;top:{Y(v):.1f}%" data-t="{LARGO[int(m)]}: {fmt(v,c)}" tabindex="0" role="img" aria-label="{LARGO[int(m)]}: {fmt(v,c)}">{rot}</span>'
    ms = c.get('meses') or [int(m) for m in xs]
    pos = {int(m): m for m,_ in S}
    eje = ''.join(f'<i style="left:{X(pos[m]):.1f}%">{MES[m]}</i>' for m in ms)
    pie = f'<figcaption>{e(c["eje"])}</figcaption>' if c.get('eje') else ''
    return f'<figure class="graf"><div class="area">{cero}<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polyline points="{linea}"/></svg>{pts}</div><div class="eje">{eje}</div>{pie}</figure>'
def cadem(q):
    import datetime as dt
    ds = [dt.date(2026, *map(int, f.split('-'))) for f in q['fechas']]
    a, n = ds[0], (ds[-1]-ds[0]).days
    X = lambda t: (t-a).days/n*100
    Y = lambda v: (80-v)/70*100
    out = ''
    for k, nom in (('no','Desaprueba'),('si','Aprueba')):
        out += f'<svg class="{k}" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><polyline points="' + ' '.join(f'{X(t):.2f},{Y(v):.2f}' for t,v in zip(ds,q[k])) + '"/></svg>'
        for i,(t,v) in enumerate(zip(ds,q[k])):
            z = 'ini' if i == 0 else 'fin' if i == len(ds)-1 else ''
            r = f'<b>{v}%</b>' if z else ''
            lado = ' izq' if X(t) > 60 else ' der' if X(t) < 40 else ''
            out += f'<span class="p {k} {z}{lado}" style="left:{X(t):.2f}%;top:{Y(v):.2f}%" data-t="{t.day} de {LARGO[t.month]}: {v}% {nom.lower()}">{r}</span>'
    eje = ''.join(f'<i style="left:{X(dt.date(2026,m,1 if m>3 else 15)):.1f}%">{MES[m]}</i>' for m in range(3,13))
    return f'<figure class="graf cadem" role="img" aria-label="Criteria: la aprobación bajó de {q["si"][0]}% a {q["si"][-1]}% y la desaprobación subió de {q["no"][0]}% a {q["no"][-1]}% entre marzo y diciembre"><div class="area">{out}</div><div class="eje">{eje}</div></figure>'

def cifra(c):
    antes = f'<p class="antes">Antes: {e(c["antes"])}</p>' if c.get('antes') else ''
    return f'<article class="cifra{" ancha" if c.get("ancha") else ""}"><p class="n">{e(c["n"])}</p><h3>{e(c["t"])}</h3>{antes}<p>{e(c["d"])}</p>{puntos(c) if "serie" in c else ""}<p class="f">{link(c["f"],c["url"])}{" · "+link(*c["f2"]) if "f2" in c else ""}</p></article>'
caps = ''.join(f'<section class="cap" id="{c["id"]}"><div class="w"><p class="placa">{e(c["nombre"])}</p><h2>{e(c["titulo"])}</h2><div class="cifras{" lado" if len(c["cifras"]) == 3 else ""}">{"".join(map(cifra,c["cifras"]))}</div></div></section>' for c in D['capitulos'])
desde = ''.join(f'<li><h3>{e(x["que"])}</h3><p class="cambio"><span>{e(x["antes"])}</span><i aria-label="pasó a">→</i><strong>{e(x["ahora"])}</strong></p><p class="f">{e(x["pie"])}. {link(x["m"],x["url"])}</p></li>' for x in D['desde_marzo'])
pc = lambda v: f'{v:g}'.replace('.', ',')+'%'
aprob = ''.join(f'''<li><h3>{e(x["e"])}</h3><div class="pista"><span class="tramo" style="left:{100-x["a"]/60*100:.1f}%;right:{x["b"]/60*100:.1f}%"></span><span class="pt a" style="left:{100-x["a"]/60*100:.1f}%"><b>{pc(x["a"])}</b></span><span class="pt b" style="left:{100-x["b"]/60*100:.1f}%"><b>{pc(x["b"])}</b></span></div><p class="f">Lo desaprueba el {x["des"]}. {link("Ver encuesta",x["url"])}</p></li>''' for x in D['aprobacion'])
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
    <figure><blockquote><p>«Vamos a dar cuenta de cómo ha habido un cambio radical en lo que es la calidad de vida de nuestros compatriotas»</p></blockquote><figcaption>José Antonio Kast, 23 de noviembre de 2026. {link("The Clinic","https://www.theclinic.cl/2026/11/23/kast-anuncia-balance-por-su-primer-ano-de-gobierno-para-el-11-de-marzo-daremos-cuenta-del-cambio-radical-en-la-calidad-de-vida-de-los-compatriotas/")}</figcaption><div class="video"><video src="/assets/video/kast.mp4" poster="/assets/video/kast.jpg" width="640" height="360" preload="none" playsinline controls aria-label="José Antonio Kast promete un cambio radical"></video><button type="button" class="play" aria-label="Ver el video: José Antonio Kast promete un cambio radical"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l14 8-14 8z"/></svg></button></div><p class="credito">Video: Gobierno de Chile</p></figure>
    <figure><blockquote><p>«En economía las cosas no ocurren así, en economía van de a poco»</p></blockquote><figcaption>Jorge Quiroz, su ministro de Hacienda, 29 de noviembre de 2026. {link("The Clinic","https://www.theclinic.cl/2026/11/30/alvarado-por-dispares-declaraciones-de-kast-y-quiroz-ante-el-cambio-radical-para-marzo-no-hay-ninguna-diferencia-entre-lo-que-dice-el-presidente-y-el-ministro/")}</figcaption><div class="video"><video src="/assets/video/quiroz.mp4" poster="/assets/video/quiroz.jpg" width="640" height="360" preload="none" playsinline controls aria-label="Jorge Quiroz responde en Mesa Central"></video><button type="button" class="play" aria-label="Ver el video: Jorge Quiroz responde en Mesa Central"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l14 8-14 8z"/></svg></button></div><p class="credito">Video: Mesa Central, T13</p></figure>
  </div>
  <div class="capaz"><p class="n">{D["capacidad"]["n"]}</p><div><h2>{D["capacidad"]["t"]}</h2><p>{D["capacidad"]["d"]}</p><p class="f">{D["capacidad"]["pie"]} {link(D["capacidad"]["m"],D["capacidad"]["url"])}</p></div></div>
</div></section>
<section class="desde"><div class="w"><h2>Qué ha cambiado desde que asumió</h2><ul>{desde}</ul></div></section>
<section class="dichos" id="dichos"><div class="w"><p class="placa">Promesas</p><h2>Lo que dijo y lo que pasó</h2><ul>{dichos}</ul></div></section>
<section class="aprob" id="aprobacion"><div class="w"><p class="placa">Aprobación</p><h2>Perdió a dos de cada tres que lo aprobaban</h2><p class="ley">Cada punto es una semana de Criteria, desde el 15 de marzo. <em><span class="kn"></span>Desaprueba</em> <em><span class="kb"></span>Aprueba</em></p>{cadem(D["criteria"])}<p class="f">{link("BioBioChile",D["criteria"]["nota"])} · {link("Serie de Criteria",D["criteria"]["url"])}</p><h3 class="otras">Las otras encuestas dicen lo mismo</h3><p class="ley"><span class="ka"></span>Marzo <span class="kb"></span>Diciembre</p><ul>{aprob}</ul></div></section>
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
  // Títulos: en computador cada uno ocupa el ancho completo en una línea
  var titulos = [].slice.call(document.querySelectorAll('main section > .w > h2, body:not(.previa) .reloj h1'));
  function ajustar() {{
    titulos.forEach(function (h) {{
      h.style.fontSize = ''; h.classList.remove('ancho');
      if (innerWidth < 900) return;
      h.classList.add('ancho');
      var base = parseFloat(getComputedStyle(h).fontSize), r = document.createRange(); r.selectNodeContents(h);
      h.style.fontSize = (base * h.clientWidth / r.getBoundingClientRect().width * 0.998).toFixed(2) + 'px';
    }});
  }}
  ajustar(); addEventListener('resize', ajustar);
  if (document.fonts) document.fonts.ready.then(ajustar);
  // Videos: un clic los reproduce con sonido
  var cajas = [].slice.call(document.querySelectorAll('.video'));
  cajas.forEach(function (c) {{
    var v = c.querySelector('video'), b = c.querySelector('.play');
    v.controls = false; c.classList.add('listo');
    b.addEventListener('click', function () {{
      cajas.forEach(function (o) {{ if (o !== c) o.querySelector('video').pause(); }});
      v.controls = true; c.classList.add('activo'); v.play(); v.focus();
    }});
    v.addEventListener('ended', function () {{ v.controls = false; v.load(); c.classList.remove('activo'); }});
  }});
}})();
</script>
</body>
</html>
'''
met = head('Cómo elegimos las cifras | Cambio Radical', '/metodologia/', 'Criterio de selección y fuentes de Cambio Radical.') + f'''<body>
{bar}
<main class="texto"><div class="w"><h1>Cómo elegimos las cifras</h1>
<p>El 23 de noviembre de 2026, José Antonio Kast fijó el 11 de marzo de 2027 como fecha para mostrar un cambio radical en la calidad de vida. Este sitio lleva la cuenta de lo que no ha cambiado o ha empeorado.</p>
<h2>Es una selección crítica</h2>
<p>No es un balance completo del gobierno. Reunimos las cifras adversas y dejamos fuera las que mejoran. El gobierno tiene sus propios canales para difundir esas.</p>
<h2>Los datos son reales</h2>
<p>Cada cifra enlaza a su fuente: organismos públicos, encuestas publicadas o medios que las reportan. Los totales de renuncias, despidos y rebajas de condena vienen de nuestros propios registros.</p>
<h2>Con qué comparamos</h2>
<p>Todo parte en marzo de 2026, cuando asumió Kast. El primer punto de cada gráfico es el dato de ese mes y el último es el más reciente publicado. En empleo, el INE mide trimestres: el de marzo reúne enero, febrero y marzo. Que una cifra haya empeorado en este gobierno no significa que el gobierno sea su única causa.</p>
<h2>Si algo está mal, lo corregimos</h2>
<p>Actualizado el {D["actualizado"]}.</p></div></main>
{foot}
</body>
</html>
'''
assert '—' not in idx+met

def escribir(ruta, t):
    os.makedirs(os.path.dirname(f'{R}/{ruta}'), exist_ok=True); open(f'{R}/{ruta}', 'w').write(t)
cuenta = re.search(r'<div class="cuenta".*?</p>', idx, re.S).group(0)
citas = re.search(r'<div class="citas">.*?</figure>\s*</div>', idx, re.S).group(0)
script = re.search(r'<script>.*?</script>', idx, re.S).group(0)
previa = head('Cambio Radical | En construcción', '/', 'Kast prometió un cambio radical para el 11 de marzo. Llevamos la cuenta. Sitio en construcción.') + f'''<body class="previa">
<main class="reloj"><div class="w">
  <div class="izq">
  <p class="placa">En construcción</p>
  <img class="grande" src="/assets/logo.svg" alt="Cambio Radical" width="860" height="460">
  <h1>Falta para el <em>cambio radical</em> que prometió Kast</h1>
  {cuenta}
  </div>
  {citas}
  <p class="firma">Un proyecto de {link("Danilo Herrera","https://daniloherrera.cl")}</p>
</div></main>
{script}
</body>
</html>
'''
assert '—' not in previa
# El sitio completo en desarrollo se publica en /beta/, fuera de buscadores
def beta(t):
    for a, b in (('href="/#','href="/beta/#'),('href="/"','href="/beta/"'),('href="/metodologia/"','href="/beta/metodologia/"')): t = t.replace(a, b)
    return t.replace('<meta charset="UTF-8">','<meta charset="UTF-8">\n<meta name="robots" content="noindex, nofollow">')
escribir('beta/index.html', beta(idx)); escribir('beta/metodologia/index.html', beta(met))
if PREVIA:
    escribir('index.html', previa)
else:
    escribir('index.html', idx); escribir('metodologia/index.html', met)

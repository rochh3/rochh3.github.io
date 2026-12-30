#!/usr/bin/env python3
"""Genera la web estática en docs/. Sin dependencias: python3 construir.py"""
import json, math, sys
from html import escape
from pathlib import Path
R = Path(__file__).parent
sys.path.insert(0, str(R / "fuentes"))
import contenido as C

carta = json.loads((R / "fuentes/carta.json").read_text())
W, H = 1600, 1000


def rosa(cx, cy, r):
    o = [f'<g class="rosa" transform="translate({cx} {cy})"><circle r="{r}"/><circle r="{r*.8:.0f}"/>']
    for g in range(0, 360, 5):
        l = r * (.8 if g % 10 else .74 if g % 30 else .66)
        a = math.radians(g)
        o.append(f'<path d="M{r*math.sin(a):.1f} {-r*math.cos(a):.1f}L{l*math.sin(a):.1f} {-l*math.cos(a):.1f}"/>')
    n = r * .62
    o.append(f'<path class="aguja" d="M0 {-n:.0f}L{n*.09:.1f} 0H{-n*.09:.1f}z"/><path d="M0 {n:.0f}L{n*.09:.1f} 0H{-n*.09:.1f}z"/><path d="M{-n*.5:.0f} 0H{n*.5:.0f}"/></g>')
    return "".join(o)


def svg():
    sondas = "".join(f'<text x="{x}" y="{y}">{z}</text>' for x, y, z in carta["sondas"] if x < 850 and not (400 < x < 760 and (285 < y < 312 or 890 < y < 915)) and not any(abs(x - p["x"] - 45) < 85 and abs(y - p["y"]) < 26 for p in C.PROYECTOS + [C.TFG]))
    kx = .34 / 1000 / math.cos(math.radians(38.3))
    ret = "".join(f'<path d="M{(lon/100+.66)/kx:.1f} 0V{H}"/>' for lon in range(-60, 5, 10)) + "".join(f'<path d="M0 {(38.46-lat/100)/.00034:.1f}H{W}"/>' for lat in (3820, 3830, 3840))
    return f'''<svg viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false">
<defs><linearGradient id="haz" x1="0" x2="1"><stop offset="0" stop-color="#ffeeb8" stop-opacity=".5"/><stop offset="1" stop-color="#ffeeb8" stop-opacity="0"/></linearGradient></defs>
<rect class="hondo" width="{W}" height="{H}"/><path class="medio" d="{carta['medio']}"/><path class="somero" d="{carta['somero']}"/>
<g class="reticula">{ret}</g><g class="veriles">{''.join(f'<path d="{d}"/>' for d in carta['lineas'].values())}</g>
<g class="sondas">{sondas}</g>{rosa(1462, 800, 112)}
<g transform="translate(593 314)"><path class="haz" d="M0 0L900 -62V62z" fill="url(#haz)"/></g>
<path class="tierra" d="{carta['tierra']}"/>
<g class="tierra-t"><text class="grande" x="250" y="318">Alicante</text><text x="142" y="668">Elche</text><text x="244" y="762">Santa Pola</text><text x="468" y="150">El Campello</text></g>
<g class="mar-t"><text x="462" y="905">Isla de Tabarca</text><text class="cabo" x="612" y="300">Cabo de las Huertas</text><text class="grande" transform="translate(438 520) rotate(-38)">Bahía</text></g>
<circle class="faro" cx="593" cy="314" r="4"/><circle class="faro" cx="341" cy="798" r="4"/></svg>'''


def pagina(i):
    t = {k: v[i] for k, v in C.T.items()}
    s = lambda v: v[i] if isinstance(v, tuple) else v
    ruta = ("/", "/en/")
    luces = "".join(f'<li><a class="luz {p["tipo"]} p-{p["id"]}" href="#{p["id"]}"><i class="lampara {p["ritmo"]}"></i><b>{s(p["nombre"])}</b><small>{p["senal"]}</small></a></li>' for p in C.PROYECTOS)
    luces += f'<li><a class="luz obra p-tfg" href="#tfg"><i class="lampara"></i><b>{t["tfg_c"]}</b><small>{t["tfg_s"]}</small></a></li>'
    fichas = ""
    for p in C.PROYECTOS:
        img = p["img"] and p["img"].format(l=t["lang"])
        foto = f'<a class="foto f-{p['id']}" href="{C.GITHUB}/{p["repo"]}" tabindex="-1" aria-hidden="true"><img src="/img/{img}.webp" alt="" loading="lazy" {TAM[img]}></a>' if img else ""
        fichas += f'''<article id="{p['id']}" class="ficha {p['tipo']}{'' if img else ' sin-foto'}">
<div class="senal"><i class="lampara {p['ritmo']}"></i><span>{p['senal']}</span><span>{p['ano']}</span></div>
<div class="texto"><h3>{s(p['nombre'])}</h3><p class="que">{s(p['que'])}</p><p>{s(p['como'])}</p><p class="tec">{p['tec']}</p><p class="enlaces"><a href="{C.GITHUB}/{p['repo']}">{t['codigo']}<span class="sr">: {s(p['nombre'])}</span></a></p></div>{foto}</article>'''
    fichas += f'<article id="tfg" class="ficha obra sin-foto"><div class="senal"><i class="lampara"></i><span>{t["tfg_s"]}</span><span>2027</span></div><div class="texto"><h3>{t["tfg_n"]}</h3><p class="que">{t["tfg"]}</p></div></article>'
    exp = "".join(f'<li><p class="cuando">{s(c)}</p><div><h3>{s(q)}</h3><p class="donde">{s(d)}</p>{"<ul>" + "".join(f"<li>{s(x)}</li>" for x in l) + "</ul>" if l else ""}</div></li>' for c, q, d, l in C.EXPERIENCIA)
    her = "".join(f"<div><dt>{s(a)}</dt><dd>{s(b)}</dd></div>" for a, b in C.HERRAMIENTAS)
    cv = f'/cv/CV_Alberto_Rocha_{t["lang"].upper()}.pdf'
    persona = json.dumps({"@context": "https://schema.org", "@type": "Person", "name": "Alberto Rocha Sánchez", "url": C.SITIO, "sameAs": [C.GITHUB, C.LINKEDIN]}, ensure_ascii=False)
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="referrer" content="no-referrer">
<meta name="google-site-verification" content="pnQ6tBvsw6hkSTkYDk3Cdi1Rc2VJ1f2O_Mtno8mHsJw">
<title>{t['titulo']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{C.SITIO}{ruta[i]}">
<link rel="alternate" hreflang="es" href="{C.SITIO}/"><link rel="alternate" hreflang="en" href="{C.SITIO}/en/">
<meta property="og:title" content="{t['titulo']}"><meta property="og:description" content="{t['desc']}"><meta property="og:type" content="website"><meta property="og:url" content="{C.SITIO}{ruta[i]}"><meta property="og:image" content="{C.SITIO}/img/og-{t['lang']}.png"><meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{t['titulo']}"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/icono.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/libre-caslon-display-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/estilo.css">
<script src="/carta.js"></script>
<script type="application/ld+json">{persona}</script>
</head>
<body>
<a class="saltar" href="#proyectos">{t['saltar']}</a>
<header class="portada">
<div class="carta" role="group" aria-label="{t['carta']}">{svg()}<ul class="luces">{luces}</ul></div>
<nav><a href="#proyectos">{t['nav_p']}</a><a href="#experiencia">{t['nav_e']}</a><a href="#contacto">{t['nav_c']}</a><a href="{ruta[1-i]}" lang="{t['otro_l']}" hreflang="{t['otro_l']}" aria-label="{t['otro']}"><span class="largo">{t['otro']}</span><span class="corto">{t['otro_l'].upper()}</span></a><button type="button" id="turno" data-dia="{t['dia']}" data-noche="{t['noche']}"><span>{t['noche']}</span></button></nav>
<div class="cartela"><h1>Alberto Rocha</h1><p class="lema">{t['lema']}</p><p class="intro">{t['intro']}</p>
<p class="acciones"><a class="boton" href="{cv}" download>{t['cv']}</a><a href="{C.LINKEDIN}">LinkedIn</a><a href="{C.GITHUB}">GitHub</a><a href="mailto:{C.CORREO}">Email</a></p></div>
<div class="leyenda"><p>{t['carta']}</p><p><span class="r"><i class="lampara"></i>{t['ley_r']}</span><span class="g"><i class="lampara"></i>{t['ley_g']}</span></p><output id="posicion" aria-hidden="true"></output></div>
</header>
<main>
<section id="proyectos"><div class="cabeza"><h2>{t['proyectos']}</h2><p>{t['proy_intro']}</p></div>{fichas}</section>
<section id="experiencia"><div class="cabeza"><h2>{t['exp']}</h2></div><ol class="bitacora">{exp}</ol></section>
<section id="herramientas"><div class="cabeza"><h2>{t['her']}</h2></div><dl>{her}</dl></section>
<section id="contacto"><h2>{t['con']}</h2><p>{t['con_t']}</p><p class="correo"><a href="mailto:{C.CORREO}">{C.CORREO}</a></p><p class="acciones"><a class="boton" href="{cv}" download>{t['cv']}</a><a href="{C.LINKEDIN}">LinkedIn</a><a href="{C.GITHUB}">GitHub</a></p></section>
</main>
<footer><p>{t['pie']}</p><p>{t['fallo']}</p></footer>
</body>
</html>
'''


def tam_webp(f):
    b = f.read_bytes()
    k = b[12:16]
    if k == b"VP8 ":
        w, h = int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    else:
        raise SystemExit(f"{f.name}: formato no previsto {k}")
    return f'width="{w}" height="{h}"'


P = R / "docs"
TAM = {f.stem: tam_webp(f) for f in (P / "img").glob("*.webp")}
(P / "en").mkdir(exist_ok=True)
(P / ".well-known").mkdir(exist_ok=True)
(P / "index.html").write_text(pagina(0))
(P / "en/index.html").write_text(pagina(1))
(P / ".nojekyll").touch()
(P / "robots.txt").write_text("User-agent: *\nAllow: /\n")
(P / ".well-known/security.txt").write_text(f"Contact: mailto:{C.CORREO}\nExpires: 2027-12-28T00:00:00.000Z\nPreferred-Languages: es, en\nCanonical: {C.SITIO}/.well-known/security.txt\n")
pos = "".join(f".p-{p['id']}{{left:{p['x']/16:.2f}%;top:{p['y']/10:.2f}%}}" for p in C.PROYECTOS + [dict(C.TFG, id="tfg")])
(P / "estilo.css").write_text((R / "fuentes/estilo.css").read_text() + "\n/* posiciones en la carta */\n" + pos + "\n")
print("web generada en", P)

"""Tema de Tumblr de inconsolata» (versión 1: páginas de post y listado provisional).
El HTML de Tumblr pone el contenido; un script lo reorganiza con el diseño nuevo y completa medio, autores,
temas y avatares leyendo los datos del repositorio inconsolata-datos (vía jsDelivr).
Uso: python3 gen/tumblr_theme.py <salida.html>
"""
import os, sys, re, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from posts import CSS
from common import symbols, HEAD_CSS, MINI_CSS, MINI_JS, TEMAS_CSS, LEGACY_CSS, TIPOS, SOCIAL, SEARCH, ESPIRAL
from lightbox import LB_CSS, LB_HTML, LB_JS
from temas_iconos import tema_symbols, slug as tslug
from tema_vistas import VCSS, VJS
from tema_portada import PCSS, PJS
from tema_paginas import PAG_CSS, PAG_JS
from common import ESPIRAL_COLOR

OUT = sys.argv[1]
APOYA = 'https://buymeacoffee.com/saulcastillo'

NAV = (f'<nav aria-label="Secciones"><a href="https://saulcastillo.es/#sobre-mi">Sobre mí</a><a href="/medios">Medios</a><a href="/#temas">Temas</a>'
       f'<div class="dd"><button type="button" class="dd-b" aria-expanded="false" aria-haspopup="true">Archivo <i aria-hidden="true">▾</i></button><div class="dd-m" hidden><a href="/archive">Ver el archivo</a><a href="/estadisticas">Estadísticas</a><a href="/cronologia">Cronología</a><a href="/muchomas">Mucho más</a></div></div>{SEARCH}<a href="{APOYA}" class="btn-ink">Apóyanos »</a></nav>')
LITE = (f'<div class="lite-bar"><a class="lb-brand soft" href="/" aria-label="inconsolata», ir a la portada">inc<span>»</span></a><div class="lb-acc">'
        '<a class="lb-nov" href="/novedades" aria-label="Novedades de la web"><svg viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="11" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="20" cy="20" r="5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M20 3v34M3 20h34" stroke="currentColor" stroke-width="2.4"/></svg><b class="lb-n" id="lb-n" hidden></b></a>'
        '<button type="button" class="lb-btn" data-lite="buscar" aria-label="Buscar"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg></button>'
        '<button type="button" class="lb-menu" data-lite="menu" aria-expanded="false" aria-controls="lite-menu"><span class="lb-h" aria-hidden="true"><i></i><i></i><i></i></span>Menú</button></div></div>'
        '<div class="lite-menu" id="lite-menu" hidden>' + SEARCH.replace('q-top', 'q-lite') +
        '<nav class="lm-nav" aria-label="Secciones"><a href="/">Portada</a><a href="/medios">Medios</a><a href="/#temas">Temas</a><a href="/autores">Autores</a><a href="/especiales">Especiales</a>'
        '<a href="/archive">Archivo</a><a href="/estadisticas">Estadísticas</a><a href="/cronologia">Cronología</a><a href="/muchomas">Mucho más</a><a href="/novedades">Novedades</a><a href="https://saulcastillo.es/#sobre-mi">Sobre mí</a></nav>'
        f'<a class="lm-apoya" href="{APOYA}">Apóyanos »</a>{SOCIAL}<button type="button" class="lm-ver" data-version="completa">Ver la versión completa de la web</button></div>')
HEAD = (f'<header class="head"><a href="/" class="brand soft" aria-label="inconsolata», ir a la portada">inc<span>»</span></a>'
        f'<div class="hd-right">{NAV}<div class="hd-row2">{SOCIAL}</div></div></header>'
        '<div class="mini-head" id="mini-head"><div class="mh-in">'
        '<a class="mh-brand soft" href="/" aria-label="inconsolata», ir a la portada">inc<span>»</span></a>'
        '<nav class="mh-nav" aria-label="Secciones"><a href="/medios">Medios</a><a href="/#temas">Temas</a><div class="dd"><button type="button" class="dd-b" aria-expanded="false" aria-haspopup="true">Archivo <i aria-hidden="true">▾</i></button><div class="dd-m" hidden><a href="/archive">Ver el archivo</a><a href="/estadisticas">Estadísticas</a><a href="/cronologia">Cronología</a><a href="/muchomas">Mucho más</a></div></div></nav>'
        + SEARCH.replace('q-top', 'q-mini') + f'<a class="mh-apoya" href="{APOYA}">Apóyanos »</a></div>'
        '<div class="mh-prog" aria-hidden="true"><span id="mh-bar"></span></div></div>')

TCSS = """
/* felicitación de año nuevo bajo la cabecera de la portada */
.fa27{position:relative;margin:34px 0 8px;padding:0 40px}
.fa-in{position:relative;max-width:1320px;margin:0 auto;display:grid;grid-template-columns:minmax(0,940px) minmax(0,1fr) 28px;align-items:center;gap:34px;padding:22px 0 20px;border-top:2px solid var(--ink);border-bottom:2px solid var(--ink);overflow:hidden}
.fa-puz{position:relative;aspect-ratio:2043/659;width:100%}
.fa-p{position:absolute;display:block;opacity:0;will-change:transform,opacity;filter:drop-shadow(0 0 0 rgba(0,0,0,0))}
.fa27.fin .fa-p,.fa27.go .fa-p{opacity:1}
.fa27.go .fa-p{animation:fa-in .9s cubic-bezier(.2,.9,.25,1.25) both}
.fa-p1{--dx:-38%;--dy:22%;--r:-14deg}
.fa-p2{--dx:6%;--dy:-75%;--r:11deg}
.fa-p3{--dx:-4%;--dy:80%;--r:-9deg}
.fa-p4{--dx:42%;--dy:-18%;--r:13deg}
.fa27.go .fa-p1{animation-delay:.15s}.fa27.go .fa-p2{animation-delay:.75s}.fa27.go .fa-p3{animation-delay:1.35s}.fa27.go .fa-p4{animation-delay:1.95s}
@keyframes fa-in{0%{opacity:0;transform:translate(var(--dx),var(--dy)) rotate(var(--r)) scale(.86);filter:drop-shadow(10px 14px 0 rgba(22,20,15,.28))}
 18%{opacity:1}
 78%{transform:translate(0,0) rotate(0) scale(1.03);filter:drop-shadow(4px 6px 0 rgba(22,20,15,.22))}
 100%{opacity:1;transform:none;filter:drop-shadow(0 0 0 rgba(22,20,15,0))}}
.fa27.go .fa-puz{animation:fa-clic .5s ease-out 2.85s both}
@keyframes fa-clic{0%,100%{transform:none}40%{transform:scale(1.018)}}
.fa-est{position:absolute;left:0;right:0;bottom:-2px;display:flex;pointer-events:none}
.fa-est b{flex:1;text-align:center;font:800 11px/1 'Archivo',sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--ink);opacity:0;transform:translateY(6px)}
.fa27.go .fa-est b{animation:fa-est 1.2s ease both}
.fa27.go .fa-e1{animation-delay:.75s!important}.fa27.go .fa-e2{animation-delay:1.35s!important}.fa27.go .fa-e3{animation-delay:1.95s!important}.fa27.go .fa-e4{animation-delay:2.55s!important}
@keyframes fa-est{0%{opacity:0;transform:translateY(6px)}25%,70%{opacity:1;transform:none;background:var(--paper)}100%{opacity:0}}
.fa-txt{display:flex;flex-direction:column;align-items:flex-start;gap:10px}
.fa-k{font:800 13px/1 'Archivo',sans-serif;letter-spacing:.16em;text-transform:uppercase;color:var(--ink)}
.fa-t{margin:0;font-family:'Fraunces',serif;font-style:italic;font-weight:900;font-size:clamp(52px,5.6vw,84px);line-height:.95;font-variation-settings:'SOFT' 100,'WONK' 1,'opsz' 144;color:var(--ink);white-space:nowrap}
.fa-w{display:block;font-size:.62em;margin-bottom:2px}
.fa-y{display:inline-flex;background-image:linear-gradient(transparent 58%,var(--yellow) 58%,var(--yellow) 92%,transparent 92%);padding:0 .06em}
.fa-d{display:inline-block}
.fa-u{position:relative;overflow:hidden;height:1em;line-height:1;vertical-align:top}
.fa-r{display:flex;flex-direction:column}
.fa-r i{font-style:inherit;height:1em;line-height:1;display:block}
.fa27.fin .fa-r{transform:translateY(-50%)}
.fa27.go .fa-r{animation:fa-roll .9s cubic-bezier(.3,1.5,.5,1) 3.65s both}
@keyframes fa-roll{0%{transform:none}100%{transform:translateY(-50%)}}
.fa27.go .fa-k,.fa27.go .fa-s,.fa27.go .fa-re{animation:fa-sube .6s ease both}
.fa27.go .fa-k{animation-delay:2.55s}.fa27.go .fa-s{animation-delay:4.2s}.fa27.go .fa-re{animation-delay:4.6s}
.fa27.go .fa-w,.fa27.go .fa-d,.fa27.go .fa-x{animation:fa-cae .55s cubic-bezier(.2,1.4,.4,1) both}
.fa27.go .fa-w{animation-delay:2.75s}.fa27.go .fa-d:nth-child(1){animation-delay:2.95s}.fa27.go .fa-d:nth-child(2){animation-delay:3.05s}.fa27.go .fa-d:nth-child(3){animation-delay:3.15s}.fa27.go .fa-d:nth-child(4){animation-delay:3.25s}.fa27.go .fa-x{animation-delay:4.2s}
.fa27.go .fa-y{animation:fa-mar .5s ease both 3.2s}
@keyframes fa-mar{from{background-size:0 100%}to{background-size:100% 100%}}
.fa-y{background-repeat:no-repeat;background-size:100% 100%}
@keyframes fa-sube{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
@keyframes fa-cae{from{opacity:0;transform:translateY(-.5em) rotate(-6deg)}to{opacity:1;transform:none}}
.fa-x{display:inline-block}
.fa-s{font:500 15px/1.35 'Archivo',sans-serif;color:var(--ink);opacity:.8}
.fa-re{border:0;background:none;padding:0;font:800 12px/1 'Archivo',sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--ink);cursor:pointer;border-bottom:2px solid var(--yellow);padding-bottom:3px}
.fa-re:hover{border-color:var(--ink)}
.fa-cr{align-self:stretch;display:flex;align-items:center;justify-content:center;border-left:1px solid rgba(22,20,15,.25)}
.fa-cr span{writing-mode:vertical-rl;transform:rotate(180deg);font:600 10.5px/1 'Archivo',sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--ink);opacity:.65;white-space:nowrap}
.fa-conf{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.fa-conf i{position:absolute;top:-12px;animation:fa-conf linear both}
@keyframes fa-conf{0%{transform:translate(0,0) rotate(0);opacity:1}100%{transform:translate(var(--x),360px) rotate(var(--g));opacity:0}}
@media (max-width:1100px){.fa-in{grid-template-columns:minmax(0,1fr) 250px 24px;gap:22px}.fa-t{font-size:50px}}
@media (max-width:760px){.fa27{padding:0 16px;margin:20px 0 4px}.fa-in{grid-template-columns:minmax(0,1fr) 20px;grid-template-areas:"puz cr" "txt cr";gap:14px 10px;padding:16px 0}
 .fa-puz{grid-area:puz}.fa-txt{grid-area:txt;align-items:center;text-align:center}.fa-cr{grid-area:cr}.fa-cr span{font-size:9px}
 .fa-t{font-size:46px}.fa-w{display:inline;font-size:1em;margin:0}.fa-est b{font-size:8px;letter-spacing:.08em}}
html.lite .fa27{padding:0 14px}
/* posts con vídeo: el vídeo arriba, entero en pantalla */
.ph:has(>.vid-b){position:relative}
.vid-b{position:absolute;left:12px;bottom:12px;z-index:2;display:inline-flex;align-items:center;gap:6px;background:#000;color:#fff;font:800 12px/1 Archivo,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;padding:7px 11px 7px 8px}
.vid-b svg{width:16px;height:16px;color:var(--yellow)}
/* posts con vídeo: página en negro y cabecera mínima (solo el logo), para que mande el vídeo */
body.v-vid{--paper:#000;--ink:#F2EFE8;--muted:#8F8B82;background:#000;color:#F2EFE8}
html:has(body.v-vid){background:#000}
body.v-vid .nieve-nav,body.v-vid #mini-head,body.v-vid .head .hd-right,body.v-vid .lite-bar .lb-nov,body.v-vid .lite-bar .lb-btn,body.v-vid .tira,body.v-vid .legacy{display:none!important}
body.v-vid .head,body.v-vid .lite-bar{background:#000;border-bottom:0!important;box-shadow:none}
body.v-vid .head{padding-top:26px;padding-bottom:6px;min-height:0}
body.v-vid .brand,body.v-vid .lb-brand{color:#fff;font-size:42px}
body.v-vid .brand span,body.v-vid .lb-brand span{color:var(--yellow)}
body.v-vid .lite-bar .lb-menu{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.35)}
body.v-vid .lite-bar .lb-h i{background:#fff}
body.v-vid .post .crumbs{color:var(--yellow);padding-top:28px}
body.v-vid .post .crumbs a,body.v-vid .post .crumbs span{color:var(--yellow)}
body.v-vid .post .crumbs i{color:#fff;opacity:.5}
body.v-vid .post .title{padding-top:6px}
body.v-vid .post .title h1{color:#fff}
body.v-vid .post .title h1 em{color:var(--yellow)}
body.v-vid .post .title .big-ico{display:none}
body.v-vid .vh-box{box-shadow:none}
body.v-vid .ficha{background:#111;color:#F2EFE8;box-shadow:none;border:1px solid #2A2A2A;transform:none}
body.v-vid .ficha .tape{display:none}
body.v-vid .ficha a{color:#fff}
body.v-vid .body a{color:#fff}
body.v-vid .fuente{background:#111;color:#F2EFE8;box-shadow:none;border-left:4px solid var(--yellow)}
body.v-vid .fuente i{color:var(--yellow)}
body.v-vid .share a,body.v-vid .share button{background:#111;color:#fff;border-color:#2A2A2A}
body.v-vid .pn{border-color:#2A2A2A}
body.v-vid .pn a+a{border-color:#2A2A2A}
body.v-vid .support,body.v-vid .support *{color:#16140F}
body.v-vid .support{box-shadow:none}
body.v-vid .vh-snd,body.v-vid .vh-big svg{box-shadow:none}
body.v-vid .pn,body.v-vid .pn a{border-top-color:#2A2A2A}
body.v-vid footer{background:#000;color:#F2EFE8;border-top:1px solid #2A2A2A}
body.v-vid .post .title{padding-bottom:22px}
body.v-vid .post .title h1{font-size:clamp(34px,3.6vw,58px);line-height:1.02}
.vhero{margin:0 0 44px;display:flex;justify-content:center}
.vh-box{position:relative;background:#000;width:100%;aspect-ratio:var(--r,1.778);box-shadow:8px 8px 0 var(--ink);outline:none;overflow:hidden}
.vh-box video,.vh-box iframe{position:absolute;inset:0;width:100%;height:100%;display:block;border:0;object-fit:contain;background:#000}
.vh-box:fullscreen{box-shadow:none;width:100%!important;height:100%!important}
.vh-box:-webkit-full-screen{box-shadow:none;width:100%!important;height:100%!important}
.vh-snd{position:absolute;left:16px;top:16px;z-index:3;display:inline-flex;align-items:center;gap:8px;border:0;border-radius:0;background:var(--yellow);color:var(--ink);font:800 13px/1 Archivo,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:10px 14px 10px 11px;cursor:pointer;box-shadow:3px 3px 0 var(--ink)}
.vh-snd svg{width:18px;height:18px}
.vh-snd:hover{background:#fff}
.vh-snd[hidden]{display:none}
.vh-big{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:3;display:flex;flex-direction:column;align-items:center;gap:10px;border:0;background:none;color:#fff;cursor:pointer;padding:0}
.vh-big svg{width:84px;height:84px;padding:14px;background:var(--yellow);color:var(--ink);border-radius:50%;box-shadow:4px 4px 0 var(--ink);transition:transform .15s}
.vh-big:hover svg{transform:scale(1.06)}
.vh-big-t{font:800 13px/1 Archivo,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;background:rgba(0,0,0,.55);padding:6px 9px}
.vh-big[hidden]{display:none}
.vh-ctl{position:absolute;left:0;right:0;bottom:0;z-index:2;display:flex;align-items:center;gap:12px;padding:26px 14px 12px;background:linear-gradient(transparent,rgba(0,0,0,.72));color:#fff;opacity:0;transform:translateY(6px);transition:opacity .25s,transform .25s;pointer-events:none}
.vh-box.ver .vh-ctl,.vh-box.pausado .vh-ctl,.vh-box:focus-within .vh-ctl{opacity:1;transform:none;pointer-events:auto}
.vh-ctl button{flex:none;width:34px;height:34px;display:grid;place-items:center;border:0;background:none;color:#fff;cursor:pointer;padding:0}
.vh-ctl button:hover{color:var(--yellow)}
.vh-ctl svg{width:22px;height:22px}
.vh-pp .i-pl,.vh-box.pausado .vh-pp .i-pa{display:none}
.vh-box.pausado .vh-pp .i-pl{display:inline}
.vh-mu .i-off,.vh-box.mudo .vh-mu .i-on{display:none}
.vh-box.mudo .vh-mu .i-off{display:inline}
.vh-t,.vh-d{flex:none;font:700 12px/1 Archivo,system-ui,sans-serif;font-variant-numeric:tabular-nums;letter-spacing:.03em}
.vh-bar{position:relative;flex:1;height:18px;cursor:pointer;touch-action:none;outline:none}
.vh-bar::before,.vh-bar i{content:'';position:absolute;left:0;top:7px;height:4px;width:100%;background:rgba(255,255,255,.28)}
.vh-bar .vh-buf{width:0;background:rgba(255,255,255,.45)}
.vh-bar .vh-prog{width:0;background:var(--yellow)}
.vh-bar .vh-prog::after{content:'';position:absolute;right:-6px;top:-4px;width:12px;height:12px;border-radius:50%;background:var(--yellow);opacity:0;transition:opacity .15s}
.vh-bar:hover .vh-prog::after,.vh-bar:focus-visible .vh-prog::after{opacity:1}
.vh-bar:focus-visible{outline:2px solid var(--yellow);outline-offset:2px}
@media (max-width:640px){.vhero{margin:0 calc(50% - 50vw) 28px}.vh-box{box-shadow:none}.vh-ctl{gap:6px;padding:22px 8px 6px}.vh-snd{left:10px;top:10px;font-size:12px;padding:8px 11px 8px 9px}.vh-big svg{width:68px;height:68px}}
/* tira de aviso navideña: rojo con ribete verde y blanco, texto en blanco */
.tira.tira-navidad{background:#B3121F;color:#fff;border-bottom:0;box-shadow:inset 0 -6px 0 #1E6B3A,inset 0 -9px 0 #fff;padding:16px 20px 22px!important;margin:0 0 18px;position:relative;overflow:hidden}
.tira.tira-navidad::before{content:'';position:absolute;inset:0;pointer-events:none;opacity:.18;background-image:radial-gradient(circle,#fff 1.4px,transparent 1.6px),radial-gradient(circle,#fff 1px,transparent 1.2px);background-size:46px 46px,29px 29px;background-position:0 0,14px 21px}
.tira.tira-navidad>*{position:relative}
.tira.tira-navidad .tr-k{color:#FFE27A}
.tira.tira-navidad .tr-t,.tira.tira-navidad .x{color:#fff}
.tira.tira-navidad .tr-t em{color:#FFE27A}
.tira.tira-navidad .tr-q{color:#FFE27A}

/* especial web con mosaico (Economitos): cuadrícula de piezas que van girando */
.ew-mz .ew-in{grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);align-items:center}
.ewz{justify-self:end;width:100%;max-width:520px;display:grid;grid-template-columns:repeat(4,1fr);gap:5px;background:var(--ink);padding:6px;border:2px solid var(--ink);box-shadow:12px 12px 0 var(--yellow);transform:rotate(1.2deg);text-decoration:none}
.ewz-c{display:block;aspect-ratio:1;perspective:900px}
.ewz-g{display:block;position:relative;width:100%;height:100%;transform-style:preserve-3d;transition:transform .9s cubic-bezier(.3,.7,.2,1)}
.ewz-c.v .ewz-g{transform:rotateY(180deg)}
.ewz-g img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top left;background:#fff;backface-visibility:hidden;-webkit-backface-visibility:hidden}
.ewz-b{transform:rotateY(180deg)}
.ewz:hover{box-shadow:16px 16px 0 var(--accent)}
.lt-z{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:4px;margin:14px 0 4px;transform:none;box-shadow:6px 6px 0 var(--yellow)}
@media (max-width:900px){.ew-mz .ew-in{grid-template-columns:1fr}.ewz{justify-self:start;max-width:420px;grid-template-columns:repeat(3,1fr);transform:none;box-shadow:8px 8px 0 var(--yellow)}.ewz .ewz-c:nth-child(n+10){display:none}}

/* página /muchomas */
.v-muchomas .crumbs{position:relative;z-index:1}
.mmp-band{background:var(--yellow);border-bottom:3px solid var(--ink);position:relative;overflow:hidden;margin-top:-1px}
.mmp-band .wrap{position:relative}
.mmp-roman{position:absolute;right:-10px;bottom:-.16em;font-family:Fraunces,serif;font-weight:900;font-variation-settings:'opsz' 144;font-size:clamp(120px,19vw,300px);line-height:1;letter-spacing:-.05em;color:var(--ink);opacity:.09;white-space:nowrap;pointer-events:none}
.mmp-top{position:relative;padding:14px 0 40px;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:20px 40px;align-items:end}
.mmp-k{font-size:14px;letter-spacing:3px}
.mmp-top h1{margin:6px 0 0;font-size:clamp(72px,11vw,170px);line-height:.82;letter-spacing:-.035em;font-style:italic}
.mmp-top h1 i{color:var(--accent);font-style:normal;margin-left:.04em}
.mmp-top p{margin:18px 0 0;max-width:560px;font-size:19px;line-height:1.45}
.mmp-cifras{display:grid;grid-template-columns:repeat(2,auto);gap:18px 36px;padding-bottom:6px}
.mmp-cifras b{display:block;font-family:Fraunces,serif;font-weight:900;font-size:clamp(40px,4.4vw,64px);line-height:.9;letter-spacing:-.02em}
.mmp-cifras span{display:block;margin-top:4px;font-size:11px;letter-spacing:.14em;text-transform:uppercase;font-weight:800}
.mmp-ult{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);margin:44px 0 10px;background:var(--paper);border:2px solid var(--ink);box-shadow:10px 10px 0 var(--ink);color:var(--ink);text-decoration:none}
.mmp-ult .ph{display:block;position:relative;min-height:340px;background:var(--ink);overflow:hidden;border-right:2px solid var(--ink)}
.mmp-ult .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .8s cubic-bezier(.2,.8,.2,1)}
.mmp-ult:hover .ph img{transform:scale(1.03)}
.mmp-ult .tx{padding:30px 32px;display:flex;flex-direction:column;gap:10px;min-width:0;container-type:inline-size}
.mmp-ult .num{font-family:Fraunces,serif;font-weight:900;font-variation-settings:'opsz' 144;font-size:min(120px,calc(132cqw / var(--n,6)));line-height:.85;letter-spacing:-.03em;white-space:nowrap}
.mmp-ult .lab{font-size:13px;letter-spacing:.16em;text-transform:uppercase;font-weight:800}
.mmp-ult .med{font-size:15px;line-height:1.45}
.mmp-ult .ver{margin-top:auto;align-self:flex-start;background:var(--yellow);color:var(--ink);border:2px solid var(--ink);box-shadow:4px 4px 0 var(--ink);padding:13px 18px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;font-size:14px;transition:transform .2s,box-shadow .2s}
.mmp-ult:hover .ver{transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--ink)}
.mmp-sec{padding-top:70px}
.mmp-h{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 30px;align-items:end;border-top:2px solid var(--ink);padding-top:14px;margin-bottom:26px}
.mmp-h h2{margin:0;font-size:clamp(38px,4.6vw,64px);line-height:.95;letter-spacing:-.02em}
.mmp-h h2 em{color:var(--accent)}
.mmp-h p{margin:0;max-width:520px;justify-self:end;text-align:right;font-size:15px;line-height:1.45;color:var(--muted)}
.mmp-chart{position:relative;background:var(--ink);padding:44px 22px 10px 44px;cursor:crosshair;user-select:none;-webkit-user-select:none}
.mmp-svg{display:block;width:100%;height:clamp(200px,26vw,320px);overflow:visible}
.mmp-plot{position:relative}
.mmp-yl{position:absolute;left:0;right:0;top:0;height:clamp(200px,26vw,320px);pointer-events:none}
.mmp-yl span{position:absolute;right:calc(100% + 8px);transform:translateY(-50%);color:rgba(255,255,255,.6);font:700 11px/1 Archivo,sans-serif}
.mmp-x{position:relative;height:30px}
.mmp-x span{position:absolute;top:-18px;transform:translateX(-50%);color:rgba(255,255,255,.65);font:700 12px/1 Archivo,sans-serif;letter-spacing:.06em}
.mmp-svg .b1{fill:var(--yellow)}.mmp-svg .b2{fill:#c9b23a}.mmp-svg .rec{fill:var(--accent)}
.mmp-svg .bars rect.on{fill:#fff}
.mmp-svg .avg line{stroke:var(--accent);stroke-width:2.5;vector-effect:non-scaling-stroke}
.mmp-svg .g{stroke:rgba(255,255,255,.14);stroke-width:1;vector-effect:non-scaling-stroke;stroke-dasharray:2 4}
.mmp-svg .gt{text-anchor:end}.mmp-svg .gt,.mmp-svg .ax text{fill:rgba(255,255,255,.6);font:700 11px/1 Archivo,sans-serif;letter-spacing:.06em}
.mmp-svg .ax text{text-anchor:middle}
.mmp-svg .ax .sep{stroke:rgba(255,255,255,.45);vector-effect:non-scaling-stroke}
.mmp-svg .rl{stroke:var(--accent);stroke-width:1.5;vector-effect:non-scaling-stroke}
.mmp-svg text{transform-box:fill-box}
.mmp-rec{position:absolute;top:14px;transform:translateX(-50%);white-space:nowrap;color:#fff;font-size:12px;letter-spacing:.08em;text-transform:uppercase;font-weight:700}
.mmp-rec b{color:var(--accent);font-weight:900}
.mmp-tip{position:absolute;bottom:calc(100% - 6px);transform:translateX(-50%);background:var(--paper);color:var(--ink);border:2px solid var(--ink);box-shadow:4px 4px 0 var(--yellow);padding:8px 12px;display:flex;flex-direction:column;gap:2px;white-space:nowrap;pointer-events:none;z-index:2}
.mmp-tip b{font-family:Fraunces,serif;font-size:20px;line-height:1}
.mmp-tip span{font-size:12px;letter-spacing:.08em;text-transform:uppercase;font-weight:700}
.mmp-rank{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px 40px;counter-reset:r}
.mmp-rank a{display:grid;grid-template-columns:28px 40px minmax(0,1fr) auto;grid-template-rows:auto auto;gap:4px 12px;align-items:center;padding:10px 0;border-bottom:1px solid rgba(22,20,15,.18);color:inherit;text-decoration:none}
.mmp-rank .pos{grid-column:1;grid-row:1/3;font-family:Fraunces,serif;font-weight:900;font-size:26px;color:var(--accent)}
.mmp-rank .av{grid-column:2;grid-row:1/3;width:40px;height:40px;border-radius:50%;background:#fff;border:2px solid var(--ink);overflow:hidden;display:block}
.mmp-rank .av img{width:100%;height:100%;object-fit:contain;padding:5px;box-sizing:border-box}
.mmp-rank .nm{grid-column:3;grid-row:1;font-family:Fraunces,serif;font-weight:900;font-style:italic;font-size:20px;line-height:1.1}
.mmp-rank .v{grid-column:4;grid-row:1;white-space:nowrap;font-size:11px;letter-spacing:.1em;text-transform:uppercase;font-weight:700;color:var(--muted);text-align:right}
.mmp-rank .v b{color:var(--ink);font-size:14px}
.mmp-rank .bar{grid-column:3/5;grid-row:2;height:8px;background:rgba(22,20,15,.1);display:block}
.mmp-rank .bar i{display:block;height:100%;background:var(--ink);transition:width .6s}
.mmp-rank a:hover .nm{text-decoration:underline;text-decoration-color:var(--accent);text-decoration-thickness:2px}
.mmp-rank a:hover .bar i{background:var(--accent)}
.mmp-anios{display:flex;flex-wrap:wrap;gap:8px;padding:0 0 26px;scroll-margin-top:90px}
.mmp-anios button{font:800 12px/1 inherit;letter-spacing:.12em;padding:9px 12px;border:2px solid var(--ink);background:transparent;color:var(--ink);cursor:pointer;min-height:36px}
.mmp-anios button:hover{background:var(--yellow)}
.mmp-anios button[aria-pressed="true"]{background:var(--ink);color:var(--yellow)}
.mmp-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:38px 26px}
.mmp-it a{display:block;color:inherit;text-decoration:none}
.mmp-it .ph{display:block;position:relative;aspect-ratio:4/3;background:var(--ink);border:2px solid var(--ink);overflow:hidden;box-shadow:5px 5px 0 var(--yellow);transition:transform .25s,box-shadow .25s}
.mmp-it .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
.mmp-it .cnt{position:absolute;right:8px;bottom:8px;background:var(--yellow);color:var(--ink);border:2px solid var(--ink);padding:4px 7px 3px;font-size:10px;letter-spacing:.1em;text-transform:uppercase;font-weight:800;line-height:1;display:flex;align-items:baseline;gap:5px}
.mmp-it .cnt b{font-family:Fraunces,serif;font-size:18px;letter-spacing:0}
.mmp-it a:hover .ph{transform:translate(-2px,-2px);box-shadow:7px 7px 0 var(--accent)}
.mmp-it a:hover .ph img{transform:scale(1.04)}
.mmp-it .rom{display:block;margin-top:12px;font-family:Fraunces,serif;font-weight:900;font-size:26px;line-height:1;letter-spacing:-.01em;overflow-wrap:anywhere}
.mmp-it .meta{display:block;margin-top:6px;font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:800;color:var(--muted)}
.mmp-it .med{display:block;margin-top:6px;font-size:14px;line-height:1.4}
.mmp-mas{display:flex;justify-content:center;padding:44px 0 80px}
.mmp-mas button{font:800 14px/1 inherit;letter-spacing:.12em;text-transform:uppercase;background:var(--ink);color:var(--yellow);border:0;padding:16px 26px;cursor:pointer;min-height:48px;box-shadow:5px 5px 0 var(--yellow)}
@media (max-width:760px){.mmp-top{grid-template-columns:1fr;padding-bottom:30px}html.lite .v-muchomas .mmp-top h1.soft{font-size:clamp(60px,18vw,90px)!important;line-height:.85!important}.mmp-x span.im{display:none}.mmp-x span{font-size:10px}.mmp-rec{left:12px!important;transform:none}.mmp-rank .nm{font-size:17px}.mmp-top p{font-size:17px}.mmp-cifras{gap:14px 24px}
 .mmp-ult{grid-template-columns:1fr;margin-top:30px;box-shadow:6px 6px 0 var(--ink)}.mmp-ult .ph{min-height:220px;border-right:0;border-bottom:2px solid var(--ink)}.mmp-ult .tx{padding:20px}
 .mmp-sec{padding-top:50px}.mmp-h{grid-template-columns:1fr}.mmp-h p{justify-self:start;text-align:left}
 .mmp-chart{padding:40px 10px 8px 34px;margin:0 -24px}.mmp-rec{font-size:10px}.mmp-rank{grid-template-columns:1fr}
 .mmp-anios{flex-wrap:nowrap;overflow-x:auto;margin:0 -24px;padding:0 24px 22px;scrollbar-width:none}.mmp-anios button{flex:none}
 .mmp-grid{grid-template-columns:repeat(2,1fr);gap:28px 14px}.mmp-it .rom{font-size:19px}.mmp-it .cnt b{font-size:15px}}

/* galería de portadas de una serie anual (p. ej. Personaje del año de Time) */
.gal-poy{--tr:#E4002B;padding:8px 0 64px}
.gp-hd{border-top:2px solid var(--ink);padding-top:12px;display:grid;grid-template-columns:1fr auto;align-items:end;gap:4px 24px;margin-bottom:28px}
.gp-k{grid-column:1/-1;color:var(--muted)}
.gp-hd h2{margin:0;font-size:clamp(34px,5vw,64px);line-height:.95;letter-spacing:-.01em}
.gp-hd h2 i{color:var(--tr)}
.gp-r{color:var(--muted);white-space:nowrap;padding-bottom:6px}
.gp-grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:34px 22px;grid-auto-flow:dense}
.gp-it a{display:block;color:inherit;text-decoration:none;position:relative}
.gp-c{display:block;position:relative;aspect-ratio:.76;background:var(--ink);border:6px solid var(--tr);box-shadow:0 1px 0 rgba(22,20,15,.2),0 10px 22px -12px rgba(22,20,15,.55);overflow:hidden;transition:transform .35s cubic-bezier(.2,.8,.2,1),box-shadow .35s}
.gp-c img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.gp-y{display:block;font-size:40px;line-height:.9;font-weight:900;margin:-24px 0 0 -6px;position:relative;z-index:1;color:var(--ink);text-shadow:3px 0 0 var(--paper),-3px 0 0 var(--paper),0 3px 0 var(--paper),0 -3px 0 var(--paper),2px 2px 0 var(--paper),-2px -2px 0 var(--paper),2px -2px 0 var(--paper),-2px 2px 0 var(--paper)}
.gp-n{display:block;font-weight:700;font-size:15px;line-height:1.2;margin-top:6px}
.gp-otra{display:inline-block;margin-top:6px;font-size:10px;letter-spacing:.08em;background:var(--ink);color:var(--paper);padding:3px 6px}
.gp-it a:hover .gp-c,.gp-it a:focus-visible .gp-c{transform:translateY(-6px) rotate(-1.5deg);box-shadow:0 1px 0 rgba(22,20,15,.2),0 22px 30px -14px rgba(22,20,15,.6)}
.gp-it a:hover .gp-c img{transform:scale(1.05)}
.gp-it a:hover .gp-n{text-decoration:underline;text-decoration-color:var(--tr);text-decoration-thickness:2px;text-underline-offset:3px}
.gp-it.cur{grid-column:span 2;grid-row:span 2}
.gp-it.cur .gp-c{border-width:9px}
.gp-it.cur .gp-y{font-size:84px;margin-top:-46px}
.gp-it.cur .gp-n{font-size:22px;font-family:Fraunces,Georgia,serif;font-style:italic;font-weight:900}
.gp-este{position:absolute;top:-12px;left:-10px;z-index:2;background:var(--yellow);color:var(--ink);padding:6px 9px;font-size:12px;transform:rotate(-3deg);box-shadow:2px 2px 0 var(--ink)}
.gp-it.cur a{cursor:default}
.gp-anim .gp-it{opacity:0;transform:translateY(18px);transition:opacity .5s ease,transform .6s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--i)*45ms)}
.gp-anim .gp-it.vis{opacity:1;transform:none}
@media (max-width:640px){.gp-hd{grid-template-columns:1fr}.gp-r{padding:0}.gp-grid{grid-template-columns:repeat(3,1fr);gap:26px 12px}
 .gp-c{border-width:4px}.gp-y{font-size:28px;margin-top:-18px}.gp-n{font-size:12.5px}.gp-it.cur{grid-column:1/-1;grid-row:auto}
 .gp-it.cur a{display:grid;grid-template-columns:52% 1fr;gap:0 14px;align-items:end}.gp-it.cur .gp-c{grid-row:1/4}.gp-it.cur .gp-y{font-size:56px;margin:0}.gp-it.cur .gp-n{font-size:19px}}

/* Navidad (del 6 de diciembre a las 00:01 al 6 de enero a las 15:59, cada año): comillas del logo en rojo y nieve en la cabecera que se acumula, desde cero y con el tiempo, sobre el filete inferior hasta ir tapándolo todo */
html.navidad .brand span,html.navidad .mh-brand span,html.navidad .lb-brand span,html.navidad .mast .reg.q,html.navidad .mini-q{color:#B3121F!important}
html.navidad .head,html.navidad .lite-bar,html.navidad .masthead{position:relative}
.nieve-nav{position:absolute;inset:0;pointer-events:none;z-index:40;overflow:hidden}
.head>*:not(.nieve-nav),.lite-bar>*:not(.nieve-nav),.masthead>*:not(.nieve-nav){position:relative;z-index:1}
html.navidad .head>*:not(.nieve-nav):hover,html.navidad .head>*:not(.nieve-nav):focus-within,html.navidad .lite-bar>*:not(.nieve-nav):hover,html.navidad .lite-bar>*:not(.nieve-nav):focus-within,html.navidad .masthead>*:not(.nieve-nav):hover,html.navidad .masthead>*:not(.nieve-nav):focus-within{z-index:41}
.nieve-nav canvas{position:absolute;left:0;top:0;display:block}
/* cortina de carga: hasta que la vista está montada solo se ve el logo; si algo fallase, a los 6 s se enseña lo que haya */
html:not(.montado) body>*{visibility:hidden;animation:incVer 0s 6s forwards}
html:not(.montado) body::before{content:'inc»';position:fixed;left:50%;top:42%;transform:translate(-50%,-50%);font:italic 900 72px/1.1 'Fraunces',Georgia,serif;font-variation-settings:'SOFT' 100,'WONK' 1,'opsz' 144;background:linear-gradient(90deg,#16140F 0 70%,#D1006F 70%);-webkit-background-clip:text;background-clip:text;color:transparent;padding:0 6px;z-index:9999;pointer-events:none;animation:incFuera 0s 6s forwards}
html:not(.montado) body::after{content:'';position:fixed;left:50%;top:calc(42% + 56px);width:140px;height:6px;margin-left:-70px;background:linear-gradient(90deg,#00A0DC 0 25%,#D1006F 25% 50%,#FFD400 50% 75%,#16140F 75%);z-index:9999;pointer-events:none;animation:incBarra 1s ease-in-out infinite alternate,incFuera 0s 6s forwards}
@keyframes incVer{to{visibility:visible}}
@keyframes incFuera{to{visibility:hidden}}
@keyframes incBarra{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
html.montado body{animation:incEntra .25s ease-out}
@keyframes incEntra{from{opacity:0}}
@media (prefers-reduced-motion:reduce){html:not(.montado) body::after{animation:incFuera 0s 6s forwards}html.montado body{animation:none}}
.crumbs .k-esp{color:var(--accent)}
.ficha .esps{margin-top:14px}
.ficha dd{line-height:1.5}
.hero-card p,.ficha dd,.fuente,.fuente p{font-family:'Instrument Sans',sans-serif!important}
.ficha .esps{display:flex;justify-content:center}
/* las comillas de los logos, enteras (Safari recortaba su cola izquierda) */
.brand span,.mh-brand span,.lb-brand span{display:inline-block;padding:0 .06em 0 .14em;margin:0 -.06em 0 -.14em}
/* botones de Tumblr (Seguir, Únete a Tumblr…): abajo a la derecha, para no tapar la cabecera */
iframe.tmblr-iframe,iframe[class*="tmblr-iframe"]{top:auto!important;bottom:10px!important;right:10px!important;left:auto!important;position:fixed!important}
/* especial web: banda blanca de borde a borde */
.v-home .ew{background:#fff;color:var(--ink);margin:64px 0 0;padding:60px 0 0;border-top:6px solid var(--ink);border-bottom:6px solid var(--ink);position:relative;z-index:1}
.v-home .ew-in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.15fr);gap:56px;align-items:center}
.v-home .ew-k{color:var(--accent);font-size:13px;letter-spacing:3px}
.v-home .ew h2{font-size:clamp(56px,7.4vw,108px);line-height:.88;margin:14px 0 18px;letter-spacing:-.01em}
.v-home .ew h2 a{color:var(--ink);text-decoration:none}.v-home .ew h2 em{color:var(--accent);font-style:inherit}
.v-home .ew p{font:400 19px/1.5 'Instrument Sans',sans-serif;max-width:480px;margin:0 0 28px}
.v-home .ew-cta{display:inline-block;background:var(--accent);color:#fff;font:800 15px Archivo,sans-serif;letter-spacing:3px;text-transform:uppercase;padding:18px 26px;box-shadow:7px 7px 0 var(--ink);text-decoration:none;transition:transform .15s,box-shadow .15s}
.v-home .ew-cta:hover,.v-home .ew-cta:focus-visible{transform:translate(-3px,-3px);box-shadow:10px 10px 0 var(--ink)}
.v-home .ew-post{display:inline-block;margin-left:26px;font:800 13px Archivo,sans-serif;letter-spacing:2px;text-transform:uppercase;color:var(--ink);text-decoration:underline;text-underline-offset:5px}
.v-home .ew-nav{display:block;border-radius:12px;overflow:hidden;background:#2B2822;box-shadow:14px 14px 0 var(--yellow);transform:rotate(1.2deg);text-decoration:none}
.v-home .ew-bar{display:flex;gap:8px;align-items:center;padding:10px 14px}.v-home .ew-bar i{width:11px;height:11px;border-radius:50%;background:#5A554B}
.v-home .ew-bar span{margin-left:12px;flex:1;background:#3A362E;color:#BDB5A3;font:600 13px Archivo,sans-serif;padding:5px 12px;border-radius:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v-home .ew-win{display:block;aspect-ratio:16/10;overflow:hidden;background:var(--paper)}.v-home .ew-win img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.v-home .ew-tira{margin-top:60px;background:var(--ink);padding:18px 0 18px max(24px,calc((100% - 1312px)/2));overflow:hidden}
.v-home .ew-tr{display:flex;gap:16px;overflow-x:auto;scrollbar-width:none;-ms-overflow-style:none;scroll-snap-type:x proximity}
.v-home .ew-tr::-webkit-scrollbar{display:none}
.v-home .ew-tr a{flex:0 0 250px;background:#fff;padding:8px 8px 10px;text-decoration:none;color:var(--ink);scroll-snap-align:start;transition:transform .15s}
.v-home .ew-tr a:hover{transform:translateY(-4px)}
.v-home .ew-tr img{width:100%;height:150px;object-fit:cover;object-position:top;display:block}
.v-home .ew-tr .caps{display:block;font-size:11px;letter-spacing:2px;margin-top:8px}
.v-home .ew+.wrap>section:first-child{margin-top:72px}
/* especial web con muro de portadas de fondo (p. ej. /eps50) */
.ew-mf{position:relative;overflow:hidden;isolation:isolate}
.v-home .ew.ew-mf{background:#121110;color:#fff;padding:110px 0 0;border-color:var(--ink)}
.ew-mf .ewmf{position:absolute;inset:0;z-index:-1;overflow:hidden}
.ew-mf .ewmf::after{content:'';position:absolute;inset:0;background:linear-gradient(90deg,rgba(18,17,16,.92) 0,rgba(18,17,16,.78) 45%,rgba(18,17,16,.35) 100%)}
.ew-mf .ewmf-cols{position:absolute;inset:-30% -4%;display:grid;grid-template-columns:repeat(var(--n),1fr);gap:16px;transform:rotate(-4deg)}
.ew-mf .ewmf-c{overflow:hidden;min-width:0}
.ew-mf .ewmf-p{animation:mfSube 160s linear infinite;width:100%!important;max-width:100%}
.ew-mf .ewmf-c:nth-child(even) .ewmf-p{animation-direction:reverse}
.ew-mf .ewmf-p img{display:block;width:100%;height:auto}
@keyframes mfSube{to{transform:translateY(-50%)}}
/* banda con el patrón de estrellas y franjas (p. ej. /america250) */
.ew-mf .ewpt{background:#334589 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='144' height='90' viewBox='0 0 144 90'%3E%3Crect width='144' height='90' fill='%23334589'/%3E%3Cg fill='%23C8372D'%3E%3Crect x='14' y='9' width='44' height='8'/%3E%3Crect x='14' y='25' width='44' height='8'/%3E%3Crect x='86' y='54' width='44' height='8'/%3E%3Crect x='86' y='70' width='44' height='8'/%3E%3C/g%3E%3Cg fill='%23fff'%3E%3Cpath transform='translate(108 23) scale(15)' d='M0 -1 L.225 -.309 L.951 -.309 L.363 .118 L.588 .809 L0 .382 L-.588 .809 L-.363 .118 L-.951 -.309 L-.225 -.309Z'/%3E%3Cpath transform='translate(36 68) scale(15)' d='M0 -1 L.225 -.309 L.951 -.309 L.363 .118 L.588 .809 L0 .382 L-.588 .809 L-.363 .118 L-.951 -.309 L-.225 -.309Z'/%3E%3C/g%3E%3C/svg%3E") 0 0/108px 67.5px}
.v-home .ew.ew-mf.ew-pt .ew-in{grid-template-columns:minmax(0,1fr) minmax(0,400px);gap:64px;padding-bottom:90px}
.v-home .ew-cv{display:block;transform:rotate(3deg);transition:transform .25s;justify-self:end;width:100%;max-width:400px}
.v-home .ew-cv:hover{transform:rotate(1deg) translateY(-6px)}
.v-home .ew-cv img{display:block;width:100%;height:auto;box-shadow:0 34px 70px rgba(5,8,25,.6)}
.lt-web.ew-pt{display:grid;grid-template-columns:minmax(0,1fr) 34%;column-gap:16px;align-items:start;justify-items:start}
.lt-web.ew-pt>*{grid-column:1/-1}.lt-web.ew-pt>.ewmf{grid-column:auto}
.lt-web.ew-pt .lt-kk,.lt-web.ew-pt .lt-ht{grid-column:1}
.lt-web.ew-pt .lt-cv{display:block;grid-column:2;grid-row:1/3;width:100%;margin:4px 0 12px;transform:rotate(3deg)}
.lt-web.ew-pt .lt-cv img{display:block;width:100%;height:auto;box-shadow:0 14px 30px rgba(5,8,25,.55)}
@media (max-width:900px){.v-home .ew.ew-mf.ew-pt .ew-in{grid-template-columns:minmax(0,1fr) minmax(0,260px);gap:32px}}
/* banda «duelo» (p. ej. /versiones29n): mitad roja y mitad azul, con la imagen del especial ancha a la derecha */
.ew-mf .ewdu{background:linear-gradient(90deg,#C4242C 0,#C4242C 50%,#1E4892 50%,#1E4892 100%)}
.ew-mf .ewdu::after{background:linear-gradient(90deg,rgba(22,20,15,.86) 0,rgba(22,20,15,.55) 45%,rgba(22,20,15,.1) 100%)}
.lt-web.ew-mf .ewdu::after{background:rgba(22,20,15,.62)}
.v-home .ew.ew-mf.ew-pt.ew-du .ew-in{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)}
.v-home .ew-du .ew-cv{transform:none;max-width:none}.v-home .ew-du .ew-cv:hover{transform:translateY(-4px)}
.v-home .ew-du .ew-cv img{border:6px solid #fff}
.lt-web.ew-pt.ew-du{display:flex;flex-direction:column}.lt-web.ew-du .lt-cv{order:-1;width:100%;transform:none;margin:0 0 14px}
.ew-mf .ewpt::after{background:linear-gradient(90deg,rgba(20,28,62,.94) 0,rgba(20,28,62,.8) 45%,rgba(20,28,62,.3) 100%)}
@media (prefers-reduced-motion:reduce){.ew-mf .ewmf-p{animation:none}}
.v-home .ew.ew-mf .ew-in{grid-template-columns:minmax(0,1fr);max-width:none;padding-bottom:110px}
.v-home .ew.ew-mf .ew-tx{max-width:760px}
.v-home .ew.ew-mf .ew-nav{display:none}
.v-home .ew.ew-mf h2 a{color:#fff}.v-home .ew.ew-mf h2 em{color:var(--yellow)}
.v-home .ew.ew-mf .ew-k{color:var(--yellow)}
.v-home .ew.ew-mf p{color:#E8E3D8}
.v-home .ew.ew-mf .ew-cta{box-shadow:7px 7px 0 var(--yellow)}
.v-home .ew.ew-mf .ew-tira{margin-top:0}
.lt-web.ew-mf{background:#121110;color:#fff;padding-top:60px;padding-bottom:60px}
.lt-web.ew-mf .ewmf::after{background:rgba(18,17,16,.72)}.lt-web.ew-mf .ewpt::after{background:rgba(20,28,62,.74)}
.lt-web.ew-mf .lt-kk{color:var(--yellow)}.lt-web.ew-mf .lt-ht em{color:var(--yellow)}.lt-web.ew-mf .lt-wp{color:#E8E3D8}
.lt-web.ew-mf .lt-cta{box-shadow:4px 4px 0 var(--yellow)}
@media (max-width:900px){.v-home .ew{padding-top:40px}.v-home .ew-in{grid-template-columns:1fr;gap:36px}.v-home .ew-post{display:block;margin:18px 0 0}.v-home .ew-tira{margin-top:44px}.v-home .ew-tr a{flex-basis:200px}.v-home .ew-tr img{height:120px}}
/* avisos de portada: tira bajo la cabecera (A) y columna junto al destacado (D) */
.v-home .tira{display:flex;align-items:center;gap:18px;border-bottom:1px solid var(--ink);padding:12px 0;margin:-6px 0 18px}
.v-home .tira[hidden],.v-home .colav[hidden]{display:none}
.tira .tr-k,.colav .cl-k{font:800 12px Archivo,sans-serif;letter-spacing:2.5px;text-transform:uppercase;color:var(--accent);flex-shrink:0}
.tira .x{margin-left:auto}
.tira .tr-t{flex:1;min-width:0;font-size:24px;line-height:1.1;color:var(--ink);text-decoration:none}
.tira .tr-t em,.colav .cl-t em{color:var(--accent);font-style:inherit}
.tira .tr-q{color:var(--accent)}
.tira .tr-t:hover,.colav .cl-t:hover{text-decoration:underline;text-decoration-color:var(--accent);text-decoration-thickness:2px;text-underline-offset:4px}
.cbar{display:flex;flex-shrink:0}.cbar i{display:block;width:22px;height:12px}
.tira .x,.colav .x,.colav .cl-c button{background:none;border:0;padding:4px 6px;font:700 20px Archivo,sans-serif;line-height:1;color:var(--ink);cursor:pointer;min-width:32px;min-height:32px}
.colav{position:relative;width:290px;border-top:3px solid var(--ink);padding-top:12px;margin:0 0 30px}
.colav .cl-k{display:flex;justify-content:space-between;align-items:center}
.colav .cl-c{display:flex;align-items:center;gap:2px;color:var(--ink);font-weight:700;letter-spacing:1px}
.colav .cl-k{font-size:11px;line-height:1.2}
.colav .x,.colav .cl-c button{font-size:14px;padding:0 0 0 8px;min-width:0;min-height:0;line-height:1}
.colav .cl-c button{font-size:15px}
.colav .cl-t{display:block;font-size:30px;line-height:1.02;color:var(--ink);text-decoration:none;margin:8px 0 12px}
.colav .cbar{width:100%}.colav .cbar i{flex:1;width:auto;height:8px}
.v-home .hero .colav.en-hero{grid-column:8/13;grid-row:1;justify-self:end;align-self:start;margin:-30px 30px 0 0;z-index:3}
.v-home .sec-head .colav.en-sh{margin:0 0 0 auto;align-self:flex-end}
.colav.go{animation:clIn .6s cubic-bezier(.2,.8,.2,1) both}
@keyframes clIn{from{opacity:0;transform:translateY(-14px)}}
@media (prefers-reduced-motion:reduce){.colav.go{animation:none}}
@media (max-width:700px){.v-home .tira{flex-wrap:wrap;gap:6px 14px}.tira .tr-t{flex-basis:100%;order:3;font-size:21px}.colav{width:auto}}
.dos-sheets{display:flex;flex-direction:column;gap:34px}.dos-sheets .main-sheet+.main-sheet{transform:rotate(.7deg)}
@media (max-width:760px){.main-sheet .shot{min-height:0}}
html.lite .main-sheet .shot{min-height:0}

.pie-aj{font-family:'Archivo',sans-serif;font-size:14px;line-height:1.45;color:var(--muted);margin:14px 0 0;padding-left:12px;border-left:3px solid var(--accent);text-align:left}
.pie-f{display:block;font-family:'Archivo',sans-serif;font-size:12px;line-height:1.35;color:var(--muted);margin-top:4px}

.fuente.plegable{position:relative;padding-right:56px!important}
.fuente .f-res{display:none}
.fuente.plegable:not(.abierta) .f-res{display:block;flex:0 0 auto;white-space:nowrap}
.fuente.plegable:not(.abierta) .f-tx{display:none}
.fuente.plegable:not(.abierta) .f-avs{flex:1 1 auto;max-width:none}
.fuente.abierta{flex-wrap:wrap}
.fuente.abierta .f-tx{flex:1 1 100%}
.fuente.abierta .f-avs{flex:1 1 100%;max-width:none;-webkit-mask-image:none;mask-image:none}
.fuente.abierta .f-track{flex-wrap:wrap;width:auto;row-gap:10px}
.f-track{display:flex;width:max-content}
.f-track .f-av{margin-right:10px}
.f-dup{display:flex}
.f-track.gira{animation:f-rueda var(--dur,20s) linear infinite}
.f-avs:hover .f-track,.f-avs:focus-within .f-track{animation-play-state:paused}
.f-avs:has(.gira){-webkit-mask-image:linear-gradient(90deg,transparent,#000 18px,#000 calc(100% - 18px),transparent);mask-image:linear-gradient(90deg,transparent,#000 18px,#000 calc(100% - 18px),transparent)}
@keyframes f-rueda{to{transform:translateX(-50%)}}
.f-av-l{border-radius:50%;background:rgba(255,255,255,.14);color:#fff;font:800 20px 'Archivo',sans-serif;text-decoration:none}
.k-av{display:inline-block;width:1.25em;height:1.25em;object-fit:contain;vertical-align:-.3em;filter:brightness(0)}
.k-avs{display:inline-flex;align-items:center;gap:.15em;margin-right:.35em;vertical-align:-.3em;flex-wrap:wrap}
.k-avs .k-av{margin:0!important;vertical-align:0}
svg .m{--lbl:transparent}
.m-id.multi.mucho{gap:12px 18px}
.m-id.multi.mucho .m-logo{max-height:28px;max-width:116px}
.f-mas{position:absolute;right:10px;top:50%;transform:translateY(-50%);width:40px;height:40px;border:2px solid var(--yellow);background:transparent;color:var(--yellow);display:grid;place-items:center;cursor:pointer;transition:transform .2s}
.fuente.abierta .f-mas{top:12px;transform:rotate(180deg)}
.f-mas:focus-visible{outline:3px solid #fff;outline-offset:2px}

.lite-bar,.lite-menu{display:none}
.ver-sw,.lm-ver{background:none;border:0;padding:6px 0;font:700 13px 'Archivo',sans-serif;letter-spacing:.5px;color:inherit;text-decoration:underline;text-underline-offset:3px;cursor:pointer;opacity:.8}
html.lite .page>.head,html.lite .mini-head,html.lite .v-home .topbar{display:none!important}
html.lite .lite-bar{display:flex;position:sticky;top:0;z-index:70;align-items:center;justify-content:space-between;gap:10px;padding:8px 16px;background:var(--paper);border-bottom:2px solid var(--ink)}
.lb-brand{font-size:34px;line-height:1;color:var(--ink);padding-bottom:4px}.lb-brand span{color:var(--accent)}
.lb-acc{display:flex;align-items:center;gap:4px}
.lb-btn,.lb-nov{min-width:44px;height:44px;display:inline-flex;align-items:center;justify-content:center;background:none;border:0;color:var(--ink);position:relative;cursor:pointer;padding:0}
.lb-nov svg{width:26px;height:26px;color:var(--accent)}
.lb-n{position:absolute;top:3px;right:1px;background:var(--accent);color:#fff;font:800 11px/18px 'Archivo',sans-serif;min-width:18px;height:18px;border-radius:9px;text-align:center;padding:0 4px}
.lb-menu{display:inline-flex;align-items:center;gap:8px;height:40px;margin-left:4px;padding:0 12px;border:2px solid var(--ink);background:var(--ink);color:var(--paper);font:800 12px 'Archivo',sans-serif;letter-spacing:1.5px;text-transform:uppercase;cursor:pointer}
.lb-menu[aria-expanded=true]{background:var(--accent);border-color:var(--accent)}
.lb-h{display:flex;flex-direction:column;gap:3px}.lb-h i{display:block;width:15px;height:2px;background:currentColor}
html.lite .lite-menu:not([hidden]){display:flex;flex-direction:column;gap:22px;position:fixed;left:0;right:0;bottom:0;top:62px;z-index:69;background:var(--paper);padding:18px 16px 40px;overflow-y:auto}
.lite-menu .srch{width:100%;min-height:48px}.lite-menu .srch input{width:100%;font-size:17px}
.lite-menu .srch .ac{width:100%}
.lm-nav{display:flex;flex-direction:column}
.lm-nav a{font-family:'Fraunces',serif;font-style:italic;font-weight:900;font-variation-settings:'SOFT' 100,'WONK' 1,'opsz' 144;font-size:32px;line-height:1.1;padding:9px 0;border-bottom:1px solid #CFC8B8;color:var(--ink)}
.lm-nav a:active,.lm-nav a:hover{color:var(--accent)}
.lm-apoya{align-self:flex-start;background:var(--ink);color:var(--yellow);font:800 14px 'Archivo',sans-serif;letter-spacing:1.5px;text-transform:uppercase;padding:14px 20px}
.lite-menu .soc{display:flex;gap:10px}
html.lite body.lm-abierto{overflow:hidden}
html.lite .v-home .masthead{min-height:0;padding-top:8px}
html.lite .v-home .mast{font-size:31vw}
html.lite .v-home .side{display:none}
html.lite .v-home .prueba{position:relative;left:auto;right:auto;top:auto;bottom:auto;width:auto;max-width:100%;margin:4px 0 26px}
html.lite .v-home .faldon{margin-top:0}
html.lite .v-home .scatter{display:none}
html.lite .v-home .mas{margin:18px 0 60px}
html.lite .v-home .sec-head h2{font-size:44px}
html.lite .v-home .vit{display:flex;flex-direction:column;gap:14px}
html.lite .v-home .vit-stage{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
html.lite .v-home .medios .cinta{display:none}
html.lite .v-home .logos{grid-template-columns:repeat(3,minmax(0,1fr))}
html.lite .v-ficha .grid{display:flex!important;flex-direction:column;gap:0!important}
html.lite .v-ficha .grid .card{display:grid!important;grid-template-columns:84px minmax(0,1fr);grid-template-rows:auto auto 1fr;column-gap:12px;row-gap:4px;padding:12px 0!important;margin:0!important;border:0!important;border-bottom:1px solid #CFC8B8!important;box-shadow:none!important;transform:none!important;background:none!important}
html.lite .v-ficha .grid .card .ph{grid-row:1/4;width:84px!important;height:84px!important;aspect-ratio:auto!important;margin:0!important;border:2px solid var(--ink)}
html.lite .v-ficha .grid .card .ph img{width:100%;height:100%;object-fit:cover}
html.lite .v-ficha .grid .card .tape,html.lite .v-ficha .grid .card .ico,html.lite .v-ficha .grid .card .by{display:none!important}
html.lite .v-ficha .grid .card .tt{font-size:17px!important;line-height:1.15}
html.lite .wk-top .av-slot{display:none!important}
html.lite .v-home .mm-num{font-size:15vw;white-space:nowrap;overflow:hidden}
html.lite .v-home .film{transform:none}
html.lite .v-home .frames{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px}
html.lite .v-home .frames .frame{flex:0 0 42%;scroll-snap-align:start}
html.lite .v-home .proj h3{font-size:38px!important;overflow-wrap:anywhere}
html.lite .legacy{font-size:13px}
/* ===== Actualidad Económica (#aeco) ===== */
:root{--ae:#0A7C66}
body.v-ae .layout .aside{order:-1;margin-bottom:34px}
body.v-ae .post>.title,body.v-ae .post .crumbs:not(.ae-hd .crumbs){display:none}
.ae-hd{background:var(--ae);color:#fff;padding:34px 0 0;overflow:hidden;border-bottom:2px solid var(--ink)}
.ae-hd .crumbs{color:#BFF2E2;margin-bottom:18px}.ae-hd .crumbs a{color:#fff}.ae-hd .crumbs i{color:var(--yellow)}
.ae-k{display:block;font:800 12px 'Archivo',sans-serif;letter-spacing:2.5px;text-transform:uppercase;color:#BFF2E2}
.ae-hd h1{font-size:clamp(42px,6vw,84px);line-height:.95;margin:10px 0 18px;color:#fff}
.ae-hd h1 em{color:var(--yellow)}
.ae-hd h1 span{display:block;font-size:.46em;color:var(--yellow);margin-top:6px}
.ae-hd svg{display:block;width:100%;height:90px}
.ae-hd .ae-l1{stroke-dasharray:2400;stroke-dashoffset:2400;animation:aeLin 2.4s .3s ease-out forwards}
@keyframes aeLin{to{stroke-dashoffset:0}}
.ae-meta{background:#fff;border-bottom:2px solid var(--ink)}
.ae-meta .wrap{display:flex;flex-wrap:wrap;gap:10px 40px;padding-top:16px;padding-bottom:16px}
.ae-meta div>div{font:800 11px 'Archivo',sans-serif;letter-spacing:2px;text-transform:uppercase}
.ae-meta b{display:block;font:italic 900 30px/1.05 'Fraunces',serif;font-variation-settings:'SOFT' 100,'WONK' 1,'opsz' 144;color:var(--ae);letter-spacing:0;text-transform:none}
.ae-meta b a{color:inherit;text-decoration:none}
.ae-rows{display:flex;flex-direction:column}
.ae-sem{display:grid;grid-template-columns:170px minmax(0,1fr);gap:28px;padding:30px 0;border-bottom:1px solid #CFC8B8}
.ae-sem:first-child{padding-top:6px}
.ae-eje{border-right:3px solid var(--ae);padding-right:18px;text-align:right;position:relative;display:flex;flex-direction:column;align-items:flex-end;gap:6px}
.ae-eje::after{content:'';position:absolute;right:-10px;top:8px;width:17px;height:17px;border-radius:50%;background:var(--yellow);border:3px solid var(--ae)}
.ae-n{font:italic 900 46px/1 'Fraunces',serif;color:var(--ae)}
.ae-d{font:800 11px 'Archivo',sans-serif;letter-spacing:2px;text-transform:uppercase}
.ae-t{font:600 17px/1.25 'Fraunces',serif;margin-top:6px}
.ae-au{font:600 13px/1.3 'Archivo',sans-serif;color:var(--muted)}
.ae-ph{display:block;padding:0;border:2px solid var(--ink);box-shadow:7px 7px 0 var(--ink);background:#fff;cursor:zoom-in;position:relative;width:100%}
.ae-ph img{display:block;width:100%;height:100%;object-fit:contain}
@media (max-width:760px){.ae-sem{grid-template-columns:1fr;gap:14px;padding:22px 0}.ae-eje{text-align:left;align-items:flex-start;border-right:0;border-left:3px solid var(--ae);padding:0 0 0 16px;flex-direction:row;flex-wrap:wrap;align-items:baseline;gap:4px 12px}.ae-eje::after{left:-10px;right:auto}.ae-n{font-size:34px}.ae-t{flex-basis:100%;margin:0}.ae-hd h1{font-size:40px}.ae-meta b{font-size:24px}}
.ae-close{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:34px 0 8px;padding-top:26px;border-top:3px solid var(--ae)}
.ae-pn{display:grid;grid-template-columns:120px minmax(0,1fr);gap:18px;align-items:center;border:2px solid var(--ink);background:#fff;padding:14px;color:var(--ink);text-decoration:none;box-shadow:6px 6px 0 var(--ae);transition:transform .15s,box-shadow .15s}
.ae-pn:hover,.ae-pn:focus-visible{transform:translate(-2px,-2px);box-shadow:8px 8px 0 var(--ae)}
.ae-pn.sig{grid-column:2;grid-template-columns:minmax(0,1fr) 120px;text-align:right}.ae-pn.sig .ae-pth{order:2}
.ae-pth{aspect-ratio:4/3;background:#E3EFEA;overflow:hidden;display:block}.ae-pth img{width:100%;height:100%;object-fit:cover;display:block}
.ae-ptx{display:flex;flex-direction:column;gap:6px}.ae-ptx .caps{color:var(--ae)}.ae-pt{font-size:22px;line-height:1.1}.ae-pp{font-size:13px;color:#5b5648}
@media (max-width:760px){.ae-close{grid-template-columns:1fr}.ae-pn.sig{grid-column:auto}.ae-pn,.ae-pn.sig{grid-template-columns:90px minmax(0,1fr);text-align:left}.ae-pn.sig .ae-pth{order:0}.ae-pt{font-size:19px}}
@media (prefers-reduced-motion:reduce){.ae-hd .ae-l1{animation:none;stroke-dashoffset:0}}
.card .ph{position:relative}
.card .ph .sec{position:absolute;top:8px;left:8px;background:var(--ink);color:var(--yellow);font:800 11px 'Archivo',sans-serif;letter-spacing:1.5px;text-transform:uppercase;padding:5px 8px;z-index:1}

.card .ph .sec.sec-ae{background:var(--ae);color:#fff}
html.lite .card .ph .sec{top:3px;left:3px;font-size:7.5px;letter-spacing:.5px;padding:2px 4px}
.ls-bar{display:flex;flex-wrap:wrap;align-items:center;gap:10px 12px;padding:30px 0 0}
.ls-bar select{font:700 15px 'Archivo',sans-serif;border:2px solid var(--ink);background:#fff;color:var(--ink);padding:9px 34px 9px 12px;min-height:44px;-webkit-appearance:none;appearance:none;background-image:linear-gradient(45deg,transparent 50%,var(--ink) 50%),linear-gradient(135deg,var(--ink) 50%,transparent 50%);background-position:calc(100% - 18px) 19px,calc(100% - 12px) 19px;background-size:6px 6px;background-repeat:no-repeat;cursor:pointer}
.ls-bar .ls-n{font:italic 600 17px 'Fraunces',serif;color:var(--muted)}
.ls-mas{display:block;margin:0 auto 70px}
.ls-vacio{font:italic 20px 'Fraunces',serif;padding:30px 0}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.pub-f{margin:0 0 14px;font:800 11px/1.3 'Archivo',sans-serif;letter-spacing:2px;text-transform:uppercase;color:var(--muted)}
.pub-f time{color:var(--ink)}
/* ===== móvil: reglas comunes (tamaños con techo, sin giros, imágenes dentro de su caja) ===== */
html.lite h1.soft,html.lite .title h1,html.lite .eh h1{font-size:clamp(30px,9vw,38px)!important;line-height:1.02!important;letter-spacing:-.01em!important;overflow-wrap:break-word}
html.lite .idx-top h1,html.lite .nov-top h1,html.lite .cr-top h1{font-size:clamp(32px,10vw,40px)!important}
html.lite .big-ico{width:52px!important;height:52px!important}
html.lite .eh .big{width:64px!important;height:64px!important}
html.lite .eh .in{padding-top:22px!important;padding-bottom:22px!important;gap:12px!important}
html.lite .eh .meta{font-size:11px;gap:4px 12px}
html.lite .card,html.lite .ec,html.lite .main-sheet,html.lite .frame,html.lite .sheet,html.lite .polaroid,html.lite .wk-sample,html.lite .wk-top>*{transform:none!important}
html.lite .tape{display:none!important}
html.lite .v-x .bento .fr{transform:none!important}
html.lite img{max-width:100%}
html.lite .who .chips,html.lite .others .chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding-bottom:6px;margin-right:-16px;padding-right:16px}
html.lite .who .chips::-webkit-scrollbar,html.lite .others .chips::-webkit-scrollbar{display:none}
html.lite .who .chips a,html.lite .others .chips a{flex-shrink:0}
html.lite .hb{grid-template-columns:minmax(0,1.4fr) minmax(0,1fr) 40px!important}
html.lite .hb a{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:14px!important}
html.lite .name-row .av-medio,html.lite .wk-top .logo-big{max-width:56px;max-height:56px}
html.lite .wk-top img{max-height:64px;width:auto}
html.lite .lc-tit,html.lite .post .title{gap:12px}
html.lite .work{transform:none!important;box-shadow:5px 5px 0 var(--ink)!important;width:100%!important;max-width:none!important}
html.lite .work img{max-height:56vh;width:100%;object-fit:contain}
html.lite .work figcaption{padding-right:76px}
html.lite .fhero{flex-direction:column!important;align-items:stretch!important}
html.lite .fhero .fvis{width:100%!important;max-width:none!important;order:2;margin-top:18px}
html.lite .name-row .av-medio img,html.lite .name-row .av-medio svg,html.lite .name-row .av-medio .av-slot{max-width:52px!important;max-height:52px!important;width:auto!important}
html.lite .name-row .av-medio{font-size:10px}



mark.subr{background:none;color:inherit;padding:.06em .24em;margin:0 -.08em;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 40' preserveAspectRatio='none'%3E%3Cpath d='M6 9C34 3 70 8 104 4s68 1 90 5c4 7 3 16 1 24-30 3-62 0-98 4S26 38 4 34C1 27 2 16 6 9z' fill='white'/%3E%3C/svg%3E");background-repeat:no-repeat;background-size:100% 96%;background-position:0 55%;-webkit-box-decoration-break:clone;box-decoration-break:clone}

.dd{position:relative;display:inline-flex}
.dd-b{font:inherit;letter-spacing:inherit;text-transform:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;display:inline-flex;gap:5px;align-items:center}
.dd-b i{font-style:normal;font-size:.8em;transition:transform .15s}
.dd-b[aria-expanded=true] i{transform:rotate(180deg)}
.dd-m{position:absolute;top:calc(100% + 10px);right:0;z-index:60;display:flex;flex-direction:column;min-width:200px;background:var(--paper);border:2px solid var(--ink);box-shadow:6px 6px 0 var(--ink)}
.dd-m[hidden]{display:none}
.dd-m a{padding:11px 16px;white-space:nowrap;border-bottom:1px solid #CFC8B8}
.dd-m a:last-child{border-bottom:0}
.dd-m a:hover,.dd-m a:focus-visible{background:var(--ink);color:var(--paper)}
@media (max-width:820px){.topbar .hd-right nav .dd{display:none}}

.post-raw{display:none}
.title h1.auto{font-size:clamp(34px,4.2vw,64px);line-height:1.02;letter-spacing:-.015em}
.title h1 em{color:var(--accent)}
.body .npf_row,.body figure{display:none}
.body blockquote.npf_indented{display:none}
.body h1{display:none}
.mm-items{display:flex;flex-direction:column;gap:56px}
.mm-it{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:28px;align-items:center}
.mm-it .txt{display:flex;flex-direction:column;gap:8px}
.mm-it .md{display:inline-flex;align-items:center;gap:10px;font-size:13px;font-weight:800;letter-spacing:2px;text-transform:uppercase}
.mm-it .md img{width:36px;height:36px;object-fit:contain}
.mm-it h2{margin:0;font-family:'Fraunces',serif;font-weight:700;font-size:26px;line-height:1.1}
.mm-it .by{font-family:'Fraunces',serif;font-style:italic;font-size:17px}
.mm-it .by a{border-bottom:2px solid var(--accent)}
.mm-n{font-family:'Fraunces',serif;font-style:italic;font-weight:900;font-size:40px;color:var(--accent);line-height:1}
.pn a .t{font-family:'Fraunces',serif;font-weight:700;font-size:22px}
/* listado provisional */
.lst{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:44px 28px;padding:40px 0 70px}
.lc{position:relative;background:#fff;padding:12px 12px 18px;box-shadow:7px 7px 0 var(--ink);display:flex;flex-direction:column;gap:9px;transition:transform .2s}
.lc:hover{transform:translateY(-4px)}
.lc .ph{aspect-ratio:4/3;overflow:hidden;background:#DAD4C6 radial-gradient(#16140F 1.1px,transparent 1.3px) 0 0/7px 7px}
.lc .ph img{width:100%;height:100%;object-fit:cover;object-position:top;display:block}
.lc .kicker{font-size:12px;font-weight:800;letter-spacing:2px;text-transform:uppercase;display:flex;align-items:center;gap:6px}
.lc .kicker img{width:16px;height:16px;object-fit:contain;filter:brightness(0)}
.lc .tt{font-family:'Fraunces',serif;font-weight:700;font-size:21px;line-height:1.12}
.lc .sec{position:absolute;top:22px;left:22px;background:var(--ink);color:var(--yellow);font-size:11px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;padding:5px 8px}
.pag{display:flex;justify-content:space-between;gap:12px;padding:0 0 70px}
.pag a{background:var(--ink);color:var(--paper);padding:14px 20px;font-size:13px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase}
.tag-head{padding:30px 0 0}.tag-head h1{margin:0;font-size:clamp(48px,7vw,104px);line-height:.9}
.fuente{display:flex;align-items:center;gap:16px}
.fuente p{margin:0;flex:1;min-width:0}
.f-av{flex-shrink:0;width:52px;height:52px;display:flex;align-items:center;justify-content:center}
.f-av img{width:100%;height:100%;object-fit:contain}
.m-id{display:flex;justify-content:center;padding:4px 0 10px;border-bottom:1px dashed #CFC8B8}
.m-logo{display:block;max-width:100%;max-height:64px;width:auto;height:auto;object-fit:contain;margin:0 auto}
.m-id.multi{flex-wrap:wrap;align-items:center;gap:14px 22px}
.m-id.multi a{flex:0 1 auto}
.m-id.multi .m-logo{max-height:38px;max-width:150px}
.f-avs{flex:0 1 auto;min-width:0;max-width:60%;overflow:hidden}
.serie{padding:8px 0 48px}
.serie>.caps{display:block;border-top:2px solid var(--ink);padding-top:12px}
.prev-row{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px;align-items:center}
.prev-row a{border:2px solid var(--ink);padding:8px 12px;font-size:14px;font-weight:700;min-height:40px;display:inline-flex;align-items:center}
.prev-row a:hover{background:var(--ink);color:var(--paper)}
.prev-row a.cur{background:var(--accent);border-color:var(--accent);color:#fff}
.share{display:flex;gap:10px}
.share a,.share button{width:48px;height:48px;min-height:48px;padding:0;display:inline-flex;align-items:center;justify-content:center;background:var(--ink);color:var(--paper);border:2px solid var(--ink);cursor:pointer;position:relative;transition:background .15s,border-color .15s}
.share a:hover,.share button:hover,.share a:focus-visible,.share button:focus-visible{background:var(--accent);border-color:var(--accent);color:#fff}
.share .ok{display:none;position:absolute;inset:0;align-items:center;justify-content:center}
.share button.done svg:first-child{visibility:hidden}.share button.done .ok{display:flex}
.share button.done{background:var(--accent);border-color:var(--accent);color:#fff}
.prev-row.y{display:grid;grid-template-columns:76px minmax(0,1fr);align-items:start}
.prev-row .ls{display:flex;flex-wrap:wrap;gap:8px}
.prev-row .yr{line-height:40px;font-family:'Fraunces',serif;font-style:italic;font-weight:900;font-size:22px;color:var(--accent);padding:0 6px 0 2px;min-width:64px}
.v-x .prev-row.y{display:grid;grid-template-columns:76px minmax(0,1fr);align-items:start}
.prev-row .ls{display:flex;flex-wrap:wrap;gap:8px}
.prev-row .yr{line-height:40px;color:var(--ink)}
.temas a svg{width:20px;height:20px;overflow:visible;margin-right:6px}
.srch{position:relative}
.srch .ac{position:absolute;top:calc(100% + 6px);left:0;width:max(100%,320px);background:#fff;border:2px solid var(--ink);box-shadow:6px 6px 0 var(--accent);z-index:80;text-transform:none;letter-spacing:0}
.srch .ac a{display:flex;align-items:center;gap:10px;padding:8px 12px;min-height:44px;font-weight:600;font-size:15px;color:var(--ink)}
.srch .ac a.on,.srch .ac a:hover{background:var(--yellow)}
.srch .ac img,.srch .ac .ini{width:26px;height:26px;object-fit:contain;flex-shrink:0}
.srch .ac .ini{display:grid;place-items:center;background:var(--paper);font-family:'Fraunces',serif;font-style:italic;font-weight:900}
.srch .ac .ini.a{border-radius:50%}
.srch .ac .nm{font-family:'Fraunces',serif;font-style:italic;font-weight:700;font-size:17px}
.srch .ac small{margin-left:auto;font-size:10px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;color:var(--muted)}
.srch .ac .todo{border-top:2px solid var(--ink);font-size:13px;font-weight:800}
.temas a.esp{background:var(--ink);color:var(--paper)}.temas a.esp:hover{background:var(--accent)}
@media (max-width:860px){.mm-it{grid-template-columns:1fr}}
"""

JS = r"""
(function(){
// iconos: los del código mandan sobre los que lleve pegados el tema (así un icono nuevo no obliga a volver a pegarlo)
(function(){/* menú de la cabecera para temas pegados antes del 1-11-2026: fuera «Infografía», «Temas» detrás de «Medios» */
 [].forEach.call(document.querySelectorAll('a[href="/buscador#k=info"]'),function(a){var n=a.parentNode;if(!n||!n.matches('nav'))return;var m=n.querySelector('a[href="/medios"]');a.remove();
  if(m&&!n.querySelector('a[href="/#temas"]')){var t=document.createElement('a');t.href='/#temas';t.textContent='Temas';m.after(t);}});})();
(function(){var d=document.createElement('div');d.innerHTML=__SYMS__;var sv=d.querySelector('svg');if(!sv)return;[].forEach.call(sv.querySelectorAll('symbol'),function(x){var o=document.getElementById(x.id);if(o)o.remove();});(document.body||document.documentElement).insertBefore(sv,(document.body||document.documentElement).firstChild);})();
(function(){var B=(window.INC_BASE||'https://cdn.jsdelivr.net/gh/inconsolataweb/inconsolata-datos@main/')+'assets/marca/';if(!document.querySelector('link[href*="assets/marca/"]')){[].forEach.call(document.querySelectorAll('link[rel~="icon"],link[rel="apple-touch-icon"]'),function(l){l.remove();});document.head.insertAdjacentHTML('beforeend','<link rel="icon" href="'+B+'favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="'+B+'favicon-32.png"><link rel="apple-touch-icon" href="'+B+'apple-touch-icon.png">');}})();
(function(){if(!document.querySelector('link[href*="Instrument+Sans"]'))document.head.insertAdjacentHTML('beforeend','<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:ital,wdth,wght@0,75..100,400..700;1,75..100,400..700&display=swap">');})();
(function(){var y=document.getElementById('y-now');if(y)y.textContent=new Date().getFullYear();})();
var CDN=(window.INC_BASE||'https://cdn.jsdelivr.net/gh/inconsolataweb/inconsolata-datos@main/')+'datos/';
var LANZAMIENTO='2026-11-01';
var TN=__TN__, TS=__TS__, SECN={a:'Actualidad Económica',m:'mucho más',x:'EXTRA!',d:'detallitos',b:'metablog',o:'offtopic',w:'especial web'};
var MESES=['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
// la cortina de carga (tema.css) se retira cuando la vista ya está montada
function monta(){var h=document.documentElement;if(h.classList.contains('montado'))return;requestAnimationFrame(function(){h.classList.add('montado');});}
// datos: fijados al commit (jsDelivr @commit no cambia nunca), así se pueden guardar en el navegador entre visitas sin quedarse viejos;
// los que el arranque ya pidió en paralelo (INC_PRE) se aprovechan
// reserva de la CDN: si jsDelivr falla o tarda más de 4 s con un archivo de datos, se pide también a GitHub y vale el primero que llegue
var RAW='https://raw.githubusercontent.com/inconsolataweb/inconsolata-datos/'+(((window.INC_BASE||'').split('@')[1]||'main/').replace(/\/$/,''))+'/datos/';
function pide(u){return fetch(u).then(function(r){if(!r.ok)throw new Error(u+' '+r.status);return r.json();});}
function lento(p,f){return new Promise(function(ok,ko){var fin=0,vivos=1,dos=0,t,
  bien=function(j){if(!fin){fin=1;clearTimeout(t);ok(j);}},mal=function(e){vivos--;if(fin)return;if(!dos)otra();else if(!vivos)ko(e);},
  otra=function(){if(dos||fin)return;dos=1;vivos++;clearTimeout(t);pide(RAW+f+'.json').then(bien,mal);};
  t=setTimeout(otra,4000);p.then(bien,mal);});}
function trae(f){return lento(pide(CDN+f+'.json'),f);}
function get(f){var v=((window.INC_BASE||'').split('@')[1]||'').replace(/\/$/,''),fijo=/^[0-9a-f]{7,40}$/.test(v)&&f.indexOf('/')<0;
 if(fijo){try{if(localStorage.getItem('inc-dv:'+f)===v){var lc=JSON.parse(localStorage.getItem('inc-d:'+f)||'null');if(lc)return Promise.resolve(lc);}
  var sc=JSON.parse(sessionStorage.getItem('inc-s:'+f)||'null');if(sc&&sc.v===v)return Promise.resolve(sc.d);}catch(e){}}
 var pre=window.INC_PRE&&INC_PRE[f],red=function(){return trae(f);};
 if(fijo||pre)return (pre?lento(pre,f):red()).then(function(j){
  if(fijo){var s=JSON.stringify(j),ok=false;if(s.length<1.5e6){try{localStorage.setItem('inc-d:'+f,s);localStorage.setItem('inc-dv:'+f,v);ok=true;}catch(e){try{localStorage.removeItem('inc-d:'+f);localStorage.removeItem('inc-dv:'+f);}catch(x){}}}
   if(!ok){try{sessionStorage.setItem('inc-s:'+f,JSON.stringify({v:v,d:j}));}catch(e){}}}
  return j;});
 return getS(f);}
function getS(f){var k='inc-'+f;try{var c=JSON.parse(sessionStorage.getItem(k)||'null');if(c)return Promise.resolve(c);}catch(e){}
 return trae(f).then(function(j){try{sessionStorage.setItem(k,JSON.stringify(j));}catch(e){}return j;});}
function fecha(d){return +d.slice(8,10)+' de '+MESES[+d.slice(5,7)-1]+' de '+d.slice(0,4);}
// fechas de los trabajos citadas en un texto («del 1 de noviembre», «del 30 de agosto; 6 y 13 de septiembre de 2026»), ordenadas;
// sin año se entiende el del post (o el anterior si quedaría muy por delante de la publicación)
function fechasTr(t,d){var fp=new Date(d+'T12:00:00'),o={},re=/((?:\d{1,2}\s*(?:,|y|e)\s*)*\d{1,2})\s+de\s+(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre)(?:\s+(?:de|del)\s+(\d{4}))?/gi,m;
 // «7, 14, 21 y 28 de junio»: los días sueltos se apoyan en el mes que viene después
 while((m=re.exec(t||''))){var mes=MESES.indexOf(m[2].toLowerCase().replace('setiembre','septiembre'));
  (m[1].match(/\d{1,2}/g)||[]).forEach(function(dd){var y=m[3]?+m[3]:fp.getFullYear(),f=new Date(y,mes,+dd,12);
   if(!m[3]&&(f-fp)/864e5>20)f=new Date(y-1,mes,+dd,12);if((f-fp)/864e5>20||(fp-f)/864e5>3660)return;
   o[f.getFullYear()+'-'+('0'+(f.getMonth()+1)).slice(-2)+'-'+('0'+f.getDate()).slice(-2)]=1;});}
 return Object.keys(o).sort();}
// periodos de publicaciones mensuales o trimestrales: «de octubre a diciembre de 2026», «octubre-diciembre 2026», «octubre de 2026»
function mesesTr(t){var M='(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre)',m;
 if((m=(t||'').match(new RegExp('(?:^|[^\\d\\s]\\s*|\\s)(?:de\\s+)?'+M+'\\s*(?:a|al|y|[-–—/])\\s*'+M+'\\s+(?:de\\s+|del\\s+)?(\\d{4})','i'))))
  return m[1].toLowerCase().replace('setiembre','septiembre')+'–'+m[2].toLowerCase().replace('setiembre','septiembre')+' de '+m[3];
 // un solo mes sin día («octubre de 2026», «octubre 2026»), para las revistas mensuales; no vale si lleva un día delante
 var re=new RegExp('(\\d{1,2}\\s*(?:de\\s+)?)?\\b'+M+'\\s+(?:de\\s+|del\\s+)?(\\d{4})','gi');
 while((m=re.exec(t||''))){if(!m[1])return m[2].toLowerCase().replace('setiembre','septiembre')+' de '+m[3];}
 return '';}
function fechaRango(L){if(!L.length)return '';if(L.length===1)return fecha(L[0]);var a=L[0],b=L[L.length-1];
 if(a.slice(0,7)===b.slice(0,7))return (+a.slice(8,10))+'–'+fecha(b);
 return (a.slice(0,4)===b.slice(0,4)?(+a.slice(8,10))+' de '+MESES[+a.slice(5,7)-1]:fecha(a))+' – '+fecha(b);}
function ico(k,cls){return '<svg class="'+(cls||'')+'" viewBox="0 0 64 64" role="img" aria-label="'+esc(TN[k])+'" style="overflow:visible"><title>'+esc(TN[k])+'</title><use href="#i-'+k+'" class="k"/><use href="#i-'+k+'" class="m" x="3" y="2.5"/></svg>';}
var TIT={},AJ={};
__VJS__
__PJS__
__PAGJS__
// en el blog de pruebas los posts son reblogueos: usamos el id del post original
function rid(el){var m=(el.dataset.root||'').match(/\/post\/(\d+)/);return m?m[1]:el.dataset.id;}
function unwrap(b){var p=b.firstElementChild,q=p&&p.nextElementSibling;if(p&&q&&p.tagName==='P'&&q.tagName==='BLOCKQUOTE'&&(p.querySelector('a.tumblr_blog')||/:\s*$/.test(p.textContent))){b.innerHTML=q.innerHTML;}}
// Tumblr da un nombre de archivo distinto a cada tamaño: hay que elegirlo del srcset, no cambiar el tamaño en la URL
function srcDe(i,t){var ss=(i.getAttribute('srcset')||'').split(',').map(function(x){var p=x.trim().split(/\s+/);return {u:p[0],w:parseInt(p[1])||0};}).filter(function(x){return x.u&&x.w;}).sort(function(a,b){return a.w-b.w;});
 if(!ss.length)return i.getAttribute('src');var ok=ss.filter(function(x){return x.w>=t;});return (ok[0]||ss[ss.length-1]).u;}
function fichaMedio(m){return '/medios#'+encodeURIComponent(m.slug||m.n);}
function fichaAutor(a){return '/autores#'+encodeURIComponent(a);}
// medios de una pieza en un antetítulo: avatares de todos y «N medios» si son más de 3, o sus nombres si son 3 o menos
function medsK(ms){ms=(ms||[]).filter(Boolean);if(!ms.length)return '';
 var av=ms.filter(function(m){return m.avw;}).map(function(m){return '<img class="k-av" src="'+esc(m.avw)+'" alt="" title="'+esc(m.n)+'" onerror="this.remove()">';}).join('');
 return (av?'<span class="k-avs">'+av+'</span>':'')+'» '+esc(ms.length>3?ms.length+' medios':ms.map(function(m){return m.n;}).join(', ').replace(/, ([^,]*)$/,' y $1'));}
function medsI(ix){var C=(typeof cat0!=='undefined'&&cat0)||window.CAT||{medios:[]};return medsK((ix||[]).map(function(i){return C.medios[i];}));}
// iconos propios de los especiales (catalogo.espi = {slug:[icono, texto]}): se montan como símbolos #e-slug
var ESPI={},ESPI_N={},EXTRA_SYM={'t-urna':'<g stroke="currentColor" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" fill="none"><path d="M22 30 V6 H42 V30"/><path d="M27 16 L31 21 L38 12"/><path d="M4 30 H60"/><path d="M8 30 V58 H56 V30"/><path d="M20 30 H44" stroke-width="7"/></g>'};
var ESPI_LBL={'t-urna':[50.5,15,40]};
function prepEspIcos(cat){if(!cat||!cat.espi||prepEspIcos.hecho)return;prepEspIcos.hecho=1;var h='';
 Object.keys(cat.espi).forEach(function(sl){var v=cat.espi[sl],id=symN(v[0]),b=document.getElementById(id),body=b?b.innerHTML:EXTRA_SYM[id];if(!body)return;
  var t=String(v[1]||'').trim(),L=ESPI_LBL[id],lab='',fs;
  if(t&&L){fs=Math.min(L[1],L[2]/Math.max(1,t.length)*1.75);lab='<text x="32" y="'+L[0]+'" text-anchor="middle" font-family="Archivo,sans-serif" font-weight="800" font-size="'+fs.toFixed(1)+'" fill="var(--lbl,currentColor)" stroke="none">'+esc(t)+'</text>';}
  else if(t){fs=Math.min(14,50/Math.max(1,t.length)*1.75);lab='<rect x="4" y="46" width="56" height="17" rx="2" fill="var(--lbl,currentColor)" stroke="none"/><text x="32" y="59" text-anchor="middle" font-family="Archivo,sans-serif" font-weight="800" font-size="'+fs.toFixed(1)+'" fill="#fff" stroke="none">'+esc(t)+'</text>';}
  h+='<symbol id="e-'+sl+'" viewBox="0 0 64 64" overflow="visible">'+body+lab+'</symbol>';ESPI[sl]='e-'+sl;ESPI_N[sl]=(cat.esp&&cat.esp[sl])||'';});
 if(h)document.body.insertAdjacentHTML('afterbegin','<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+h+'</svg>');}
function icoEsp(sl,cls,dos){var id=ESPI[sl];if(!id)return '';var n=esc(ESPI_N[sl]||'Especial');
 return '<svg class="'+(cls||'')+'" viewBox="0 0 64 64" role="img" aria-label="'+n+'" style="overflow:visible"><title>'+n+'</title><use href="#'+id+'" class="k"/>'+(dos===false?'':'<use href="#'+id+'" class="m" x="3" y="2.5"/>')+'</svg>';}
// icono de una pieza: el de su especial si lo tiene; si no, el de su tipo
function espSl(id){return (typeof META0!=='undefined'&&META0&&(META0[id]||[])[5])||'';}
// icono del especial solo si el post entero es del especial: en los recopilatorios (mucho más, EXTRA!) va pieza a pieza
function espSlI(id){var m=(typeof META0!=='undefined'&&META0&&META0[id])||[];return m[0]==='m'||m[0]==='x'?'':(m[5]||'');}
function icoP(id,k,cls){var e=icoEsp(espSlI(id),cls);return e||(k?ico(k,cls):'');}
function icoPz(z,cls){var e=typeof espDeEtq==='function'?espDeEtq(z[4]):'';return (e&&icoEsp(e,cls))||ico(z[1]||'info',cls);}
function esPortadilla(s,k,im,d){if((s!=='m'&&s!=='x')||!im.w||!im.h)return false;var r=im.w/im.h;
 return (r>=4.5&&im.w>=1200&&im.w<=1400)||(s==='m'&&k===0&&r>=4.5)||(s==='m'&&k===0&&r>=2.6&&r<=2.9&&d>='2013');}

// ------------------------------------------------------------------ posts con vídeo (desde el 29 de diciembre de 2026)
// el vídeo va arriba, protagonista: entero en pantalla sin hacer scroll, arranca solo (en silencio, como exigen los navegadores),
// no se repite y lleva controles discretos que aparecen al pasar el ratón
var VIDEO_DESDE='2026-12-29';
function videoDe(art,body,mt,id){
 var aj=(AJ[id]||{}).video,vd=aj||(mt&&mt[6])||null,ifr=null;
 var el=null;[].some.call(art.querySelectorAll('.body [data-npf], .vid'),function(x){if(x.classList.contains('vid')||/"type"\s*:\s*"video"/.test(x.getAttribute('data-npf')||'')){el=x;return true;}});
 var v=(el&&el.querySelector('video'))||body.querySelector('video');
 if(!el&&v)el=v.closest('figure')||v.closest('.vid')||(v.parentNode!==body&&v.parentNode.tagName==='P'?v.parentNode:v);
 var o={};
 if(el&&el.getAttribute('data-npf')){try{var j=JSON.parse(el.getAttribute('data-npf')),md=j.media||{};if(md.length!==undefined)md=md[0]||{};
  var ps=j.poster||[];if(!ps.length&&ps.url)ps=[ps];o={u:j.url||md.url||'',p:ps[0]&&ps[0].url||'',w:md.width||0,h:md.height||0};}catch(e){}}
 if(v){var sr=v.getAttribute('src')||(v.querySelector('source[src]')||{getAttribute:function(){return '';}}).getAttribute('src');
  o.u=o.u||sr;o.p=o.p||v.getAttribute('poster')||'';o.w=o.w||+(v.getAttribute('width')||0);o.h=o.h||+(v.getAttribute('height')||0);}
 if(el){o.w=o.w||+(el.getAttribute('data-orig-width')||0);o.h=o.h||+(el.getAttribute('data-orig-height')||0);if(!o.u)ifr=el.querySelector('iframe');}
 // lo puesto a mano en ajustes_posts.json manda; lo de los datos solo rellena lo que no esté en la página
 if(aj){o.u=aj.u||o.u;o.p=aj.p||o.p;o.w=aj.w||o.w;o.h=aj.h||o.h;}
 var vm=mt&&mt[6];if(vm){o.u=o.u||vm.u;o.p=o.p||vm.p;o.w=o.w||vm.w;o.h=o.h||vm.h;}
 if(!o.u&&!ifr)return null;
 o.el=el;o.ifr=ifr;return o;
}
function hms(t){t=Math.max(0,Math.floor(t||0));var m=Math.floor(t/60),s=t%60;return m+':'+('0'+s).slice(-2);}
function videoHero(art,o){
 document.body.classList.add('v-vid');
 var sec=document.createElement('section');sec.className='vhero';sec.setAttribute('aria-label','Vídeo');
 var r=o.w&&o.h?o.w/o.h:16/9;
 if(o.ifr&&!o.u){var f=o.ifr;f.removeAttribute('width');f.removeAttribute('height');sec.innerHTML='<div class="vh-box vh-ifr"></div>';sec.firstChild.appendChild(f);if(o.el&&!o.el.querySelector('iframe,video'))o.el.remove();}
 else sec.innerHTML='<div class="vh-box" tabindex="-1">'+
  '<video class="vh-v" playsinline muted preload="auto"'+(o.p?' poster="'+esc(o.p)+'"':'')+' src="'+esc(o.u)+'"></video>'+
  '<button type="button" class="vh-snd" aria-label="Activar el sonido"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z" fill="currentColor"/><path d="M17 9l5 6M22 9l-5 6" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" fill="none"/></svg><span>Activar sonido</span></button>'+
  '<button type="button" class="vh-big" aria-label="Reproducir el vídeo" hidden><svg viewBox="0 0 64 64" aria-hidden="true"><path d="M24 16 L50 32 L24 48 Z" fill="currentColor"/></svg><span class="vh-big-t">Reproducir</span></button>'+
  '<div class="vh-ctl">'+
   '<button type="button" class="vh-pp" aria-label="Pausar"><svg viewBox="0 0 24 24" aria-hidden="true"><path class="i-pa" d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/><path class="i-pl" d="M8 5l11 7-11 7z" fill="currentColor"/></svg></button>'+
   '<span class="vh-t" aria-live="off">0:00</span>'+
   '<div class="vh-bar" role="slider" tabindex="0" aria-label="Posición del vídeo" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><i class="vh-buf"></i><i class="vh-prog"></i></div>'+
   '<span class="vh-d">0:00</span>'+
   '<button type="button" class="vh-mu" aria-label="Activar el sonido"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z" fill="currentColor"/><path class="i-on" d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" stroke="currentColor" stroke-width="2" stroke-linecap="round" fill="none"/><path class="i-off" d="M17 9l5 6M22 9l-5 6" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" fill="none"/></svg></button>'+
   '<button type="button" class="vh-fs" aria-label="Pantalla completa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" stroke="currentColor" stroke-width="2.2" fill="none"/></svg></button>'+
  '</div></div>';
 var tit=art.querySelector('.title');tit.after(sec);
 var box=sec.querySelector('.vh-box');box.style.setProperty('--r',r);
 // tamaño: lo más grande posible sin salirse de la pantalla (lo que queda debajo de la cabecera y el título)
 function mide(){var w=sec.clientWidth,top=sec.getBoundingClientRect().top+scrollY,alto=Math.max(240,innerHeight-top-24);
  var ww=Math.min(w,alto*r);box.style.width=Math.round(ww)+'px';box.style.height=Math.round(ww/r)+'px';}
 mide();var mt0;addEventListener('resize',function(){clearTimeout(mt0);mt0=setTimeout(mide,120);});
 if(!o.u)return;
 var v=box.querySelector('video'),q=function(c){return box.querySelector(c);},usuario=false,visto=false;
 v.addEventListener('loadedmetadata',function(){if(v.videoWidth&&v.videoHeight){var r2=v.videoWidth/v.videoHeight;if(Math.abs(r2-r)>.01){r=r2;box.style.setProperty('--r',r);mide();}}q('.vh-d').textContent=hms(v.duration);});
 var estado=function(){var pa=v.paused||v.ended;box.classList.toggle('pausado',pa);box.classList.toggle('mudo',v.muted);
  q('.vh-pp').setAttribute('aria-label',pa?'Reproducir':'Pausar');q('.vh-mu').setAttribute('aria-label',v.muted?'Activar el sonido':'Silenciar');
  var big=q('.vh-big');big.hidden=!pa;q('.vh-big-t').textContent=v.ended?'Volver a ver':'Reproducir';big.setAttribute('aria-label',v.ended?'Volver a ver el vídeo':'Reproducir el vídeo');
  q('.vh-snd').hidden=!v.muted||!visto||v.ended;};
 ['play','pause','ended','volumechange','playing'].forEach(function(e){v.addEventListener(e,estado);});
 v.addEventListener('playing',function(){visto=true;estado();});
 v.addEventListener('timeupdate',function(){var p=v.duration?v.currentTime/v.duration*100:0;q('.vh-prog').style.width=p+'%';q('.vh-t').textContent=hms(v.currentTime);q('.vh-bar').setAttribute('aria-valuenow',Math.round(p));q('.vh-bar').setAttribute('aria-valuetext',hms(v.currentTime)+' de '+hms(v.duration));});
 v.addEventListener('progress',function(){try{if(v.buffered.length&&v.duration)q('.vh-buf').style.width=(v.buffered.end(v.buffered.length-1)/v.duration*100)+'%';}catch(e){}});
 var play=function(){var pr=v.play();if(pr&&pr.catch)pr.catch(function(){estado();});};
 var alterna=function(){usuario=true;if(v.paused||v.ended)play();else v.pause();};
 q('.vh-pp').addEventListener('click',alterna);q('.vh-big').addEventListener('click',alterna);
 v.addEventListener('click',function(){if(matchMedia('(hover: none)').matches&&!box.classList.contains('ver')){muestra();return;}alterna();});
 var sonido=function(){v.muted=!v.muted;if(!v.muted){v.volume=1;if(v.paused&&!v.ended)play();}estado();};
 q('.vh-snd').addEventListener('click',sonido);q('.vh-mu').addEventListener('click',sonido);
 q('.vh-fs').addEventListener('click',function(){var fs=document.fullscreenElement||document.webkitFullscreenElement;
  if(fs){(document.exitFullscreen||document.webkitExitFullscreen).call(document);return;}
  if(box.requestFullscreen)box.requestFullscreen();else if(box.webkitRequestFullscreen)box.webkitRequestFullscreen();else if(v.webkitEnterFullscreen)v.webkitEnterFullscreen();});
 var bar=q('.vh-bar'),salta=function(x){var b=bar.getBoundingClientRect();if(v.duration)v.currentTime=Math.min(1,Math.max(0,(x-b.left)/b.width))*v.duration;};
 bar.addEventListener('pointerdown',function(e){bar.setPointerCapture(e.pointerId);salta(e.clientX);var mv=function(ev){salta(ev.clientX);},up=function(){bar.removeEventListener('pointermove',mv);bar.removeEventListener('pointerup',up);};bar.addEventListener('pointermove',mv);bar.addEventListener('pointerup',up);});
 bar.addEventListener('keydown',function(e){if(!v.duration)return;var d=e.key==='ArrowRight'?5:e.key==='ArrowLeft'?-5:0;if(d){v.currentTime=Math.max(0,Math.min(v.duration,v.currentTime+d));e.preventDefault();}});
 // controles: aparecen al mover el ratón o tocar y se esconden a los 2,5 s (en pausa se quedan a la vista)
 var tt,muestra=function(){box.classList.add('ver');clearTimeout(tt);tt=setTimeout(function(){box.classList.remove('ver');},2500);};
 box.addEventListener('pointermove',muestra);box.addEventListener('touchstart',muestra,{passive:true});box.addEventListener('focusin',muestra);
 box.addEventListener('keydown',function(e){if(e.target===bar)return;if(e.key===' '||e.key==='k'){if(e.target.tagName!=='BUTTON'){e.preventDefault();alterna();}}else if(e.key==='m')sonido();});
 // fuera de la pantalla se pausa; al volver sigue, salvo que lo haya parado el lector o ya haya terminado
 var fuera=false;
 if('IntersectionObserver' in window)new IntersectionObserver(function(es){es.forEach(function(e){
  if(e.intersectionRatio<.35){if(!v.paused){fuera=true;v.pause();}}else if(fuera&&!v.ended){fuera=false;play();}});},{threshold:[0,.35]}).observe(box);
 v.addEventListener('pause',function(){if(!fuera)usuario=true;});
 // arranca solo, salvo que el lector haya pedido menos movimiento
 if(!matchMedia('(prefers-reduced-motion: reduce)').matches){v.autoplay=true;play();}
 estado();
}
// ------------------------------------------------------------------ página de post
// ajustes del panel de portada: frases subrayadas y pies de foto añadidos sin tocar Tumblr
function ajustes(body,aj,s){if(!aj)return;
 (aj.subrayados||[]).forEach(function(f){f=String(f||'').replace(/\s+/g,' ').trim();if(!f)return;
  var w=document.createTreeWalker(body,NodeFilter.SHOW_TEXT),x;while((x=w.nextNode())){var v=x.nodeValue.replace(/ /g,' '),i=v.indexOf(f);
   if(i>=0&&!x.parentNode.closest('mark,a,.fuente')){var r=x.splitText(i);r.splitText(f.length);var m=document.createElement('mark');m.className='subr';r.parentNode.replaceChild(m,r);m.appendChild(r);break;}}});
}
function post(art,meta,cat,medido){
 var id=rid(art), d=art.dataset.date, mt=meta[id];
 // especial web con página propia en la web (/eps50, /bienvenida…): el post lleva directamente a ella (fichas, archivo, buscador…)
 var ajE=(AJ[id]||{}).enlace||'';if(mt&&mt[0]==='w'&&/^(https?:\/\/(www\.)?inconsolata\.com)?\/[a-z0-9-]+\/?(#[a-z0-9-]+)?$/.test(ajE)&&!/[?&]ver=post/.test(location.search)){location.replace(ajE.replace(/^https?:\/\/(www\.)?inconsolata\.com/,''));return;}
 // post recién publicado que aún no está en los datos (se actualizan cada hora): la sección sale de sus etiquetas
 if(!mt){var tg0=(art.dataset.tags||'').toLowerCase().split('|');var has=function(r){return tg0.some(function(t){return r.test(t);});};
  mt=[has(/^especial ?web$/)?'w':has(/^mucho ?m[aá]s$/)?'m':has(/^extra!?$/)?'x':has(/^detallitos$/)?'d':has(/^metablog$/)?'b':has(/^offtopic$/)?'o':'',[],[],[],[]];}
 var s=mt[0], tipos=mt[1], meds=mt[2].map(function(i){return cat.medios[i];}), auts=mt[3].map(function(i){return cat.autores[i];}), tems=mt[4];
 var esp=mt[5]&&cat.esp&&cat.esp[mt[5]]?{slug:mt[5],n:cat.esp[mt[5]]}:null;
 var body=art.querySelector('.body'), raw=art.querySelector('.post-raw'); unwrap(body);
 var VID=(d>=VIDEO_DESDE&&s!=='m'&&s!=='x'&&!medido)?videoDe(art,body,mt,id):null;if(VID&&VID.el&&!VID.ifr)VID.el.remove();
 if(VID)document.body.classList.add('v-vid');
 // imágenes: fotos «antiguas» de Tumblr + figuras del cuerpo (formato nuevo)
 var ims=[];
 [].forEach.call(raw.querySelectorAll('img[data-hr]'),function(i){ims.push({src:i.dataset.hr,w:+i.dataset.w||0,h:+i.dataset.h||0,cap:''});});
 [].forEach.call(body.querySelectorAll('figure img, img'),function(i){
  if(i.closest('blockquote'))return;
  var w=+(i.getAttribute('data-orig-width')||i.closest('figure')&&i.closest('figure').getAttribute('data-orig-width')||0),
      h=+(i.getAttribute('data-orig-height')||i.closest('figure')&&i.closest('figure').getAttribute('data-orig-height')||0);
  // en la página que genera Tumblr, las medidas van en el enlace que envuelve la foto (data-big-photo-width/height)
  var an=i.closest('[data-big-photo-width]');if(an){w=w||+(an.getAttribute('data-big-photo-width')||0);h=h||+(an.getAttribute('data-big-photo-height')||0);}
  w=w||+(i.getAttribute('data-mw')||0);h=h||+(i.getAttribute('data-mh')||0);
  ims.push({src:srcDe(i,99999),w:w,h:h,el:i});
 });
 // sin medidas (p. ej. en reblogueos) no se puede saber cuál es la portadilla: se miden con una versión pequeñita y se vuelve a empezar
 if(!medido&&(s==='m'||s==='x')){var falta=ims.filter(function(im){return im.el&&(!im.w||!im.h);});
  if(falta.length){Promise.all(falta.map(function(im){return new Promise(function(res){var x=new Image(),ok=false;
    x.onload=function(){if(x.naturalWidth){var mx=Math.max.apply(null,(im.el.getAttribute('srcset')||'').split(',').map(function(q){return parseInt(q.trim().split(/\s+/)[1])||0;}).filter(function(v){return v>0;}).concat([x.naturalWidth]));im.el.setAttribute('data-mw',mx);im.el.setAttribute('data-mh',Math.round(mx*x.naturalHeight/x.naturalWidth));}res();};
    x.onerror=res;setTimeout(res,5000);x.setAttribute('s'+'rc',srcDe(im.el,100));});})).then(function(){post(art,meta,cat,true);});return;}}
 ims=ims.filter(function(im,k){return !esPortadilla(s,k,im,d);});
 // título: el de Tumblr, o el primer H1 del cuerpo, o la primera frase
 var h1=art.querySelector('.title h1'), t=TIT[id]||h1.textContent.trim();
 var bh=body.querySelector('h1'); if(!t&&bh){t=bh.textContent.trim();}
 if(s==='m'){var mm=(t+' '+body.textContent).replace(/&nbsp;/g,' ').match(/semana\s+([IVXLCDM]+)(?![A-Za-zÁÉÍÓÚáéíóúÑñ])/);t='mucho más » semana '+(mm?mm[1].toUpperCase():'');}
 if(!t){var tx=body.textContent.replace(/^[\s⩔]+/,'').trim(),f=tx.match(/^(.{20,140}?[.!?:])(\s|$)/);t=f?f[1]:tx.slice(0,110).replace(/\s\S*$/,'…');h1.classList.add('auto');}
 tems=tems.filter(function(i){var q=cat.temas[i];return q&&(!q.x||(q.x==='sub'&&q.e));});
 var tm=tems.length?'<div class="temas"><span class="caps">Temas »</span>'+tems.map(function(i){var q=cat.temas[i];return '<a href="'+(q.x==='sub'?'/especiales#'+q.e:'/buscador#h='+i)+'"'+(q.x==='sub'?' class="esp"':'')+'><svg viewBox="0 0 64 64" aria-hidden="true"><use href="#'+(q.x==='sub'&&ESPI[q.e]||TS[i])+'"/></svg>'+esc(q.n)+'</a>';}).join('')+'</div>':'';
 if(d>='2026-10-01')subraya(body);
 ajustes(body,AJ[id],s);
 if(s==='m'||s==='x'||s==='b'||(s==='o'&&body.textContent.length>1500)){
  var o={art:art,body:body,ims:ims,d:d,id:id,cat:cat,tipos:tipos,s:s,t:t,tm:tm};
  var lbv=s==='m'?vMM(o):s==='x'?vX(o):vB(o); if(lbv.length&&window.initLB)initLB(lbv); return;
 }
 if(h1.classList.contains('auto'))h1.textContent=t; else h1.innerHTML=destaca(t); document.title=quita(t)+' · inconsolata»';
 if(VID)videoHero(art,VID);
 var bico=icoEsp(mt[0]==='m'||mt[0]==='x'?'':mt[5],'big-ico')||(tipos[0]?ico(tipos[0],'big-ico'):'');if(bico)art.querySelector('.title').insertAdjacentHTML('beforeend',bico);
 // migas
 var cr='<a href="/">inconsolata</a><i>»</i>'+(s&&s!=='m'&&s!=='x'?'<a href="/tagged/'+(s==='a'?'aeco':encodeURIComponent(SECN[s]))+'">'+SECN[s]+'</a>':tipos[0]?'<a href="/buscador#k='+tipos[0]+'">'+esc(TN[tipos[0]])+'</a>':'<span>post</span>');
 if(esp)cr+='<i>»</i><a class="k-esp" href="/especiales#'+esc(esp.slug)+'">'+esc(esp.n)+'</a>';
 if(meds.length>3)cr+='<i>»</i><span>'+meds.length+' medios</span>';
 else if(meds.length)cr+='<i>»</i>'+meds.map(function(m){return '<a href="'+fichaMedio(m)+'">'+esc(m.n)+'</a>';}).join(', ').replace(/, (<a [^>]*>[^<]*<\/a>)$/,' y $1');
 if(VID)cr='<span>Vídeo</span>'+(esp?'<i>»</i><a class="k-esp" href="/especiales#'+esc(esp.slug)+'">'+esc(esp.n)+'</a>':'')+(meds.length>3?'<i>»</i><span>'+meds.length+' medios</span>':meds.length?'<i>»</i>'+meds.map(function(m){return '<a href="'+fichaMedio(m)+'">'+esc(m.n)+'</a>';}).join(', ').replace(/, (<a [^>]*>[^<]*<\/a>)$/,' y $1'):'');
 art.querySelector('.crumbs').innerHTML=cr;
 if(d<LANZAMIENTO)art.querySelector('.legacy').hidden=false;
 // cuerpo: fuera el «⩔» inicial, letra capitular, línea de fuente como bloque negro, fuera la caja de apoyo antigua
 [].forEach.call(body.querySelectorAll('blockquote'),function(b){if(/buymeacoffee|aportación/i.test(b.textContent+b.innerHTML))b.remove();});
 [].forEach.call(body.querySelectorAll('p'),function(p){
  var b=p.querySelector('b,strong');
  if(b&&b.textContent.trim()==='⩔'){var sp=b.closest('span')||b;var br=sp.nextElementSibling;sp.remove();if(br&&br.tagName==='BR')br.remove();}
 });
 var sr=(s==='m'||s==='x'||s==='b')?null:serieDe(body,id);
 // línea de fuente → bloque negro. Formato actual: «» Medio, del …»; formato antiguo: «Medio, del …» sin el símbolo
 // avatares de todos los medios citados (si no caben, van pasando)
 function avsDe(){return meds.map(function(m){return '<a class="f-av'+(m.avw?'':' f-av-l')+'" href="'+fichaMedio(m)+'" title="'+esc(m.n)+'" aria-label="Ficha de '+esc(m.n)+'">'+(m.avw?'<img src="'+m.avw+'" alt="">':esc(m.n.charAt(0)))+'</a>';}).join('');}
 // quita el «»» (y el guion de las listas antiguas) del principio, esté dentro de las etiquetas que esté
 function limpia(p){var c=p.cloneNode(true),w=document.createTreeWalker(c,NodeFilter.SHOW_TEXT),x;
  while((x=w.nextNode())){var v=x.nodeValue.replace(/^[\s\xa0]+/,'');if(!v){x.nodeValue='';continue;}x.nodeValue=v.replace(/^[»\-–]\s*/,'').replace(/^[\s\xa0]+/,'');if(x.nodeValue)break;}
  var h=c.innerHTML;for(var k=0;k<4;k++)h=h.replace(/^\s*<(b|strong|span|i|em)[^>]*>\s*<\/\1>\s*/,'');return h.replace(/^\s*(<br\s*\/?>\s*)+/,'');}
 function hazFuente(p){var dv=document.createElement('div');dv.className='fuente';var av=avsDe(),larga=p.textContent.replace(/\s+/g,' ').length>150||meds.length>3;
  dv.innerHTML=(larga?'<p class="f-res"><i>»</i> Autores y medios</p>':'')+'<p class="f-tx"><i>»</i> '+limpia(p)+'</p>'+(av?'<div class="f-avs"><div class="f-track">'+av+'</div></div>':'')+(larga?'<button type="button" class="f-mas" aria-expanded="false" aria-label="Ver autores y medios"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true"><path d="M5 9l7 7 7-7"/></svg></button>':'');
  if(larga){dv.classList.add('plegable');dv.querySelector('.f-mas').addEventListener('click',function(){var ab=dv.classList.toggle('abierta');this.setAttribute('aria-expanded',ab?'true':'false');rueda(dv);});}
  p.replaceWith(dv);if(av)setTimeout(function(){rueda(dv);},0);}
 // si los avatares no caben en su hueco, pasan en bucle (se para al pasar el ratón; nada si se pide menos movimiento)
 function rueda(dv){var box=dv.querySelector('.f-avs'),tr=box&&box.querySelector('.f-track');if(!tr)return;
  var dup=tr.querySelector('.f-dup');if(dup)dup.remove();tr.classList.remove('gira');tr.style.removeProperty('--dur');
  if(dv.classList.contains('abierta')||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  if(tr.scrollWidth<=box.clientWidth+2)return;
  var w=tr.scrollWidth,c=document.createElement('span');c.className='f-dup';c.setAttribute('aria-hidden','true');c.innerHTML=tr.innerHTML;
  [].forEach.call(c.querySelectorAll('a'),function(a){a.tabIndex=-1;});tr.appendChild(c);tr.style.setProperty('--dur',Math.max(8,w/40)+'s');tr.classList.add('gira');}
 var ruedaT;addEventListener('resize',function(){clearTimeout(ruedaT);ruedaT=setTimeout(function(){[].forEach.call(document.querySelectorAll('.fuente'),rueda);},200);});
 // Actualidad Económica: la lista «[n] Tema | Autor: …» da el tema de cada informe y no se muestra
 var AET={};if(s==='a'){var aeL=function(t,x){var re=/\[(\d+)\]\s*([^\[]*)/g,m;t=t.replace(/\xa0/g,' ');while((m=re.exec(t))){var F=m[2].split('|'),au='';F.slice(1).forEach(function(f){var q=f.match(/^\s*Autor(?:a|es|as)?\s*:\s*(.*)$/i);if(q)au=q[1].trim();});AET[+m[1]]={t:F[0].trim().replace(/[.;,\s]+$/,''),au:au};}
   var pr=x.previousElementSibling;if(pr&&pr.tagName==='P'&&!/^\s*\[\d+\]/.test(pr.textContent)&&/:\s*$/.test(pr.textContent.trim())&&pr.textContent.trim().length<140)pr.remove();x.remove();};
  [].forEach.call(body.querySelectorAll('ul,ol'),function(l){var li=[].filter.call(l.children,function(x){return x.tagName==='LI';});
   if(li.length&&li.every(function(x){return /^\s*\[\d+\]/.test(x.textContent);}))aeL(li.map(function(x){return x.textContent;}).join(' '),l);});
  [].forEach.call(body.querySelectorAll('p'),function(p){if(/^\s*\[\d+\]/.test(p.textContent))aeL(p.textContent,p);});}
 // lista de trabajos («Medio, del 1 de noviembre | Autor: …» o «tipo | Autores: … | Medio»): son datos para el cuadro negro, no texto del post.
 // Se quitan también la frase que la presenta («Hemos destacado los siguientes trabajos:») y la línea final «» Todos los trabajos…», que pasa al cuadro.
 [].forEach.call(body.querySelectorAll('ul,ol'),function(l){var li=[].filter.call(l.children,function(x){return x.tagName==='LI';});
  var pr=l.previousElementSibling,intro=pr&&pr.tagName==='P'&&/:\s*$/.test(pr.textContent.trim())&&pr.textContent.trim().length<140&&/trabajos|piezas|destacad|seleccion/i.test(pr.textContent);
  if(!li.length||!li.every(function(x){return x.querySelector('b,strong')&&(/,\s*del?\s+\d{1,2}/.test(x.textContent)||x.textContent.indexOf('|')>=0);}))return;
  if(pr&&pr.tagName==='P'&&/:\s*$/.test(pr.textContent.trim())&&pr.textContent.trim().length<140)pr.remove();
  var it=li.map(function(x){var F=x.innerHTML.split('|'),md='',au='',fe='';
   F.forEach(function(f){var t=f.replace(/<[^>]+>/g,'').trim();if(/<(b|strong)\b/i.test(f)){md=f.trim().replace(/[\s,]+$/,'');}else if(/^Autor(a|es|as)?\s*:/i.test(t)){au=t.replace(/^[^:]*:\s*/,'');}else if(/\bdel?\s+\d{1,2}\s+de\s/i.test(t))fe=t;});
   return md+(fe&&md.indexOf(fe)<0?', '+esc(fe):'')+(au?' <span class="f-au">('+esc(au)+')</span>':'');});
  var nx=l.nextElementSibling,cola='';if(nx&&nx.tagName==='P'&&/^[\s\xa0]*»/.test(nx.textContent)&&!nx.querySelector('b,strong')){cola=nx.innerHTML.replace(/^[\s\xa0]*(»|&raquo;)\s*/,'');nx.remove();}
  var p=document.createElement('p');p.innerHTML='» '+it.join('; ')+(cola?'. '+cola:'');
  l.replaceWith(p);hazFuente(p);});
 // la misma línea de datos en un párrafo suelto («infografía | tema | Autor: …»): tampoco es texto del post; lo que dice ya está en la ficha
 // (también varias seguidas en un párrafo con saltos de línea, y sin «Autor:»: «gráfico | motor y ciclismo | El País»)
 var esDato=function(l){var g=l.split('|').map(function(x){return x.trim();});return g.length>=3&&l.length<260&&g.every(function(x){return x&&x.length<90;})&&(/\bAutor(a|es|as)?\s*:/i.test(l)||/^[a-záéíóúüñ ]{3,30}$/i.test(g[0]));};
 [].forEach.call(body.querySelectorAll('p'),function(p){if(p.querySelector('img,a'))return;var t=p.textContent.replace(/\xa0/g,' ').trim();if(!t||/^»/.test(t))return;
  var ls=p.innerHTML.split(/<br\s*\/?>/i).map(function(h){var d=document.createElement('div');d.innerHTML=h;return d.textContent.replace(/\xa0/g,' ').trim();}).filter(Boolean);
  if(ls.length&&ls.every(esDato))p.remove();});
 [].forEach.call(body.querySelectorAll('p'),function(p){if(/^[\s\xa0]*»/.test(p.textContent)&&!p.closest('.fuente'))hazFuente(p);});
 if(!body.querySelector('.fuente')&&s!=='m'&&s!=='x'){
  var ps=[].filter.call(body.querySelectorAll('p'),function(p){return !p.querySelector('img');});
  var cand=ps.filter(function(p){var t=p.textContent.replace(/\xa0/g,' ').trim(),f=fold(t);return t.length<400&&/,\s+(del?|el)\s+\d{1,2}(\s|,)/.test(t)&&(t.length<=160||meds.some(function(m){return f.indexOf(fold(m.n))===0;}));});
  var fp=cand[cand.length-1];
  if(fp&&(ps.length>1||fp.textContent.trim().length<160))hazFuente(fp);
 }
 var first=[].find.call(body.querySelectorAll('p'),function(p){return !p.closest('.fuente')&&p.textContent.trim().length>40;});
 if(first&&s!=='m'&&s!=='x'){var w=document.createTreeWalker(first,NodeFilter.SHOW_TEXT),n;while((n=w.nextNode())&&!n.nodeValue.trim());
  if(n){var v=n.nodeValue.replace(/^\s+/,'');var sp=document.createElement('span');sp.className='cap';sp.textContent=v[0];n.nodeValue=v.slice(1);n.parentNode.insertBefore(sp,n);}}
 // parte visual
 var vis=art.querySelector('.visual'), lay=art.querySelector('.layout'), n=ims.length;
 var alt=function(i){return (TN[tipos[0]]||'Imagen')+(meds[0]?' de '+meds[0].n:'')+', imagen '+(i+1)+' de '+n;};
 var lb=[];
 if(s==='m'||s==='x'){
  // mucho más / EXTRA!: cada imagen con su pieza (Trabajo | Autor | Medio)
  var html='', k=0;
  ims.forEach(function(im,i){
   var cap='',el=im.el&&(im.el.closest('.npf_row')||im.el.closest('figure'));
   var nx=el&&el.nextElementSibling;
   if(nx&&nx.tagName==='P'&&/Trabajo/.test(nx.textContent)){cap=nx.innerHTML.replace(/&nbsp;|\u00a0/g,' ');nx.remove();}
   var tr=(cap.match(/Trabajo\s*<\/i>\s*:\s*([^|]*)/)||[])[1]||'', au=(cap.match(/Autor(?:a|es|as)?\s*<\/i>\s*:\s*([^|]*)/)||[])[1]||'',
       md=(cap.match(/Medio\s*<\/i>\s*:\s*<b>([^<]*)<\/b>([^|<]*)/)||[]);
   var mdo=cat.medios.find(function(m){return md[1]&&m.n.toLowerCase()===md[1].trim().toLowerCase();});
   lb.push({src:im.src,cap:(tr?tr.replace(/<[^>]+>/g,'').trim()+' · ':'')+(md[1]||'')+' · imagen '+(i+1)+' de '+n});
   html+='<article class="mm-it"><button type="button" class="shot" data-lb="'+i+'" aria-label="Ampliar imagen '+(i+1)+'"><img loading="lazy" src="'+esc(im.src)+'" alt="'+esc(tr.replace(/<[^>]+>/g,''))+'"><span class="zoom">Ampliar »</span></button>'+
    '<div class="txt"><span class="mm-n">'+(i+1)+'</span>'+(md[1]?'<span class="md">'+(mdo&&mdo.av?'<img src="'+mdo.av+'" alt="">':'')+esc(md[1].trim())+'</span>':'')+
    (tr?'<h2>'+tr+'</h2>':'')+(au?'<span class="by">por '+au.split(/\s+y\s+|,\s*/).map(function(a){return '<a href="'+fichaAutor(a.replace(/<[^>]+>/g,'').trim())+'">'+a+'</a>';}).join(', ')+'</span>':'')+
    (md[2]?'<span class="caps" style="font-size:12px">'+esc(md[2].replace(/^,\s*/,''))+'</span>':'')+'</div></article>';
  });
  vis.innerHTML='<div class="mm-items">'+html+'</div>'; lay.classList.add('single');
 } else if(s==='a'&&n){
  // Actualidad Económica (#aeco): cabecera verde con su línea y cada domingo en una fila, con su fecha, número y tema en el eje
  document.body.classList.add('v-ae');
  var ftx=[].map.call(art.querySelectorAll('.fuente .f-tx'),function(x){return x.textContent;}).join(' '),FD=fechasTr(ftx,d),
   nums=(ftx.match(/#\s*([\d.]+)(?:\s*[-–]\s*#?\s*([\d.]+))?/)||[]),M3=['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'];
  var fe=function(i){var x=FD.length===n?FD[i]:'';return x?(+x.slice(8,10))+' '+MESES[+x.slice(5,7)-1]:'';};
  var aeAD=(mt&&mt[3]||[]).map(function(i){var a=cat.autores[i];return a&&(a.n||a);}).filter(Boolean).join(', ');
  ims.forEach(function(im,i){var T=AET[i+1]||{};lb.push({src:im.src,cap:(T.t?T.t+' · ':'')+(fe(i)?fe(i)+' · ':'')+'Actualidad Económica (El Mundo) · '+(i+1)+' de '+n});});
  vis.innerHTML='<div class="ae-rows">'+ims.map(function(im,i){var T=AET[i+1]||{},r=im.el&&+im.el.getAttribute('data-orig-width')/+im.el.getAttribute('data-orig-height');
   return '<article class="ae-sem" id="ae-'+(i+1)+'"><div class="ae-eje"><span class="ae-n">'+('0'+(i+1)).slice(-2)+'</span>'+(fe(i)?'<span class="ae-d">'+fe(i)+'</span>':'')+(T.t?'<span class="ae-t">'+esc(T.t)+'</span>':'')+((T.au||aeAD)?'<span class="ae-au">'+esc(T.au||aeAD)+'</span>':'')+'</div>'+
    '<button type="button" class="shot ae-ph" data-lb="'+i+'" aria-label="Ampliar el informe '+(i+1)+'"'+(r?' style="aspect-ratio:'+r.toFixed(3)+'"':'')+'><img loading="lazy" src="'+esc(im.src)+'" alt="'+esc(T.t||('Informe de Actualidad Económica, '+(i+1)+' de '+n))+'"><span class="zoom">Ampliar »</span></button></article>';}).join('')+'</div>';
  // al pie: el informe anterior (y el siguiente) de la serie, como en el mucho más
  var aeP=vecino(id,/^$/,true,'a'),aeS=vecino(id,/^$/,false,'a');
  if(aeP||aeS){var aeC=function(k,lab,c){return k?'<a class="ae-pn '+c+'" href="/post/'+k+'" data-k="'+k+'"><span class="ae-pth" aria-hidden="true"></span><span class="ae-ptx"><span class="caps">'+lab+'</span><span class="ae-pt soft">'+(TIT[k]?destaca(TIT[k]):'Actualidad Económica')+'</span><span class="ae-pp"></span></span></a>':'';};
   vis.insertAdjacentHTML('beforeend','<nav class="ae-close" aria-label="Otros informes de la serie">'+aeC(aeP,'« Informes anteriores','ant')+aeC(aeS,'Informes siguientes »','sig')+'</nav>');
   get('archivo').then(function(A){[].forEach.call(vis.querySelectorAll('.ae-pn'),function(el){var p=A.posts.filter(function(q){return q.i===el.dataset.k;})[0];if(!p)return;
    var L=(p.pz||[]).map(function(z){return z[5];}).filter(Boolean).sort();if(!L.length)L=[p.f||p.d];
    var a=L[0],b=L[L.length-1],ms=function(x){return MESES[+x.slice(5,7)-1];};
    el.querySelector('.ae-pp').textContent=(a.slice(0,7)===b.slice(0,7)?ms(a)+' de '+a.slice(0,4):ms(a)+(a.slice(0,4)!==b.slice(0,4)?' de '+a.slice(0,4):'')+' – '+ms(b)+' de '+b.slice(0,4))+' · '+(p.n||L.length)+' informes';
    if(p.im)el.querySelector('.ae-pth').innerHTML='<img loading="lazy" src="'+esc(p.im)+'" alt="" onerror="this.remove()">';});}).catch(function(){});}
  lay.classList.add('single');
  var r0=FD[0],r1=FD[FD.length-1],per=r0?(r0.slice(0,7)===r1.slice(0,7)?MESES[+r0.slice(5,7)-1]+' de '+r0.slice(0,4):MESES[+r0.slice(5,7)-1]+(r0.slice(0,4)!==r1.slice(0,4)?' de '+r0.slice(0,4):'')+' – '+MESES[+r1.slice(5,7)-1]+' de '+r1.slice(0,4)):'';
  var aus=(mt&&mt[3]||[]).map(function(i){var a=cat.autores[i];return a&&(a.n||a);}).filter(Boolean);
  var x=nuevoTop('ae-top');
  x.top.innerHTML='<section class="ae-hd"><div class="wrap"><div class="crumbs caps"><a href="/">inconsolata</a><i>»</i><a href="/tagged/aeco">Actualidad Económica</a><i>»</i><a href="'+fichaMedio(medioN(cat,'El Mundo'))+'">El Mundo</a></div>'+
   '<span class="ae-k">⩔ Serie · Actualidad Económica</span><h1 class="soft">'+(TIT[id]?destaca(TIT[id]):'Actualidad Económica')+(per?'<span>'+per+'</span>':'')+'</h1></div>'+
   '<svg viewBox="0 0 1200 90" preserveAspectRatio="none" aria-hidden="true"><polyline class="ae-l1" fill="none" stroke="#FFD400" stroke-width="4" vector-effect="non-scaling-stroke" points="0,70 120,62 240,66 360,40 480,48 600,30 720,44 840,20 960,34 1080,12 1200,22"/><polyline fill="none" stroke="rgba(255,255,255,.35)" stroke-width="2" vector-effect="non-scaling-stroke" points="0,80 120,74 240,78 360,64 480,70 600,58 720,66 840,52 960,60 1080,44 1200,50"/></svg></section>'+
   '<div class="ae-meta"><div class="wrap"><div><b>'+n+'</b>'+(n===1?'informe':'informes')+'</div>'+(nums[1]?'<div><b>#'+nums[1]+(nums[2]?'–'+nums[2]:'')+'</b>'+(nums[2]?'números':'número')+'</div>':'')+
   (aus.length?'<div><b>'+aus.map(function(a){return '<a href="'+fichaAutor(a)+'">'+esc(a)+'</a>';}).join(', ')+'</b>gráficos</div>':'')+'<div><b><a href="'+fichaMedio(medioN(cat,'El Mundo'))+'">El Mundo</a></b>medio</div></div></div>';
 } else if(n){
  var PIE=(AJ[id]&&AJ[id].pies)||{},pie=function(i){return String(PIE[i+1]||'').trim();},pieH=function(i,c){return pie(i)?'<p class="'+(c||'pie-aj')+'">'+esc(pie(i))+'</p>':'';};
  ims.forEach(function(im,i){lb.push({src:im.src,cap:(pie(i)?pie(i)+' · ':meds.length===1?meds[0].n+' · ':'')+'imagen '+(i+1)+' de '+n});});
  alt=function(i){return pie(i)||(TN[tipos[0]]||'Imagen')+(meds.length===1?' de '+meds[0].n:'')+', imagen '+(i+1)+' de '+n;};
  if(s==='d'){
   vis.innerHTML='<div class="dclips">'+ims.map(function(im,i){return '<div class="dclip"><button type="button" class="shot" data-lb="'+i+'" aria-label="Ampliar recorte '+(i+1)+'"><img src="'+esc(im.src)+'" alt="'+esc(alt(i))+'"><span class="zoom">Ampliar »</span></button>'+pieH(i)+'</div>';}).join('')+'</div>';
   lay.classList.add('single');
  } else {
   // dos imágenes de proporciones parecidas: las dos abiertas, al mismo tamaño, una encima de la otra
   var pr=function(im){return im.w&&im.h?im.w/im.h:0;},p0=pr(ims[0]),p1=n===2?pr(ims[1]):0;
   if(n===2&&p0&&p1&&Math.abs(p0-p1)/Math.max(p0,p1)<.2){
    vis.innerHTML='<div class="dos-sheets">'+ims.map(function(im,i){return '<div class="main-sheet">'+(i===0?'<span class="tape" aria-hidden="true"></span>':'')+'<button type="button" class="shot" data-lb="'+i+'" aria-label="Ampliar imagen '+(i+1)+' de 2"><img '+(i?'loading="lazy" ':'')+'src="'+esc(im.src)+'" alt="'+esc(alt(i))+'"><span class="zoom">Ampliar »</span></button>'+pieH(i)+'</div>';}).join('')+'</div>';
   } else {
     var h='<div class="main-sheet"><span class="tape" aria-hidden="true"></span><button type="button" class="shot" data-lb="0" aria-label="Ampliar imagen 1 de '+n+'"><img src="'+esc(ims[0].src)+'" alt="'+esc(alt(0))+'"><span class="zoom">Ampliar »</span></button>'+pieH(0)+'</div>';
     if(n>1)h+='<div><div class="sheet-head"><span class="caps">Todas las imágenes · '+n+'</span><span style="font-size:13px;font-weight:600">Pulsa para ampliar »</span></div><div class="contact'+(n<=4?' c2':'')+'">'+
       ims.slice(1).map(function(im,j){var i=j+1;return '<div class="frame"><button type="button" class="shot" data-lb="'+i+'" aria-label="Ampliar imagen '+(i+1)+' de '+n+'"><img loading="lazy" src="'+esc(im.src)+'" alt="'+esc(alt(i))+'"><span class="zoom">Ampliar »</span></button><span class="n">'+(i+1)+' / '+n+' <span style="color:var(--accent)">▸</span></span>'+pieH(i,'pie-f')+'</div>';}).join('')+'</div></div>';
     vis.innerHTML=h; if(n===1)lay.classList.add('single');
   }
  }
 } else { vis.remove(); lay.classList.add('single'); }
 ims.forEach(function(im){if(im.el){var r=im.el.closest('.npf_row')||im.el.closest('figure')||im.el;r.remove();}});
 // ficha
 var dl='';
 if(meds.length)dl+='<dt>Medio'+(meds.length>1?'s':'')+'</dt><dd>'+meds.map(function(m){return '<a href="'+fichaMedio(m)+'">'+esc(m.n)+'</a>'+(m.pais?' · '+esc(m.pais):'');}).join('<br>')+'</dd>';
 var FTR=fechasTr([].map.call(art.querySelectorAll('.fuente .f-tx'),function(x){return x.textContent;}).join(' '),d);
 var FTX=[].map.call(art.querySelectorAll('.fuente .f-tx'),function(x){return x.textContent;}).join(' '),FMR=!FTR.length&&mesesTr(FTX);
 dl+='<dt>Fecha</dt><dd>'+(FTR.length?fechaRango(FTR):FMR?FMR.charAt(0).toUpperCase()+FMR.slice(1):fecha(d))+'</dd>';
 // la fecha de publicación del post, en pequeño antes del cuerpo (la de los trabajos va en el cuadro negro y en la ficha)
 if(d&&!art.querySelector('.pub-f')){var pf=document.createElement('div');pf.className='pub-f';pf.innerHTML='Publicado el <time datetime="'+d+'">'+fecha(d)+'</time>';body.insertBefore(pf,body.firstChild);}
 if(tipos.length)dl+='<dt>Tipo</dt><dd>'+tipos.map(function(k){return esc(TN[k]);}).join(', ')+'</dd>';
 if(auts.length&&s!=='m'&&s!=='x')dl+='<dt>Créditos</dt><dd>'+auts.map(function(a){return '<a class="credit" href="'+fichaAutor(a)+'">'+esc(a)+'</a>';}).join(', ')+'</dd>';
 var lgs=meds.filter(function(m){return m.logo;});
 var logo=lgs.length?'<div class="m-id'+(lgs.length>1?' multi':'')+(lgs.length>4?' mucho':'')+'">'+lgs.map(function(m){return '<a href="'+fichaMedio(m)+'" aria-label="Ficha de '+esc(m.n)+'"><img class="m-logo" src="'+m.logo+'" alt="Logo de '+esc(m.n)+'" onerror="var d=this.closest(\'.m-id\');this.parentNode.remove();if(d&&!d.querySelector(\'img\'))d.remove()"></a>';}).join('')+'</div>':'';
 art.querySelector('.ficha').innerHTML='<span class="tape" aria-hidden="true"></span><span class="caps">Ficha »</span>'+logo+'<dl>'+dl+'</dl>'+tm+(esp?'<div class="temas esps"><a class="esp" href="/especiales#'+esc(esp.slug)+'">'+(ESPI[esp.slug]?'<svg viewBox="0 0 64 64" aria-hidden="true"><use href="#'+ESPI[esp.slug]+'"/></svg>':'')+esc(esp.n)+'</a></div>':'');
 if(sr&&AJ[id]&&AJ[id].galeria){lay.insertAdjacentHTML('afterend',galeriaHTML(sr,id,AJ[id].galeria,d));var gpe=lay.nextElementSibling;if(gpe&&gpe.classList.contains('gal-poy'))galeriaPortadas(gpe,id);}
 else if(sr)lay.insertAdjacentHTML('afterend',serieHTML(sr));
 if(lb.length&&window.initLB)initLB(lb);
}

// ------------------------------------------------------------------ listados (provisional)
// «Más entradas» (/page/N): desde los datos, de 12 en 12, con selector de mes y año (por la fecha del trabajo)
var PORPAG=12,EN_PORTADA=10;
function pagN(){var m=location.pathname.match(/^\/page\/(\d+)\/?$/);return m?+m[1]:0;}
function masEntradas(cat){var N=pagN(),main=document.querySelector('main.wrap'),lst=main&&main.querySelector('.lst');if(!lst)return Promise.resolve(false);
 return get('archivo').then(function(A){
  var P=A.posts.slice().sort(function(a,b){return b.d.localeCompare(a.d)||(+b.i>+a.i?1:-1);}),fT=function(p){return p.f||p.d;};
  var ys=[];P.forEach(function(p){var y=fT(p).slice(0,4);if(ys.indexOf(y)<0)ys.push(y);});ys.sort().reverse();
  var carta=function(p,trab){var d=trab?(p._fl||fT(p)):p.d,t=TIT[p.i]||p.t||'';if(p.s==='m'){var mm=t.match(/semana\s+([IVXLCDM]+)/i);t='mucho más » semana '+(mm?mm[1].toUpperCase():'');}
   return '<a class="lc" href="/post/'+esc(p.u)+'">'+(p.s&&SECN[p.s]?'<span class="sec">'+SECN[p.s]+'</span>':'')+'<div class="ph">'+(p.im?'<img loading="lazy" src="'+esc(p.im)+'" alt="" onerror="this.remove()">':'')+'</div>'+
    '<span class="kicker">'+(p.m.length?medsI(p.m)+' · ':'» ')+(+d.slice(8,10))+' '+MES3[+d.slice(5,7)-1]+' '+d.slice(0,4)+'</span><span class="tt">'+(p.s==='m'?esc(t):destaca(t))+'</span></a>';};
  var bar=document.createElement('div');bar.className='ls-bar';
  bar.innerHTML='<span class="caps">Ver »</span><label class="sr" for="ls-m">Mes</label><select id="ls-m"><option value="">Todos los meses</option>'+MESES.map(function(m,i){return '<option value="'+('0'+(i+1)).slice(-2)+'">'+m.charAt(0).toUpperCase()+m.slice(1)+'</option>';}).join('')+'</select>'+
   '<label class="sr" for="ls-y">Año</label><select id="ls-y"><option value="">Todos los años</option>'+ys.map(function(y){return '<option>'+y+'</option>';}).join('')+'</select><span class="ls-n" aria-live="polite"></span>';
  main.insertBefore(bar,lst);var pag=main.querySelector('.pag'),mas=document.createElement('button');mas.type='button';mas.className='btn-ink ls-mas';mas.textContent='Cargar más »';mas.hidden=true;lst.after(mas);
  var sm=bar.querySelector('#ls-m'),sy=bar.querySelector('#ls-y'),L=[],n=0;
  var pinta=function(){var h=new URLSearchParams(location.hash.slice(1)),fm=h.get('m')||'',fy=h.get('y')||'';sm.value=fm;sy.value=fy;
   if(!fm&&!fy){var i0=EN_PORTADA+(Math.max(2,N)-2)*PORPAG,L0=P.slice(i0,i0+PORPAG);lst.innerHTML=L0.map(function(p){return carta(p,false);}).join('');mas.hidden=true;
    bar.querySelector('.ls-n').textContent='';if(pag){pag.hidden=false;pag.innerHTML=(N>2?'<a href="/page/'+(N-1)+'">« Más recientes</a>':'<a href="/">« Portada</a>')+'<span></span>'+(i0+PORPAG<P.length?'<a href="/page/'+(N+1)+'">Más antiguos »</a>':'');}return;}
   // entra si cae en esas fechas por la de publicación o por la del trabajo (un EXTRA! de noviembre con páginas de septiembre sale en los dos meses)
   var en=function(f){return (!fm||f.slice(5,7)===fm)&&(!fy||f.slice(0,4)===fy);};
   L=P.filter(function(p){p._fl=en(p.d)?p.d:en(fT(p))?fT(p):'';return !!p._fl;}).sort(function(a,b){return b._fl.localeCompare(a._fl);});n=0;lst.innerHTML='';if(pag)pag.hidden=true;
   bar.querySelector('.ls-n').textContent=L.length+(L.length===1?' entrada':' entradas')+(fm?' de '+MESES[+fm-1]:'')+(fy?(fm?' de ':' en ')+fy:fm?' de todos los años':'');
   sigue();};
  var sigue=function(){lst.insertAdjacentHTML('beforeend',L.slice(n,n+24).map(function(p){return carta(p,true);}).join(''));n+=24;mas.hidden=n>=L.length;
   if(!L.length)lst.innerHTML='<p class="ls-vacio">No hay entradas en esas fechas.</p>';};
  mas.addEventListener('click',sigue);
  var cambia=function(){var q=[];if(sm.value)q.push('m='+sm.value);if(sy.value)q.push('y='+sy.value);history.replaceState(null,'',location.pathname+(q.length?'#'+q.join('&'):''));pinta();};
  sm.addEventListener('change',cambia);sy.addEventListener('change',cambia);addEventListener('hashchange',pinta);
  document.title='Más entradas'+(N>2?' · página '+(N-1):'')+' · inconsolata»';pinta();return true;});}
function listado(meta,cat){
 [].forEach.call(document.querySelectorAll('.lc'),function(c){
  var cid=rid(c), mt=meta[cid]; if(!mt)return;
  var m=cat.medios[mt[2][0]], k=c.querySelector('.kicker');
  if(mt[0]&&SECN[mt[0]])c.insertAdjacentHTML('afterbegin','<span class="sec">'+SECN[mt[0]]+'</span>');
  if(m)k.innerHTML=medsK(mt[2].map(function(i){return cat.medios[i];}))+' · '+k.textContent.replace(/^»\s*/,'');
  var tt=c.querySelector('.tt'),tid=TIT[cid]; if(tid&&mt[0]!=='m')tt.textContent=quita(tid); if(!tt.textContent.trim()){var tx=(c.dataset.txt||'').replace(/<([^<>]{1,120})>/g,'$1').replace(/^[\s⩔]+/,'');var f=tx.match(/^(.{20,120}?[.!?:])(\s|$)/);tt.textContent=f?f[1]:tx.slice(0,100)+'…';}
  if(mt[0]==='m'){var mm=((tid||'')+' '+(c.dataset.txt||'')).replace(/&nbsp;/g,' ').match(/semana\s+([IVXLCDM]+)(?![A-Za-zÁÉÍÓÚáéíóúÑñ])/);tt.textContent='mucho más » semana '+(mm?mm[1].toUpperCase():'');}
  var ph=c.querySelector('.ph img'); if(ph&&!ph.getAttribute('src')){var u=(c.dataset.img||'').trim().split(/\s+/)[0];
   if(!u){var tp=c.querySelector('template.lb-body');if(tp){var ims=[].map.call(tp.content.querySelectorAll('img'),function(i){return {u:srcDe(i,600),w:+(i.getAttribute('data-orig-width')||0),h:+(i.getAttribute('data-orig-height')||0)};});
    var ok=ims.filter(function(im,k){return !esPortadilla(mt[0],k,im,'2099');});u=(ok[0]||ims[0]||{}).u;}}
   if(u)ph.setAttribute('s'+'rc',u);else ph.remove();}
 });
}

Promise.all([get('meta'),get('catalogo'),get('titulos').catch(function(){return {};}),get('ajustes_posts').catch(function(){return {};})]).then(function(r){
 TIT=r[2]||{};AJ=r[3]||{};
 // logos y avatares fijados al mismo commit que el código (así no se quedan versiones viejas en caché)
 if(window.INC_BASE)r[1].medios.forEach(function(m){['av','avw','logo'].forEach(function(k){if(m[k])m[k]=m[k].replace('https://cdn.jsdelivr.net/gh/inconsolataweb/inconsolata-datos@main/',INC_BASE);});});
 autocompleta(r[1]);META0=r[0]||{};cat0=r[1];prepEspIcos(r[1]);
 var art=document.querySelector('article.post'); if(RUTA){pagina(r[0],r[1]);monta();} else if(art){post(art,r[0],r[1]);monta();} else if(document.body.classList.contains('es-portada'))portada(r[0],r[1]); else if(pagN()&&!document.querySelector('.tag-head'))masEntradas(r[1]).then(function(ok){if(!ok)listado(r[0],r[1]);monta();},function(){listado(r[0],r[1]);monta();}); else {listado(r[0],r[1]);monta();}
}).catch(function(e){console.error('inconsolata»: no se pudieron cargar los datos',e);monta();});
document.addEventListener('click',function(e){var b=e.target.closest('.share .cp');if(!b)return;var u=b.dataset.u||location.href;
 var fin=function(){b.classList.add('done');b.setAttribute('aria-label','Enlace copiado');setTimeout(function(){b.classList.remove('done');b.setAttribute('aria-label','Copiar enlace');},1800);};
 if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(fin,fin);else{var t=document.createElement('textarea');t.value=u;document.body.appendChild(t);t.select();try{document.execCommand('copy');}catch(x){}t.remove();fin();}});
// sugerencias de medios con ficha y autores mientras se escribe en el buscador de la cabecera
function autocompleta(cat){
 var M=cat.medios.map(function(m,i){return {t:'m',n:m.n,k:fold(m.n),u:m.ficha?fichaMedio(m):'/buscador#m='+i,av:m.av,f:m.ficha};}).filter(function(o){return o.f;}),
     A=cat.autores.map(function(n,i){var mi=cat.am?cat.am[i]:-1,m=mi>=0?cat.medios[mi]:null;return {t:'a',n:n,k:fold(n),u:fichaAutor(n),av:m&&m.av,md:m&&m.n};}).filter(function(o){return o.n;});
 function busca(q){q=fold(q.trim());if(q.length<2)return [];var ok=function(o){var i=o.k.indexOf(q);return i===0||(i>0&&/[\s(.'-]/.test(o.k[i-1]));};
  return M.filter(ok).slice(0,4).concat(A.filter(ok).slice(0,6));}
 [].forEach.call(document.querySelectorAll('.srch'),function(f){var inp=f.querySelector('input'),box=document.createElement('div'),sel=-1,L=[];
  box.className='ac';box.hidden=true;box.setAttribute('role','listbox');box.id='ac-'+inp.id;f.appendChild(box);inp.setAttribute('aria-controls',box.id);inp.setAttribute('aria-autocomplete','list');
  function pinta(){box.innerHTML=L.map(function(o,i){return '<a href="'+o.u+'" role="option" class="'+(i===sel?'on':'')+'">'+(o.av?'<img src="'+esc(o.av)+'" alt="">':'<span class="ini'+(o.t==='a'?' a':'')+'">'+esc(o.n.charAt(0))+'</span>')+'<span class="nm">'+esc(o.n)+'</span><small>'+(o.t==='m'?'medio':'autor'+(o.md?' · '+esc(o.md):''))+'</small></a>';}).join('')+
   (inp.value.trim()?'<a href="/buscador#q='+encodeURIComponent(inp.value.trim())+'" class="todo'+(sel===L.length?' on':'')+'">Buscar «'+esc(inp.value.trim())+'» en todo el archivo »</a>':'');box.hidden=!inp.value.trim();}
  inp.addEventListener('input',function(){L=busca(inp.value);sel=-1;pinta();});
  inp.addEventListener('keydown',function(e){if(box.hidden)return;var n=L.length+1;
   if(e.key==='ArrowDown'){sel=(sel+1)%n;pinta();e.preventDefault();}else if(e.key==='ArrowUp'){sel=(sel+n-1)%n;pinta();e.preventDefault();}
   else if(e.key==='Escape'){box.hidden=true;}else if(e.key==='Enter'&&sel>=0&&sel<=L.length){e.preventDefault();e.stopImmediatePropagation();box.querySelectorAll('a')[sel].click();}});
  document.addEventListener('click',function(e){if(!f.contains(e.target))box.hidden=true;});});
}
// el buscador pequeño de la cabecera lleva al buscador
[].forEach.call(document.querySelectorAll('.srch'),function(f){f.addEventListener('submit',function(){var v=f.querySelector('input').value.trim();location.href='/buscador'+(v?'#q='+encodeURIComponent(v):'');});});
})();
"""

LEGACY = ('<div class="legacy" role="note" hidden><span class="lg-i" aria-hidden="true">»</span>'
          '<p><b>Post del archivo.</b> Se publicó originalmente en una versión anterior de inconsolata» '
          'y puede que algún elemento no se vea como debería. '
          '<a href="mailto:inconsolataweb@gmail.com?subject=Algo%20roto%20en%20un%20post">¿Ves algo roto? Avísame »</a></p></div>')

POST_CONTENT = """{block:Text}{Body}{/block:Text}{block:Photo}{Caption}{/block:Photo}{block:Photoset}{Caption}{/block:Photoset}{block:Video}<div class="vid">{Video-700}</div>{Caption}{/block:Video}{block:Quote}<blockquote class="q">{Quote}</blockquote>{block:Source}<p>— {Source}</p>{/block:Source}{/block:Quote}{block:Link}<p><a href="{URL}">{Name}</a></p>{block:Description}{Description}{/block:Description}{/block:Link}{block:Audio}{AudioEmbed}{block:Caption}{Caption}{/block:Caption}{/block:Audio}{block:Chat}{block:Lines}<p><b>{Label}</b> {Line}</p>{/block:Lines}{/block:Chat}"""
RAW_PHOTOS = """<div class="post-raw" aria-hidden="true">{block:Photo}<img data-hr="{PhotoURL-HighRes}" data-w="{PhotoWidth-HighRes}" data-h="{PhotoHeight-HighRes}" alt="">{/block:Photo}{block:Photoset}{block:Photos}<img data-hr="{PhotoURL-HighRes}" data-w="{PhotoWidth-HighRes}" data-h="{PhotoHeight-HighRes}" alt="">{/block:Photos}{/block:Photoset}</div>"""

PERMALINK = f"""{{block:PermalinkPage}}{{block:Posts}}
<article class="post" data-id="{{PostID}}" data-perm="{{Permalink}}" data-tags="{{block:Tags}}{{Tag}}|{{/block:Tags}}" data-root="{{block:RebloggedFrom}}{{ReblogRootURL}}{{/block:RebloggedFrom}}" data-date="{{Year}}-{{MonthNumberWithZero}}-{{DayOfMonthWithZero}}">
<div style="padding-top:20px">{LEGACY}</div>
<div class="crumbs caps"><a href="/">inconsolata</a></div>
<section class="title"><h1 class="soft">{{block:Title}}{{Title}}{{/block:Title}}</h1></section>
<section class="layout">
<div class="visual"></div>
<aside class="aside">
<div class="ficha"><span class="tape" aria-hidden="true"></span><span class="caps">Ficha »</span></div>
<div class="body">{POST_CONTENT}</div>
{RAW_PHOTOS}
<div style="display:flex;flex-direction:column;gap:10px"><span class="caps">Compartir</span>
<div class="share"><a href="https://bsky.app/intent/compose?text={{URLEncodedPermalink}}" target="_blank" rel="noopener" aria-label="Compartir en Bluesky" title="Bluesky"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12 10.8c-1.087-2.114-4.046-6.053-6.798-7.995C2.566.944 1.561 1.266.902 1.565.139 1.908 0 3.08 0 3.768c0 .69.378 5.65.624 6.479.815 2.736 3.713 3.66 6.383 3.364.136-.02.275-.039.415-.056-.138.022-.276.04-.415.056-3.912.58-7.387 2.005-2.83 7.078 5.013 5.19 6.87-1.113 7.823-4.308.953 3.195 2.05 9.271 7.733 4.308 4.267-4.308 1.172-6.498-2.74-7.078a8.741 8.741 0 0 1-.415-.056c.14.017.279.036.415.056 2.67.297 5.568-.628 6.383-3.364.246-.828.624-5.79.624-6.478 0-.69-.139-1.861-.902-2.206-.659-.298-1.664-.62-4.3 1.24C16.046 4.748 13.087 8.687 12 10.8Z"/></svg></a><a href="https://x.com/intent/post?url={{URLEncodedPermalink}}" target="_blank" rel="noopener" aria-label="Compartir en X" title="X"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg></a><a href="{{ReblogURL}}" aria-label="Rebloguear en Tumblr" title="Reblog"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M7 7h10v3l4-4-4-4v3H5v6h2V7zm10 10H7v-3l-4 4 4 4v-3h12v-6h-2v4z"/></svg></a><button type="button" class="cp" aria-label="Copiar enlace" title="Copiar enlace" data-u="{{Permalink}}"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M3.9 12c0-1.71 1.39-3.1 3.1-3.1h4V7H7c-2.76 0-5 2.24-5 5s2.24 5 5 5h4v-1.9H7c-1.71 0-3.1-1.39-3.1-3.1zM8 13h8v-2H8v2zm9-6h-4v1.9h4c1.71 0 3.1 1.39 3.1 3.1s-1.39 3.1-3.1 3.1h-4V17h4c2.76 0 5-2.24 5-5s-2.24-5-5-5z"/></svg><span class="ok"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M9 16.2 4.8 12l-1.4 1.4L9 19 21 7l-1.4-1.4L9 16.2z"/></svg></span></button></div></div>
<a href="{APOYA}" class="support"><span class="soft" style="font-size:30px;line-height:1">¿Te gusta lo que hago?</span><span style="font-size:15px;line-height:1.4">Si quieres ayudarme, puedes hacerlo con una aportación.</span><span class="caps">Apóyanos »</span></a>
</aside>
</section>
</article>
{{/block:Posts}}
{{block:PermalinkPagination}}<nav class="pn" aria-label="Posts anterior y siguiente">{{block:NextPost}}<a href="{{NextPost}}"><span class="caps">« Anterior</span><span class="t">Post anterior</span></a>{{/block:NextPost}}{{block:PreviousPost}}<a href="{{PreviousPost}}"><span class="caps">Siguiente »</span><span class="t">Post siguiente</span></a>{{/block:PreviousPost}}</nav>{{/block:PermalinkPagination}}
{{/block:PermalinkPage}}"""

LIST = """{block:IndexPage}
{block:TagPage}<div class="tag-head"><span class="caps" style="color:var(--accent)">Etiqueta »</span><h1 class="soft">{Tag}</h1></div>{/block:TagPage}
{block:SearchPage}<div class="tag-head"><span class="caps" style="color:var(--accent)">Búsqueda »</span><h1 class="soft">{SearchQuery}</h1></div>{/block:SearchPage}
<div class="lst">{block:Posts}<a class="lc" href="{Permalink}" data-id="{PostID}" data-date="{Year}-{MonthNumberWithZero}-{DayOfMonthWithZero}" data-tags="{block:Tags}{Tag}|{/block:Tags}" data-hr="{block:Photo}{PhotoURL-HighRes}{/block:Photo}{block:Photoset}{block:Photos}{PhotoURL-HighRes} {/block:Photos}{/block:Photoset}" data-link="{block:Link}{URL}{/block:Link}" data-root="{block:RebloggedFrom}{ReblogRootURL}{/block:RebloggedFrom}" data-txt="{block:Text}{PlaintextBody}{/block:Text}{block:Photo}{PlaintextCaption}{/block:Photo}{block:Photoset}{PlaintextCaption}{/block:Photoset}{block:Link}{PlaintextDescription}{/block:Link}" data-img="{block:Photo}{PhotoURL-500}{/block:Photo}{block:Photoset}{block:Photos}{PhotoURL-500} {/block:Photos}{/block:Photoset}{block:Text}{block:Thumbnail}{ThumbnailURL}{/block:Thumbnail}{/block:Text}"><div class="ph"><img loading="lazy" src="" alt=""></div><span class="kicker">» {DayOfMonth} {ShortMonth} {Year}</span><span class="tt">{block:Title}{Title}{/block:Title}{block:Link}{Name}{/block:Link}</span><template class="lb-body">{block:Text}{Body}{/block:Text}{block:Link}{Description}{/block:Link}</template></a>{/block:Posts}</div>
{block:Pagination}<nav class="pag">{block:PreviousPage}<a href="{PreviousPage}">« Más recientes</a>{/block:PreviousPage}<span></span>{block:NextPage}<a href="{NextPage}">Más antiguos »</a>{/block:NextPage}</nav>{/block:Pagination}
{/block:IndexPage}"""

_H = os.path.dirname(os.path.abspath(__file__))
_CAT = next(p for p in (os.path.join(_H, '..', '..', 'datos', 'catalogo.json'), '/home/claude/inconsolata-datos/datos/catalogo.json') if os.path.exists(p))
_TEM = [t['n'] for t in json.load(open(_CAT))['temas']]
BIENVENIDA = r'''
// imágenes del repositorio que no llegan (jsDelivr tarda en preparar cada versión nueva y a veces da 404): se reintenta con @main y, si no, se piden a GitHub directamente
document.addEventListener('error',function(e){var i=e.target;if(!i||i.tagName!=='IMG')return;
 var m=(i.getAttribute('src')||'').match(/^https:\/\/cdn\.jsdelivr\.net\/gh\/([^/]+)\/([^@/]+)@([^/]+)\/([^?#]*)/),n=+(i.dataset.rt||0);if(!m||n>1)return;
 i.dataset.rt=n+1;e.stopPropagation();
 i.src=n===0&&m[3]!=='main'?'https://cdn.jsdelivr.net/gh/'+m[1]+'/'+m[2]+'@main/'+m[4]:'https://raw.githubusercontent.com/'+m[1]+'/'+m[2]+'/'+m[3]+'/'+m[4];},true);
// /bienvenida: la página de presentación ocupa toda la ventana (se sirve desde los datos, igual que el resto del código)
// páginas especiales a pantalla completa (/bienvenida, /eps50…): se sirven desde assets/<nombre>/index.html; %%B%% es su carpeta
var INC_PE=(location.pathname.match(/^\/(bienvenida|eps50|america250|versiones29n|economitos)(?:\.html)?\/?$/)||[])[1]||'';
window.INC_BV=!!INC_PE;
(function(){if(!window.INC_BV)return;var h=document.documentElement;h.classList.add('montado');h.style.visibility='hidden';
 // los especiales pesados viven en la rama «especiales» (jsDelivr no sirve repositorios de más de 50 MB y cada rama cuenta aparte)
 var EN_RAMA={eps50:1,america250:1,versiones29n:1,economitos:1},ESPB='https://cdn.jsdelivr.net/gh/inconsolataweb/inconsolata-datos@__ESPV__/';
 var base=EN_RAMA[INC_PE]?ESPB+INC_PE+'/':(window.INC_BASE||'https://cdn.jsdelivr.net/gh/inconsolataweb/inconsolata-datos@main/')+'assets/'+INC_PE+'/';
 var pidePE=function(u){return fetch(u+'index.html',{cache:'no-cache'}).then(function(r){if(!r.ok)throw new Error(r.status);return r.text();});};
 pidePE(base).catch(function(){return pidePE(base.replace(/^https:\/\/cdn\.jsdelivr\.net\/gh\/([^/]+)\/([^@]+)@([^/]+)\//,'https://raw.githubusercontent.com/$1/$2/$3/'));})
 .then(function(t){window.INC_BIENVENIDA=1;t=t.split('%%B%%').join(base);document.open();document.write(t);document.close();})
 .catch(function(e){console.error('inconsolata»: bienvenida',e);h.style.visibility='';});})();
'''
# versión fija de la rama «especiales» (su último commit): así jsDelivr no puede servir una copia vieja de esas páginas
import subprocess
try:
    _ESPV = subprocess.run(['git', '-C', _H, 'rev-parse', 'origin/especiales'], capture_output=True, text=True).stdout.strip() or 'especiales'
except Exception:
    _ESPV = 'especiales'
BIENVENIDA = BIENVENIDA.replace('__ESPV__', _ESPV)
JS_FINAL = BIENVENIDA + JS.replace('__SYMS__', json.dumps('<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + re.sub(r'</?svg[^>]*>', '', symbols() + tema_symbols()) + '</svg>', ensure_ascii=False)).replace('__VJS__', VJS.replace('ESPIRAL', json.dumps(ESPIRAL_COLOR))).replace('__TN__', json.dumps({k: v[0] for k, v in TIPOS.items()}, ensure_ascii=False)).replace('__TS__', json.dumps([tslug(n) for n in _TEM])).replace('__PJS__', PJS).replace('__PAGJS__', PAG_JS)
JS_FINAL += r"""
if(/\/post\//.test(location.pathname)){var _np=function(){document.body.classList.remove('es-pagina');};if(document.body)_np();document.addEventListener('DOMContentLoaded',_np);}
else if(/\/(buscador|medios|autores|estadisticas|especiales|novedades|cronologia|muchomas)(\.html)?\/?$/.test(location.pathname)){var _ep=function(){document.body.classList.add('es-pagina');};if(document.body)_ep();else document.addEventListener('DOMContentLoaded',_ep);}
/* enlaces del menú añadidos después del último pegado del tema: se insertan desde aquí si el HTML pegado aún no los trae */
(function(){var pon=function(){[].forEach.call(document.querySelectorAll('a[href="/cronologia"]'),function(c){var n=c.nextElementSibling;if(n&&n.getAttribute('href')==='/muchomas')return;
 var a=document.createElement('a');a.href='/muchomas';a.textContent='Mucho más';if(c.className)a.className=c.className;c.parentNode.insertBefore(a,c.nextSibling);});};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',pon);else pon();setTimeout(pon,1500);})();

// Navidad: del 6 de diciembre (00:01) al 6 de enero (15:59), hora del lector
(function(){var d=new Date(),m=d.getMonth(),dia=d.getDate(),min=d.getHours()*60+d.getMinutes();
 var on=(m===11&&(dia>6||(dia===6&&min>=1)))||(m===0&&(dia<6||(dia===6&&min<=15*60+59)));
 if(!on)return;document.documentElement.classList.add('navidad');
 // Un lienzo por cabecera, por encima del contenido. Los copos caen y se posan sobre el filete inferior; el montón
 // crece con el tiempo que se pasa en la página (empieza de cero en cada carga) y acaba tapando logo y textos.
 var RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches,DPR=Math.min(2,window.devicePixelRatio||1),COL=2,M=[];
 var VEL=+(window.INC_NIEVE_VEL||1);
 var copo=function(e,arriba){var g=Math.random()<0.12,r=g?4+Math.random()*2.5:1.6+Math.random()*2.6;
  return {x:Math.random()*e.w,y:arriba?-8-Math.random()*e.h*0.3:Math.random()*e.h,r:r,vy:(0.28+r*0.13)*(0.8+Math.random()*0.4),fa:Math.random()*6.3,am:0.25+Math.random()*0.6,op:0.8+Math.random()*0.2};};
 var medir=function(e){var w=e.h0.clientWidth,h=e.h0.clientHeight;if(w===e.w&&h===e.h)return;
  var nc=Math.ceil(w/COL)+1,viejo=e.H,H=new Float32Array(nc);
  if(viejo&&viejo.length>1)for(var k=0;k<nc;k++)H[k]=viejo[Math.min(viejo.length-1,Math.round(k*(viejo.length-1)/(nc-1)))];
  e.w=w;e.h=h;e.H=H;e.tope=Math.max(0,h*e.frac-2);
  e.c.width=Math.max(1,Math.round(w*DPR));e.c.height=Math.max(1,Math.round(h*DPR));e.c.style.width=w+'px';e.c.style.height=h+'px';
  var n=Math.max(22,Math.min(260,Math.round(w*h/1500)));e.F=[];for(var q=0;q<n;q++)e.F.push(copo(e,false));};
 var posar=function(e,f){var H=e.H,c0=Math.round(f.x/COL),rad=Math.max(2,Math.round(f.r*1.6/COL)),a=f.r*e.ritmo*VEL;
  for(var k=-rad;k<=rad;k++){var j=c0+k;if(j<0||j>=H.length)continue;var lib=1-H[j]/(e.tope||1);if(lib<=0)continue;H[j]+=a*Math.min(1,lib*6)*0.5*(1+Math.cos(Math.PI*k/(rad+1)));}
  for(var it=0;it<2;it++)for(var j2=Math.max(0,c0-rad-6);j2<Math.min(H.length-1,c0+rad+6);j2++){var d=H[j2]-H[j2+1];if(d>0.7){H[j2]-=d*0.3;H[j2+1]+=d*0.3;}else if(d<-0.7){H[j2]-=d*0.3;H[j2+1]+=d*0.3;}}};
 var alisar=function(H){var p=H[0];for(var j=1;j<H.length-1;j++){var c=H[j];H[j]=(p+2*c+H[j+1])/4;p=c;}};
 var pintar=function(e){var x=e.x,w=e.w,h=e.h,H=e.H;x.setTransform(DPR,0,0,DPR,0,0);x.clearRect(0,0,w,h);
  for(var i=0;i<e.F.length;i++){var f=e.F[i];x.globalAlpha=f.op;x.beginPath();x.arc(f.x,f.y,f.r,0,6.2832);x.fillStyle='#fff';x.fill();x.lineWidth=0.8;x.strokeStyle='rgba(22,20,15,.38)';x.stroke();}
  x.globalAlpha=1;var mx=0;for(var j=0;j<H.length;j++)if(H[j]>mx)mx=H[j];if(mx<0.3)return;
  x.beginPath();x.moveTo(0,h);for(var j2=0;j2<H.length;j2++)x.lineTo(j2*COL,h-H[j2]);x.lineTo(w,h);x.closePath();
  var gr=x.createLinearGradient(0,h-mx,0,h);gr.addColorStop(0,'#ffffff');gr.addColorStop(1,mx>40?'#e4e9ef':'#eef1f4');x.fillStyle=gr;x.fill();
  x.beginPath();for(var j3=0;j3<H.length;j3++){if(j3)x.lineTo(j3*COL,h-H[j3]);else x.moveTo(0,h-H[j3]);}x.lineWidth=1;x.strokeStyle='rgba(22,20,15,.3)';x.stroke();};
 var paso=function(e,t){if(!e.w||e.h<20||!e.ve)return;var H=e.H,h=e.h;
  for(var i=0;i<e.F.length;i++){var f=e.F[i];f.y+=f.vy;f.x+=Math.sin(t*0.0011+f.fa)*f.am*0.35+0.06;if(f.x<-6)f.x+=e.w+12;else if(f.x>e.w+6)f.x-=e.w+12;
   var j=Math.max(0,Math.min(H.length-1,Math.round(f.x/COL)));if(f.y+f.r*0.6>=h-H[j]){posar(e,f);e.F[i]=copo(e,true);}}
  for(var j4=0;j4<H.length-1;j4++){var d4=H[j4]-H[j4+1];if(d4>1.4||d4<-1.4){H[j4]-=d4*0.25;H[j4+1]+=d4*0.25;}}
  if(++e.k%4===0)alisar(H);pintar(e);};
 var pon=function(){[].forEach.call(document.querySelectorAll('header.head,.lite-bar,.masthead'),function(h){if(h.querySelector('.nieve-nav'))return;
  var n=document.createElement('div');n.className='nieve-nav';n.setAttribute('aria-hidden','true');var c=document.createElement('canvas');n.appendChild(c);h.insertBefore(n,h.firstChild);
  var tipo=h.classList.contains('masthead')?'portada':(h.classList.contains('lite-bar')?'movil':'pagina');
  // ritmo: cuánto sube el montón por copo (portada: tapa el logo en unos 15 minutos); frac: hasta dónde puede llegar (en móvil, que no tape del todo el botón del menú)
  var e={h0:h,c:c,x:c.getContext('2d'),tipo:tipo,ritmo:tipo==='portada'?0.42:(tipo==='movil'?0.07:0.14),frac:tipo==='movil'?0.72:1,ve:true,k:0};if(!e.x)return;
  medir(e);M.push(e);if(window.IntersectionObserver)new IntersectionObserver(function(z){e.ve=z[0].isIntersecting;}).observe(h);
  if(RM&&e.w){for(var j=0;j<e.H.length;j++)e.H[j]=Math.min(e.tope,12);pintar(e);}});};
 var cuadro=0,bucle=function(t){if(!document.hidden){cuadro++;M.forEach(function(e){if(cuadro%45===0)medir(e);paso(e,t);});}requestAnimationFrame(bucle);};
 var arranca=function(){pon();if(!RM)requestAnimationFrame(bucle);};
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',arranca);else arranca();
 setTimeout(pon,1500);})();
(function(){var h=document.documentElement,v=null;try{v=localStorage.getItem('inc-version');}catch(e){}
 if(v==='completa')h.classList.remove('lite');else if(v==='lite')h.classList.add('lite');
 var sw=document.querySelector('.ver-sw');if(sw)sw.hidden=h.classList.contains('lite')||innerWidth>900;
 var m=document.getElementById('lite-menu'),bm=document.querySelector('[data-lite=menu]');
 function abre(o){if(!m)return;m.hidden=!o;if(bm)bm.setAttribute('aria-expanded',o?'true':'false');document.body.classList.toggle('lm-abierto',o);}
 document.addEventListener('click',function(e){var b=e.target.closest('[data-lite],[data-version]');
  if(!b){if(m&&!m.hidden&&e.target.closest('#lite-menu a'))abre(false);return;}
  if(b.dataset.version){try{localStorage.setItem('inc-version',b.dataset.version);}catch(x){}location.reload();return;}
  if(b.dataset.lite==='menu')abre(m.hidden);
  if(b.dataset.lite==='buscar'){abre(true);var q=document.getElementById('q-lite');if(q)q.focus();}});
 document.addEventListener('keydown',function(e){if(e.key==='Escape'&&m&&!m.hidden){abre(false);if(bm)bm.focus();}});})();

document.addEventListener('click',function(e){var b=e.target.closest('.dd-b');document.querySelectorAll('.dd').forEach(function(d){var bt=d.querySelector('.dd-b'),m=d.querySelector('.dd-m'),ab=b&&d.contains(b)?bt.getAttribute('aria-expanded')!=='true':false;bt.setAttribute('aria-expanded',ab?'true':'false');m.hidden=!ab;});});
document.addEventListener('keydown',function(e){if(e.key==='Escape')document.querySelectorAll('.dd-b[aria-expanded=true]').forEach(function(b){b.click();b.focus();});});
"""
JS_FINAL = JS_FINAL[:len(BIENVENIDA)] + 'if(!window.INC_BV){\n' + JS_FINAL[len(BIENVENIDA):] + '\n}'
page = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{block:PostTitle}}{{PostTitle}} · {{/block:PostTitle}}{{Title}}</title>
<meta name="description" content="{{MetaDescription}}">
<link rel="icon" href="https://cdn.jsdelivr.net/gh/inconsolataweb/inconsolata-datos@main/assets/marca/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="https://cdn.jsdelivr.net/gh/inconsolataweb/inconsolata-datos@main/assets/marca/favicon-32.png"><link rel="apple-touch-icon" href="https://cdn.jsdelivr.net/gh/inconsolataweb/inconsolata-datos@main/assets/marca/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" href="{{RSS}}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://cdn.jsdelivr.net">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Fraunces:ital,opsz,wght,SOFT,WONK@0,9..144,100..900,0..100,0..1;1,9..144,100..900,0..100,0..1&display=swap">
<style>{CSS}{HEAD_CSS}{MINI_CSS}{TEMAS_CSS}{LEGACY_CSS}{LB_CSS}{TCSS}{VCSS}{PCSS}{PAG_CSS}</style>
</head>
<body>
{{block:IndexPage}}<script>if(/(^[/]$|[/]index[.]html$)/.test(location.pathname))document.body.classList.add('es-portada');</script>{{/block:IndexPage}}<script>if(/[/](buscador|medios|autores|estadisticas|especiales|novedades|cronologia|muchomas)([.]html)?[/]?$/.test(location.pathname)&&!/[/]post[/]/.test(location.pathname))document.body.classList.add('es-pagina');</script>
{symbols()}{tema_symbols()}
<script>if(matchMedia('(max-width:760px)').matches)document.documentElement.classList.add('lite')</script>
<div class="page">
{LITE}{HEAD}
<div id="home"></div>
<main class="wrap">
{PERMALINK}
{LIST}
</main>
<footer>
<div class="cmyk-bar" aria-hidden="true"><span style="background:#00A0DC"></span><span style="background:#66C6EA"></span><span style="background:#E5007E"></span><span style="background:#EF66B2"></span><span style="background:#FFD400"></span><span style="background:#FFE566"></span><span style="background:#16140F"></span><span style="background:#7A766C"></span></div>
<div class="wrap foot"><span class="soft" style="font-size:56px;line-height:1">inc<span style="color:#D1006F">»</span></span><span>© inconsolata» 2011–<span id="y-now">2026</span> · un blog de Saúl Castillo<br><button type="button" class="ver-sw" data-version="lite" hidden>Ver la versión lite</button></span><span style="display:flex;gap:20px;font-weight:700;text-transform:uppercase;letter-spacing:1px"><a href="https://x.com/inconsolata">X</a><a href="{{RSS}}">RSS</a><a href="{APOYA}" style="color:var(--yellow)">Apóyanos »</a></span></div>
</footer>
</div>
{LB_HTML}
<script>{LB_JS.replace("img.onerror=function(){img.onerror=null; img.src=list[cur].src;};",'').replace('img.src=big(list[cur].src);',"img.setAttribute('s'+'rc',list[cur].src);")}</script>
<script>{JS_FINAL}</script>
{MINI_JS}
</body>
</html>
"""
# Tumblr no admite «{» sueltos en el CSS/JS que se parezcan a variables: comprobación rápida
bad = re.findall(r'\{(?:text|color|font|image|lang|select):|\{[A-Z][A-Za-z0-9-]*\}', JS_FINAL)
assert not bad, bad
# Instrument Sans: solo el texto del destacado, de la ficha y del cuadro negro de los posts (el resto sigue en Archivo)
page = page.replace("fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&", "fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Instrument+Sans:ital,wdth,wght@0,75..100,400..700;1,75..100,400..700&")
open(OUT, 'w').write(page)
print('ok', round(len(page.encode()) / 1024), 'KB')

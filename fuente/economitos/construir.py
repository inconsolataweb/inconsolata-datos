#!/usr/bin/env python3
"""Economitos: monta economitos/index.html en la rama «especiales» a partir de tpl.html y datos.json.
Uso: python3 construir.py <carpeta de la rama especiales> [carpeta con las imágenes de la entrega nueva]
Las imágenes de cada entrega van en economitos/<id>/ (gNN.jpg minigráficos, mNN.jpg minimapas)."""
import json, sys, os, shutil
H = os.path.dirname(os.path.abspath(__file__))
dest = os.path.join(sys.argv[1], 'economitos')
os.makedirs(dest, exist_ok=True)
D = json.load(open(os.path.join(H, 'datos.json')))
if len(sys.argv) > 2:
    e = D['entregas'][0]; od = os.path.join(dest, e['id']); os.makedirs(od, exist_ok=True)
    for p in e['pz']:
        shutil.copy(os.path.join(sys.argv[2], p['f']), os.path.join(od, p['f']))
t = open(os.path.join(H, 'tpl.html')).read().replace('%%DATA%%', json.dumps(D, ensure_ascii=False, separators=(',', ':')))
open(os.path.join(dest, 'index.html'), 'w').write(t)
print('ok', dest)

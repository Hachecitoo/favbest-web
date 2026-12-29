#!/usr/bin/env python3
"""Genera en/index.html y fr/index.html a partir de index.html (español).
Uso: python3 i18n/build.py   (desde la raíz del repo; ejecutarlo tras cada cambio en index.html)"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from traducciones import T
src = open('index.html', encoding='utf-8').read()
for idx, lang in ((1, 'en'), (2, 'fr')):
    s = src
    for row in sorted(T, key=lambda r: -len(r[0])):
        s = s.replace(row[0], row[idx])
    s = s.replace('<html lang="es">', '<html lang="%s">' % lang, 1)
    s = s.replace('href="img/', 'href="../img/')
    s = s.replace(' class="on" data-l="es">ES', ' data-l="es">ES', 1)
    s = s.replace(' data-l="%s">' % lang, ' class="on" data-l="%s">' % lang, 1)
    s = s.replace('<link rel="alternate" hreflang="es"', '<link rel="canonical" href="https://favbest.es/%s/">\n<link rel="alternate" hreflang="es"' % lang, 1)
    for p in ('privacidad', 'condiciones'):  # páginas legales traducidas a mano en /en/ y /fr/
        s = s.replace('href="/%s/"' % p, 'href="/%s/%s/"' % (lang, p))
    os.makedirs(lang, exist_ok=True)
    open(os.path.join(lang, 'index.html'), 'w', encoding='utf-8').write(s)
    print(lang, 'ok')

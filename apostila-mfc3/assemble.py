#!/usr/bin/env python3
"""Monta apostila.html a partir dos fragmentos (partes fixas + caps 1-15), em ordem.
Fragmento ausente vira uma pagina-marcador, para o build parcial ainda renderizar."""
import pathlib
ROOT = pathlib.Path(__file__).parent
ORDER = [
    "parts/00-capa.html", "parts/05-sumario.html",
    "parts/10-mapa.html", "parts/15-fatos.html",
    *[f"caps/cap{n:02d}.html" for n in range(1, 16)],
    "parts/80-diverg.html", "parts/85-gabarito.html",
    "parts/90-simulado.html", "parts/95-glossario.html",
]
HEAD = ('<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="utf-8">\n'
        '<title>MFC 3 — Revisão de prova</title>\n'
        '<link rel="stylesheet" href="style.css"></head><body>\n')

def frag(rel):
    p = ROOT / rel
    if p.exists():
        return p.read_text(encoding="utf-8")
    return f'<section class="page-break"><h1 class="sec">[pendente: {rel}]</h1></section>'

out = HEAD + "\n".join(frag(r) for r in ORDER) + "\n</body></html>\n"
(ROOT / "apostila.html").write_text(out, encoding="utf-8")
missing = [r for r in ORDER if not (ROOT / r).exists()]
print(f"apostila.html montada: {len(ORDER)} partes, {len(missing)} pendentes")
if missing:
    print("  faltam:", ", ".join(missing))

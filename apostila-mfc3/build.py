#!/usr/bin/env python3
"""Renderiza a apostila (HTML+CSS paged media) em PDF via WeasyPrint.
Uso: python3 build.py sample.html sample.pdf
Depois gere PNGs de conferência:  pdftoppm -png -r 110 sample.pdf build/pg
"""
import sys, pathlib
from weasyprint import HTML

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "sample.html").resolve()
out = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "sample.pdf").resolve()
HTML(filename=str(src)).write_pdf(str(out))
print(f"OK -> {out}")

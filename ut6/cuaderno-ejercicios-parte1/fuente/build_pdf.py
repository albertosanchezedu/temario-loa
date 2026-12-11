"""Genera el PDF imprimible del cuaderno a partir de ../index.html.

Uso:  python3 build_pdf.py
Salida: ../UT6_Cuaderno_ejercicios_Parte1.pdf

Toma los bloques (<section class="block">) de la web, les aplica el estilo de los
apuntes (A4, cabecera con el personaje, pie con avatar, nombre, licencia y página)
y lo imprime con Playwright (Chromium).
"""
import base64, re, pathlib
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent
WEB = AQUI.parent / "index.html"
SALIDA = AQUI.parent / "UT6_Cuaderno_ejercicios_Parte1.pdf"

def b64(p):
    return base64.b64encode((AQUI / p).read_bytes()).decode()

html = WEB.read_text(encoding="utf-8")
bloques = re.findall(r'<section class="block".*?</section>', html, flags=re.S)
cuerpo = "\n".join(bloques)

CSS = f"""
@font-face{{font-family:Bricolage;font-weight:700;src:url(fonts/bricolage-grotesque-latin-700-normal.woff2)}}
@font-face{{font-family:Bricolage;font-weight:800;src:url(fonts/bricolage-grotesque-latin-800-normal.woff2)}}
@font-face{{font-family:InterW;font-weight:400;src:url(fonts/inter-latin-400-normal.woff2)}}
@font-face{{font-family:InterW;font-weight:600;src:url(fonts/inter-latin-600-normal.woff2)}}
@font-face{{font-family:InterW;font-weight:700;src:url(fonts/inter-latin-700-normal.woff2)}}
@font-face{{font-family:InterW;font-weight:800;src:url(fonts/inter-latin-800-normal.woff2)}}
:root{{--orange:#e0712a;--navy:#2f4fa3;--green:#4f8a4c;--purple:#7d5fc9;--pink:#c4566f;--text:#1c1c1f;--muted:#5d5d66}}
@page{{size:A4;margin:16mm 17mm 22mm}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;font-family:InterW,Inter,sans-serif;font-size:10.6pt;line-height:1.5;color:var(--text)}}
h1,h2,h3,p,ol{{margin:0;padding:0}}
.top{{display:grid;grid-template-columns:1fr auto;align-items:end;gap:10mm;border-bottom:1px solid #1c1c1f1f;padding-bottom:3mm;margin-bottom:6mm}}
.top .u{{font:700 15pt/1.2 Bricolage,sans-serif;color:#2f2f35}}
.top h1{{font:800 34pt/1.02 Bricolage,sans-serif;letter-spacing:-.02em;color:var(--orange);margin:1.5mm 0 2mm}}
.top .s{{color:var(--muted);font-size:10.5pt}}
.top img{{width:31mm;display:block;margin-bottom:-3mm}}
.intro{{background:#f6f5f1;border-radius:3mm;padding:3mm 4mm;font-size:9.6pt;color:#2f2f35;margin-bottom:5mm}}
.block{{margin-top:7mm}}
.block:first-of-type{{margin-top:0}}
.bh{{display:flex;align-items:baseline;gap:3mm;margin-bottom:3.5mm;break-after:avoid}}
.bn{{font:800 9pt/1 InterW,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:var(--cc)}}
.bn::before{{content:"Bloque "}}
.bh h2{{font:700 17pt/1.15 Bricolage,sans-serif;color:#2f2f35}}
.case{{border-left:3px solid var(--cc);background:color-mix(in srgb,var(--cc) 6%,white);border-radius:0 2mm 2mm 0;padding:3mm 4.5mm 3.5mm;margin-bottom:4mm;break-inside:avoid}}
.cn{{display:inline;font:600 10.6pt/1.3 InterW,sans-serif;color:color-mix(in srgb,var(--cc) 85%,black)}}
.case h3{{display:inline;font:600 10.6pt/1.3 InterW,sans-serif;color:color-mix(in srgb,var(--cc) 85%,black)}}
.case h3::before{{content:" · "}}
.cn+p{{margin-top:0}}
.case p{{margin-top:1.5mm}}
.case .cn+h3+p,.case .cn+p{{margin-top:1.5mm}}
.ex{{background:#fff;border:1px solid color-mix(in srgb,var(--cc) 30%,transparent);border-left:3px solid var(--cc)}}
.ex .cn::before{{content:""}}
.q{{list-style:none;margin-top:1.8mm;display:grid;gap:.8mm}}
.q li{{display:grid;grid-template-columns:6mm 1fr}}
.q li b{{font-weight:700;color:color-mix(in srgb,var(--cc) 85%,black)}}
.q li b::after{{content:")"}}
.q.row{{grid-template-columns:repeat(5,auto);justify-content:start;column-gap:8mm}}
.tw{{margin-top:2.5mm}}
table{{border-collapse:collapse;width:100%;font-size:9.4pt;background:#fff}}
th,td{{border:1px solid #1c1c1f26;padding:1.4mm 2mm;text-align:center}}
th{{background:#e9e7e2;font-weight:700}}
td:first-child,th:first-child{{text-align:left;font-weight:700;background:#f3f1ec}}
"""

PIE = f"""
<div style="width:100%;padding:0 17mm;font-family:Inter,sans-serif;-webkit-print-color-adjust:exact">
 <div style="display:flex;align-items:center;gap:8px;border:1px solid #1c1c1f22;border-radius:999px;padding:4px 14px 4px 4px;box-shadow:0 1px 3px #1c1c1f1a">
  <img src="data:image/png;base64,{b64('avatar-mini.png')}" style="width:22px;height:22px;border-radius:50%">
  <span style="font-size:8.5px;font-weight:700;color:#1c1c1f">Alberto Sánchez Cabanillas</span>
  <span style="font-size:8px;color:#5d5d66;margin-left:6px">Docente de Comercio y Marketing</span>
  <span style="margin-left:auto;font-size:7.5px;color:#5d5d66">CC BY-NC-ND 4.0</span>
  <span class="pageNumber" style="font-size:10px;color:#1c1c1f;margin-left:10px"></span>
 </div>
</div>"""

doc = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<header class="top"><div><p class="u">Unidad de trabajo 6 · Parte 1</p><h1>Cuaderno de ejercicios.</h1>
<p class="s">Logística de Aprovisionamiento · Gestión de stocks</p></div>
<img src="alberto-print.png" alt=""></header>
{cuerpo}
</body></html>"""

tmp = AQUI / "_print.html"
tmp.write_text(doc, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto(tmp.as_uri())
    pg.wait_for_timeout(500)
    pg.pdf(path=str(SALIDA), format="A4", print_background=True, prefer_css_page_size=True,
           display_header_footer=True, header_template="<span></span>", footer_template=PIE)
    b.close()
tmp.unlink()
print("PDF:", SALIDA)

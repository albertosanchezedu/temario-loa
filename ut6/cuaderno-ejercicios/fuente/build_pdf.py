"""Genera el PDF imprimible del cuaderno a partir de ../index.html.

Uso:  python3 build_pdf.py
Salida: ../UT6_Cuaderno_ejercicios.pdf

Toma los bloques (<section class="block">) de la web, les aplica el estilo de los
apuntes (A4, cabecera con el personaje, pie con avatar, nombre, licencia y página)
y lo imprime con Playwright (Chromium).
"""
import base64, re, pathlib
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent
WEB = AQUI.parent / "index.html"
SALIDA = AQUI.parent / "UT6_Cuaderno_ejercicios.pdf"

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
@page{{size:A4;margin:20mm 20mm 30mm}}
@page :first{{margin-top:17mm}}
*{{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;font-family:InterW,Inter,sans-serif;font-size:11pt;line-height:1.47;color:#2a2a2f}}
h1,h2,h3,p,ol{{margin:0;padding:0}}
.top{{display:grid;grid-template-columns:1fr auto;align-items:end;gap:6mm;border-bottom:1px solid #1c1c1f1f;padding-bottom:0;margin-bottom:6mm}}
.top>div{{padding-bottom:3mm}}
.top .u{{font:700 15pt/1.2 Bricolage,sans-serif;color:#2f2f35}}
.top h1{{font:800 40pt/1.02 Bricolage,sans-serif;letter-spacing:-.02em;color:#e06a1c;margin:.5mm 0 2mm;white-space:nowrap}}
.top .s{{color:#5d5d66;font-size:11pt}}
.top img{{width:31mm;display:block}}
.intro{{background:#f6f5f1;border-radius:3mm;padding:3mm 4mm;font-size:9.6pt;color:#2f2f35;margin-bottom:5mm}}
.block{{margin-top:7mm}}
.block:first-of-type{{margin-top:0}}
.bh{{display:block;margin-bottom:3.5mm;break-inside:avoid;break-after:avoid}}
.bn{{display:block;font:600 7.5pt/1.2 InterW,sans-serif;letter-spacing:.32em;text-transform:uppercase;color:#c95a12;margin-bottom:1mm}}
.bn::before{{content:"Bloque "}}
.bh h2{{font:700 18pt/1.2 Bricolage,sans-serif;color:#2a2a2f}}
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
table{{border-collapse:collapse;width:100%;font-size:10pt;background:#fff}}
th,td{{border:1px solid #1c1c1f26;padding:1.4mm 2mm;text-align:center}}
th{{background:#e9e7e2;font-weight:700}}
td:first-child,th:first-child{{text-align:left;font-weight:700;background:#f3f1ec}}
"""



doc = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<header class="top"><div><p class="u">Unidad de trabajo 6</p><h1>Cuaderno<br>de ejercicios.</h1>
<p class="s">Logística de Aprovisionamiento</p></div>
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
    pg.pdf(path=str(SALIDA), format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
tmp.unlink()

# Cabecera y pie idénticos a los de los apuntes: misma imagen de la píldora, mismas
# letras, tamaños, colores y la posición exacta de cada carácter (pie_apuntes.json,
# sacado del PDF original de la UT6).
import json, pymupdf
F = AQUI / "fonts"
FUENTES = {"bri": F / "BricolageGrotesque-SemiBold-12pt.ttf", "int": F / "Inter-Regular.otf", "ints": F / "Inter-SemiBold.otf"}
M = json.loads((AQUI / "pie_apuntes.json").read_text(encoding="utf-8"))
def rgb(h): return tuple(int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
def pinta(pg, linea, dx=0.0):
    for c, x in linea["chars"]:
        if c.strip():
            pg.insert_text((x + dx, linea["y"]), c, fontname=linea["font"], fontfile=str(FUENTES[linea["font"]]),
                           fontsize=linea["size"], color=rgb(linea["color"]))
doc = pymupdf.open(str(SALIDA))
num = M["num"]; inter = pymupdf.Font(fontfile=str(FUENTES["int"]))
pie = (AQUI / "pie-apuntes.png").read_bytes()
for i, pg in enumerate(doc, start=1):
    pg.insert_image(pymupdf.Rect(53.35, 790.55, 542.35, 824.30), stream=pie)
    pinta(pg, M["nombre"]); pinta(pg, M["cargo"])
    n = str(i); xn = num["right"] - inter.text_length(n, num["size"])
    pg.insert_text((xn, num["y"]), n, fontname="int", fontfile=str(FUENTES["int"]), fontsize=num["size"], color=rgb(num["color"]))
    pinta(pg, M["cc"], dx=xn - num["cc_gap"])
    if i > 1:
        pinta(pg, M["cab1"]); pinta(pg, M["cab2"])
doc.subset_fonts()
doc.save(str(SALIDA) + ".tmp", garbage=4, deflate=True); doc.close()
pathlib.Path(str(SALIDA) + ".tmp").replace(SALIDA)
print("PDF:", SALIDA)

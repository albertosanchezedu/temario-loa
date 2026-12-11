# Temario · Logística de Aprovisionamiento

Materiales de cada unidad de trabajo, publicados con GitHub Pages para insertarlos en Moodle.

## Activar Pages
Settings → Pages → Source: **Deploy from a branch** → Branch: `main` / `/ (root)` → Save.

La web queda en `https://albertosanchezedu.github.io/temario-loa/`.

## Estructura
```
index.html                         Índice del temario
img/                               Imágenes comunes (personaje de Alberto)
ut6/cuaderno-ejercicios-parte1/    UT6 · Gestión de stocks · Cuaderno de ejercicios (parte 1)
```

## Meterlo en un libro de Moodle
Moodle quita los estilos al pegar HTML, así que se inserta con un iframe (Código fuente del capítulo):

```html
<iframe src="https://albertosanchezedu.github.io/temario-loa/ut6/cuaderno-ejercicios-parte1/index.html"
  title="UT6 · Cuaderno de ejercicios" style="width:100%;height:92vh;border:0;border-radius:28px;display:block;"></iframe>
```

## Añadir un material nuevo
Crear `utX/<nombre>/index.html`, enlazarlo en `index.html` y hacer push a `main`. Se actualiza solo en Moodle.

---
Alberto Sánchez Cabanillas · Docente de Comercio y Marketing · CC BY-NC-ND 4.0

## PDF imprimible
Cada cuaderno tiene su PDF (estilo de los apuntes) junto a su `index.html`, y el botón «Descargar PDF» de la cabecera lo enlaza.
Si cambias los enunciados en `index.html`, regenera el PDF:

```
cd ut6/cuaderno-ejercicios-parte1/fuente && python3 build_pdf.py
```
(Necesita Python con Playwright: `pip install playwright && playwright install chromium`.)

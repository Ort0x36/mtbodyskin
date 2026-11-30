"""Recorta e converte as fotos reais (docs/) para site/img/ em JPG progressivo q84.
Fontes: frames dos reels do Instagram (@mt.bymichelletaguti e collabs com @anapaula.diaries) e fotos do Treatwell dela.
Uso: python3 assets-src/prep_img.py  (dentro de site/)"""
import pathlib
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; DOCS = HERE.parent.parent / "docs"; OUT = HERE.parent / "img"
F, T = DOCS / "frames", DOCS / "treatwell"
JOBS = [  # (origem, caixa de recorte ou None, largura final, saída)
 (F / "08-18.8.jpg", (40, 170, 720, 1190), 680, "michelle-porta.jpg"),
 (F / "01-10.5.jpg", (0, 40, 720, 940), 720, "michelle.jpg"),
 (F / "08-26.5.jpg", (0, 80, 720, 980), 720, "atendimento.jpg"),
 (F / "08-34.5.jpg", (0, 80, 720, 980), 720, "atendimento-2.jpg"),
 (F / "11-17.2.jpg", (0, 0, 720, 900), 720, "facial.jpg"),
 (F / "11-12.5.jpg", (0, 60, 720, 960), 720, "estudio-prateleira.jpg"),
 (F / "08-19.5.jpg", (0, 330, 720, 1230), 720, "sala-5.jpg"),
 (F / "08-5.5.jpg", (0, 40, 720, 940), 720, "igreja.jpg"),
 (F / "08-10.4.jpg", (0, 120, 720, 1020), 720, "placa-al.jpg"),
 (F / "08-12.5.jpg", (0, 0, 720, 440), 720, "porta-5.jpg"),
 (DOCS / "ig" / "07.jpg", (0, 60, 360, 510), 360, "radiofrequencia.jpg"),
 (T / "img-01-82532121.jpg", None, 720, "sala-vela.jpg"),
 (T / "img-02-e4133359.jpg", None, 720, "sala-dia.jpg"),
 (T / "img-03-740fce55.jpg", None, 720, "cha.jpg"),
]
for src, box, w, name in JOBS:
    im = Image.open(src).convert("RGB")
    if box: im = im.crop(box)
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(OUT / name, "JPEG", quality=84, progressive=True, optimize=True)
    print(name, im.size, (OUT / name).stat().st_size // 1024, "KB")

"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600&family=Prata&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:linear-gradient(180deg,#FBF8F1,#EDE7DB);font-family:"Be Vietnam Pro",sans-serif;color:#161412;position:relative}}
.txt{{position:absolute;left:70px;top:62px;width:640px}}
.mono{{width:190px;height:auto;display:block}}
h1{{font-family:Prata,serif;font-weight:400;font-size:46px;letter-spacing:.09em;margin-top:22px;line-height:1.1}}
.by{{font-size:18px;letter-spacing:.2em;text-transform:uppercase;color:#655C51;margin-top:8px}}
.frase{{font-size:29px;line-height:1.35;margin-top:30px;color:#3B362F;max-width:600px}}
.selos{{display:flex;gap:14px;margin-top:34px}}
.selos span{{background:#fff;border:1px solid rgba(22,20,18,.14);border-radius:16px;padding:12px 18px;font-size:20px;font-weight:500}}
.selos b{{font-family:Prata,serif;font-weight:400;font-size:26px;margin-right:6px}}
.arco{{position:absolute;right:80px;top:46px;width:360px;height:540px;border-radius:999px 999px 26px 26px;overflow:hidden;box-shadow:0 30px 50px -30px rgba(60,40,20,.6)}}
.arco img{{width:100%;height:100%;object-fit:cover;object-position:50% 20%}}
.linha{{position:absolute;right:62px;top:34px;width:360px;height:540px;border:2px solid #B8977F;border-radius:999px 999px 30px 30px}}
.swash{{position:absolute;right:250px;top:20px;width:330px}}
.swash path{{fill:none;stroke:#161412;stroke-width:2.4;stroke-linecap:round}}
</style></head><body>
<div class="txt"><svg class="mono" viewBox="0 0 100 59.4"><path fill="#161412" fill-rule="evenodd" d="M55.6 58.3C51.3 57.7 48.2 56 44.6 52.6C39.9 48.1 37.8 44.5 31.2 29.6C26.3 18.4 24.6 15.3 22.4 12.7L21.9 12.1L21.9 25C21.9 33.7 21.9 38.1 22 38.6C22.5 40.9 24 42.7 26.1 43.7L27.3 44.3L24.6 44.3C23.1 44.4 20.7 44.4 19.2 44.3L16.5 44.3L17.5 43.8C18.8 43.1 19.7 42.2 20.3 40.9C21.3 38.9 21.2 39.4 21.2 24.8L21.2 11.5L20.7 10.7C17.8 6.8 13.9 4 10.3 3.1C8.7 2.7 5.9 2.8 3.5 3.3C2.3 3.6 2 3.6 1.9 3.4C1.7 3.1 1.9 3 3.7 2.7C5.7 2.2 9.8 2.1 12 2.3C15.7 2.8 18.8 3.8 21.7 5.6C28.7 9.9 33.4 16.4 39.3 30.1C39.7 31 40.1 31.8 40.2 31.9C40.3 32.1 51.8 9.9 51.7 9.7C51.6 9.6 51 9.5 50.3 9.5C47.8 9.3 44.8 8.5 42.4 7.3C40.2 6.3 38.1 4.7 38.4 4.2C38.5 4 38.7 4.1 39.3 4.6C42.9 7.6 47.6 9 53.3 8.7C56.9 8.5 59.5 7.9 68.1 5.3C71.2 4.4 74.4 3.4 75.3 3.2C83.2 1.2 90.4 2.1 95.2 5.6C96.4 6.5 98.2 8.4 98 8.6C97.8 8.9 97.4 8.7 96.8 8C94.8 5.3 90.9 3.9 85.5 3.9C81.6 3.9 78.9 4.4 69.5 7C63.8 8.5 62 9 59.6 9.3L58 9.5L59.4 9.5L60.7 9.5L60 10C59.1 10.6 58.5 11.2 58.2 12.2C57.8 13.4 57.7 39.9 58.2 41.3C58.5 42.5 59.2 43.5 60 43.9L60.7 44.3L59.2 44.4L57.8 44.5L58.3 44.9C58.6 45.2 59 45.5 59.1 45.6C59.4 45.7 58.3 45.8 55 45.8L50.6 45.8L51.2 45.4C52.6 44.5 52.5 44.4 50 44.4C48.3 44.4 47.9 44.3 48.2 44.2C48.9 43.7 49.8 42.8 50 42.3C50.8 40.6 50.8 40 50.7 26.1L50.7 13.1L45.6 22.8L40.4 32.5L41.2 34.7C41.7 35.8 42.4 37.9 42.9 39.3C47 50.2 51.1 56.1 55.9 57.5C56.8 57.8 57.3 57.9 59.3 57.9C61.5 57.9 61.7 57.9 61.7 58.1C61.7 58.6 58.2 58.8 55.6 58.3Z"/></svg>
<h1>BODY &amp; SKIN</h1><p class="by">by Michelle Taguti</p>
<p class="frase">Facials, body treatments and massages in a women-only studio on St Andrew's Street, Dublin 2.</p>
<div class="selos"><span><b>5.0</b>Google</span><span><b>5.0</b>74 reviews on Treatwell</span></div></div>
<div class="linha"></div><div class="arco"><img src="{IMG}/michelle-porta.jpg"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")

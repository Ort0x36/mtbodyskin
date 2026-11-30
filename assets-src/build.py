"""Gera ../index.html, favicon.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://mtbodyskin.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo redesenhado em vetor (SVG) a partir do logo real da loja. Nunca recortar imagem do Instagram.
# Monograma "MT" traçado (pypotrace) do logo do cardápio no Canva em 7x: docs/canva/logo7x.png.
MONO_D = "M55.6 58.3C51.3 57.7 48.2 56 44.6 52.6C39.9 48.1 37.8 44.5 31.2 29.6C26.3 18.4 24.6 15.3 22.4 12.7L21.9 12.1L21.9 25C21.9 33.7 21.9 38.1 22 38.6C22.5 40.9 24 42.7 26.1 43.7L27.3 44.3L24.6 44.3C23.1 44.4 20.7 44.4 19.2 44.3L16.5 44.3L17.5 43.8C18.8 43.1 19.7 42.2 20.3 40.9C21.3 38.9 21.2 39.4 21.2 24.8L21.2 11.5L20.7 10.7C17.8 6.8 13.9 4 10.3 3.1C8.7 2.7 5.9 2.8 3.5 3.3C2.3 3.6 2 3.6 1.9 3.4C1.7 3.1 1.9 3 3.7 2.7C5.7 2.2 9.8 2.1 12 2.3C15.7 2.8 18.8 3.8 21.7 5.6C28.7 9.9 33.4 16.4 39.3 30.1C39.7 31 40.1 31.8 40.2 31.9C40.3 32.1 51.8 9.9 51.7 9.7C51.6 9.6 51 9.5 50.3 9.5C47.8 9.3 44.8 8.5 42.4 7.3C40.2 6.3 38.1 4.7 38.4 4.2C38.5 4 38.7 4.1 39.3 4.6C42.9 7.6 47.6 9 53.3 8.7C56.9 8.5 59.5 7.9 68.1 5.3C71.2 4.4 74.4 3.4 75.3 3.2C83.2 1.2 90.4 2.1 95.2 5.6C96.4 6.5 98.2 8.4 98 8.6C97.8 8.9 97.4 8.7 96.8 8C94.8 5.3 90.9 3.9 85.5 3.9C81.6 3.9 78.9 4.4 69.5 7C63.8 8.5 62 9 59.6 9.3L58 9.5L59.4 9.5L60.7 9.5L60 10C59.1 10.6 58.5 11.2 58.2 12.2C57.8 13.4 57.7 39.9 58.2 41.3C58.5 42.5 59.2 43.5 60 43.9L60.7 44.3L59.2 44.4L57.8 44.5L58.3 44.9C58.6 45.2 59 45.5 59.1 45.6C59.4 45.7 58.3 45.8 55 45.8L50.6 45.8L51.2 45.4C52.6 44.5 52.5 44.4 50 44.4C48.3 44.4 47.9 44.3 48.2 44.2C48.9 43.7 49.8 42.8 50 42.3C50.8 40.6 50.8 40 50.7 26.1L50.7 13.1L45.6 22.8L40.4 32.5L41.2 34.7C41.7 35.8 42.4 37.9 42.9 39.3C47 50.2 51.1 56.1 55.9 57.5C56.8 57.8 57.3 57.9 59.3 57.9C61.5 57.9 61.7 57.9 61.7 58.1C61.7 58.6 58.2 58.8 55.6 58.3Z"
MARCA = '<svg viewBox="0 0 100 59.4" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="' + MONO_D + '"/></svg>'
FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 -32 124 124"><rect x="-12" y="-32" width="124" height="124" rx="26" fill="#F8F5EE"/>'
           '<path fill="#161412" fill-rule="evenodd" d="' + MONO_D + '"/></svg>')
LOGO = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-20 -6 140 100"><path fill="#161412" fill-rule="evenodd" d="' + MONO_D + '"/>'
        '<text x="50" y="76" text-anchor="middle" font-family="Prata, Georgia, serif" font-size="13" letter-spacing="1" fill="#161412">BODY &amp; SKIN</text>'
        '<text x="50" y="88" text-anchor="middle" font-family="Be Vietnam Pro, Arial, sans-serif" font-size="5.6" letter-spacing=".6" fill="#161412">BY MICHELLE TAGUTI</text></svg>')

I = {
 "MARCA": MARCA,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(FAVICON, encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(LOGO, encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")

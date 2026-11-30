# MT Body & Skin (Michelle Taguti) · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py` gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - No `build.py` ficam `SITE`, `OG_VER` e `PREVIEW` (noindex ligado na prévia).
  - O logo é o monograma "MT" traçado com pypotrace do logo do cardápio no Canva, capturado em 7x (`docs/canva/logo7x.png`), na variável `MONO_D`. "BODY & SKIN" usa Prata e "by Michelle Taguti" usa Be Vietnam Pro.
- `python3 assets-src/make_og.py` gera `og-image.jpg` (1200x630).
- `python3 assets-src/prep_img.py` recorta as fotos de `docs/` para `img/`.
- `WHATSAPP_NUMBER` fica no começo do `<script>`, em `assets-src/index.src.html`.
  - Na prévia ele fica vazio.
  - O número de agendamento que ela divulga (bio, bio.site, Canva, legendas) é +353 85 789 2326, que vira `353857892326`.
- Horário (`HORARIO` no script): o do Treatwell dela, terça a sexta 9h às 19h, sábado 9h às 17h.
  - Para testar, use `index.html?t=19:30&d=6` (hora e dia da semana, 0 = domingo).
- Cardápio e montador (objeto `T` no script):
  - preços e pacotes do "Treatments Menu" do Canva da bio;
  - descrições do carrossel "Service Menu" do Instagram;
  - objetivos e sugestões em `OBJ`;
  - `av: true` marca os tratamentos em que o cardápio dela recomenda avaliação antes (liga a consulta de €30 sozinho);
  - `contra: true` marca o peeling herbal, com as contraindicações do post dela.
- Fotos (`img/`):
  - frames dos reels do @mt.bymichelletaguti, inclusive as collabs com a cliente @anapaula.diaries (caminho até a Room 5, atendimento, limpeza de pele);
  - capa de reel da grade (radiofrequência);
  - 3 fotos da página dela no Treatwell (sala com vela, sala de dia, bandeja de chá).

  Nenhuma criança, nenhum banco de imagem.

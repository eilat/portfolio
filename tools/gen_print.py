"""Build the Print & digital page (print-digital/index.html).

Each project is a folder in assets/print/<id>/ with its images (01.jpg, 02.jpg, ...).
The first image is the tile cover. Add a project by adding a folder and an entry to
ITEMS below, then run:  python3 tools/gen_print.py .
A project with one image and one with many work the same way: the tile opens the
project popup (split on desktop, a sheet from below on mobile) with all its images.
"""
import html, json, os, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
e = html.escape
V = '20261220a'
IMG = ('.jpg', '.jpeg', '.png', '.webp', '.gif')

# title, tag (field · kind), role line, and a few short points. Fill in from Eilat's words.
ITEMS = [
    # dict(id='folder-name', title='', domain='', role='', bullets=[]),
    dict(id='plants-heal', title='Plants Heal', live='https://plants-heal.com/en/home', domain='Branding · Print · Web',
         role='Branding, visual language, print and website design',
         bullets=['Branding and visual language.',
                  'Business cards and product stickers.',
                  'Design and layout of a recipe booklet and a workshop workbook.',
                  'Website design.']),
    dict(id='michal-levin', title='Michal Levin', domain='Rebranding · Packaging',
         role='Rebranding, new product lines and seasonal packaging',
         bullets=['Rebranding and design for new product lines.',
                  'Seasonal themed gift boxes.',
                  'Labels and boxes for the products inside them.']),
    dict(id='meshek-52', title='Meshek 52', domain='Branding · Labels · Print',
         role='Logo, product labels and business cards for a family farm',
         bullets=['A logo and visual language for three product lines: olive oil, honey and garden plants.',
                  'Labels for olive oil tins, honey jars and plant pots.',
                  'Business cards for each product line.']),
]

def images(pid):
    d = f'{ROOT}/assets/print/{pid}'
    return sorted(f for f in os.listdir(d) if f.lower().endswith(IMG) and not f.startswith('thumb')) if os.path.isdir(d) else []

data, tiles = [], []
for it in ITEMS:
    imgs = images(it['id'])
    if not imgs:
        print('skip, no images:', it['id']); continue
    data.append(dict(id=it['id'], title=it['title'], domain=it.get('domain', ''), role=it.get('role', ''),
                     bullets=it.get('bullets', []), images=imgs, phone=False, live=it.get('live')))
    cover = 'thumb.jpg' if os.path.exists(f'{ROOT}/assets/print/{it["id"]}/thumb.jpg') else imgs[0]
    count = f' · {len(imgs)} images' if len(imgs) > 1 else ''
    tiles.append(f'''      <button class="more-item reveal" type="button" data-project="{e(it['id'])}" data-cursor="take a look">
        <span class="more-media"><img src="../assets/print/{e(it['id'])}/{e(cover)}" alt="" loading="lazy"></span>
        <span class="more-info"><strong>{e(it['title'])}</strong><span>{e(it.get('domain', ''))}{count}</span></span>
      </button>''')

NL = '\n'
page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Print &amp; digital · Eilat Brayer</title>
  <meta name="description" content="Branding, campaigns and print by Eilat Brayer. Where she started, and what she still enjoys.">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Print &amp; digital · Eilat Brayer">
  <meta property="og:description" content="Branding, campaigns and print. Where I started, and what I still enjoy.">
  <meta property="og:url" content="https://eilatbrayer.com/print-digital/">
  <link rel="canonical" href="https://eilatbrayer.com/print-digital/">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@1&family=Manrope:wght@300;400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../css/style.css?v={V}">
</head>
<body class="pd-page">
  <canvas class="shape-canvas" aria-hidden="true"></canvas>
  <header class="site-header">
    <a class="back" href="../#work"><span aria-hidden="true">←</span> Back home</a>
    <nav class="tabs" aria-label="Main">
      <a href="../#work">Work</a>
      <a href="../#about">About</a>
      <a href="../#cv">CV</a>
      <a href="../#contact">Contact</a>
    </nav>
    <div class="talk-wrap">
      <button class="talk" type="button" aria-expanded="false" aria-controls="talk-panel" data-cursor="say hi">Let’s talk</button>
    </div>
  </header>

  <nav class="float-nav" aria-label="Quick navigation" inert>
    <a class="back" href="../#work"><span aria-hidden="true">←</span> Home</a>
    <div class="tabs">
      <a href="../#work">Work</a>
      <a href="../#about">About</a>
      <a href="../#cv">CV</a>
      <a href="../#contact">Contact</a>
    </div>
    <button class="talk" type="button" aria-expanded="false" aria-controls="talk-panel" data-cursor="say hi">Let’s talk</button>
  </nav>

  <div class="talk-panel" id="talk-panel">
    <p>Pick whatever feels easiest.</p>
    <a class="pill" href="https://wa.me/972524263616?text=Hi%20Eilat%2C%20I%20saw%20your%20portfolio%20and%20would%20love%20to%20talk." target="_blank" rel="noopener" data-cursor="fastest reply"><span><span class="ico"></span> WhatsApp</span><span>↗</span></a>
    <a class="pill nude" href="https://www.linkedin.com/in/eilat-brayer-48146722/" target="_blank" rel="noopener" data-cursor="let’s connect"><span><span class="ico"></span> LinkedIn</span><span>↗</span></a>
    <button class="pill" type="button" data-copy="eilatbrayer@gmail.com" data-cursor="click to copy"><span><span class="ico"></span> Email</span><span>eilatbrayer@gmail.com</span></button>
  </div>

  <main id="top">
    <section class="section pd-hero">
      <div class="inner">
        <div class="section-head big-head">
          <span class="head-tag nude">A different side of me</span>
          <h1 class="split">Print &amp;<br>digital</h1>
        </div>
        <p class="pd-intro reveal">Branding, campaigns and print. Where I started, and what I still enjoy.</p>
      </div>
    </section>

    <section class="pd-work">
      <div class="inner">
        <div class="more-list pd-list" aria-label="Print and digital work">
{NL.join(tiles)}
        </div>
        <script type="application/json" id="more-work-data" data-root="../assets/print/">{json.dumps(data, ensure_ascii=False)}</script>
        <a class="pd-back pill nude" href="../#work" data-cursor="back to products">Back to the product work <span aria-hidden="true">→</span></a>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <span>© <span data-year>2026</span> Eilat Brayer</span>
    <a href="#top" data-cursor="up we go">Back to top ↑</a>
  </footer>

  <script src="../js/main.js?v={V}" defer></script>
  <script data-goatcounter="https://eilat.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</body>
</html>
'''
os.makedirs(f'{ROOT}/print-digital', exist_ok=True)
open(f'{ROOT}/print-digital/index.html', 'w').write(page)
print('built', len(data), 'projects')

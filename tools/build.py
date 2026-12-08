"""Builds both design versions of the S&R Bau site and the start page that links them.

  /niro/    version Niro   (tools/build_niro.py)
  /solvra/  version Solvra (tools/build_solvra.py)
  /index.html  picks a version

Run from the repo root:  python tools/build.py
"""
import runpy
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

for v in ('niro', 'solvra'):
    runpy.run_path(str(HERE / f'build_{v}.py'), run_name='__main__')

VERSIONS = [
    ('niro', 'Version Niro', 'Dunkles Layout in Anthrazit mit Markenblau – ruhig, edel, viel Fotografie.', 'niro.jpg'),
    ('solvra', 'Version Solvra', 'Helles Layout mit Markenblau und Sonnengelb – freundlich, verspielt, viele Details.', 'solvra.jpg'),
]
cards = ''.join(f'''<a class="v" href="{v}/index.html">
  <img src="assets/img/versions/{shot}" alt="Startseite {name}" width="1440" height="900">
  <span><b>{name}</b>{text}</span>
</a>''' for v, name, text, shot in VERSIONS)

(ROOT / 'index.html').write_text(f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>S&amp;R Bau GmbH – Website-Entwürfe</title>
<meta name="robots" content="noindex">
<link rel="icon" type="image/png" href="assets/img/brand/favicon.png">
<style>
@font-face {{ font-family: 'Jakarta'; src: url('assets/fonts/jakarta-latin.woff2') format('woff2'); font-weight: 300 700; font-display: swap; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; min-height: 100vh; background: #121418; color: #fff; font: 16px/1.6 'Jakarta', system-ui, sans-serif; display: grid; place-items: center; padding: 48px 20px; }}
main {{ width: min(100%, 1100px); }}
header {{ display: flex; align-items: center; gap: 14px; margin-bottom: 34px; }}
header img {{ width: 56px; height: auto; }}
h1 {{ margin: 0; font-size: clamp(26px, 4vw, 40px); font-weight: 600; letter-spacing: -.02em; }}
p {{ margin: 4px 0 0; color: #a3aab6; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }}
.v {{ display: block; background: #1b1e24; border: 1px solid #2e333c; border-radius: 18px; overflow: hidden; text-decoration: none; color: inherit; transition: transform .4s, border-color .3s; }}
.v:hover {{ transform: translateY(-4px); border-color: #1fb0ff; }}
.v:focus-visible {{ outline: 2px solid #1fb0ff; outline-offset: 3px; }}
.v img {{ display: block; width: 100%; height: auto; aspect-ratio: 16 / 10; object-fit: cover; object-position: top; }}
.v span {{ display: block; padding: 20px 22px 24px; color: #a3aab6; }}
.v b {{ display: block; color: #fff; font-size: 20px; margin-bottom: 4px; }}
.credit {{ margin-top: 34px; text-align: center; font-size: 14px; }}
.naktz {{ display: inline-flex; align-items: center; gap: 10px; min-height: 44px; color: #a3aab6; text-decoration: none; }}
.naktz img {{ display: block; height: 22px; width: auto; transition: opacity .2s; }}
.naktz:hover img {{ opacity: .8; }}
@media (max-width: 700px) {{ .grid {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<main>
  <header><img src="assets/img/brand/mark.png" alt="" width="240" height="168"><div><h1>S&amp;R Bau GmbH – Website-Entwürfe</h1><p>Zwei Designs mit denselben Inhalten. Wählen Sie eine Version.</p></div></header>
  <div class="grid">{cards}</div>
  <p class="credit"><a class="naktz" href="https://naktz.com" target="_blank" rel="noopener"><span>Designed by</span><img src="assets/img/brand/naktz.png" alt="Naktz" width="350" height="100" loading="lazy"></a></p>
</main>
</body>
</html>
''', encoding='utf-8')
print('start page built')

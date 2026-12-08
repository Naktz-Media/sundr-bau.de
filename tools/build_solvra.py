"""Builds every page of the S&R Bau site, version Solvra (light, brand blue + sun yellow) into /solvra/.

Content lives in tools/content.py (taken from the old sundr-bau.de), project photos in tools/photos.json.
Run from the repo root:  python tools/build.py  (builds both versions)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content import (ROOT, PHOTOS, PHONE, PHONE_HREF, MAIL, ADDRESS, MAPS, SERVICES, MENU, ICONS,
                     SERVICE_DETAIL, IMPRESSUM, DATENSCHUTZ, e)

ICONS = dict(ICONS)
ICONS.update({
    'chev': '<path d="m6 9 6 6 6-6"/>',
    'left': '<path d="M15 6l-6 6 6 6"/>',
    'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    'spark': '<path d="M12 2v6M12 16v6M2 12h6M16 12h6M5 5l4 4M15 15l4 4M19 5l-4 4M9 15l-4 4"/>',
    'hand': '<path d="M7 11V6a1.5 1.5 0 0 1 3 0v4M10 10V4.5a1.5 1.5 0 0 1 3 0V10M13 10V5.5a1.5 1.5 0 0 1 3 0V12"/><path d="M16 9.5a1.5 1.5 0 0 1 3 0V14a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-2.7L3.5 15a1.5 1.5 0 0 1 2.4-1.8L7 14.5"/>',
    'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>',
    'tool': '<path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3z"/><path d="M14.5 6.5 17 4l3 3-2.5 2.5"/>',
})

PROJ = {  # photo category -> (service slug, label)
    'photovoltaik': ('photovoltaikanlagen', 'Photovoltaikanlagen'),
    'elektro': ('elektroinstallationen', 'Elektroinstallationen'),
    'innenausbau': ('innenausbau', 'Innenausbau'),
    'gebaeudeausbau': ('gebaeudeausbau', 'Gebäudeausbau'),
    'poolbau': ('poolbau', 'Poolbau'),
}
TICKER = ['Photovoltaik', 'Elektroinstallationen', 'Gebäudeausbau', 'Innenausbau', 'Poolbau', 'Meisterbetrieb']

# hand-drawn decorations, as in the reference
SUN = '<svg class="deco deco--sun" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="44"/><g>' + ''.join(
    f'<path d="M100 20v22" transform="rotate({a} 100 100)"/>' for a in range(0, 360, 30)) + '</g></svg>'
SQUIGGLE = '<svg class="deco deco--squiggle" viewBox="0 0 120 50" aria-hidden="true"><path d="M4 30c10-22 22-22 26 0s16 22 26 0 18-22 26 0c4 9 12 12 30 2"/><path d="m104 24 8 8-10 4"/></svg>'
COIL = '<svg class="deco deco--coil" viewBox="0 0 60 120" aria-hidden="true"><path d="M30 4c18 6 18 18 0 22s-18 16 0 22 18 18 0 22-18 16 0 22 14 14 4 22"/></svg>'


def icon(name, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def img(src, alt, cls='', w=None, h=None, lazy=True):
    a = [f'src="{src}"', f'alt="{e(alt)}"']
    if w and h:
        a += [f'width="{w}"', f'height="{h}"']
    if cls:
        a.append(f'class="{cls}"')
    if lazy:
        a.append('loading="lazy" decoding="async"')
    return '<img ' + ' '.join(a) + '>'


def ai(name):
    return f'assets/img/ai/{name}.jpg'


def photo(cat, i):
    p = PHOTOS[cat][i - 1]
    return 'assets/img/projekte/' + p['file'], p['w'], p['h']


def pimg(cat, i, alt, cls=''):
    s, w, h = photo(cat, i)
    return img(s, alt, cls, w, h)


def kicker(t, center=False):
    return f'<p class="kick{" kick--c" if center else ""}">{t}</p>'


# ---------------------------------------------------------------- chrome

LEIST = [(f'{s[0]}.html', s[1]) for s in SERVICES] + [
    ('innenausbau-vorher-nachher.html', 'Innenausbau Vorher/Nachher'),
    ('gebaeudeausbau-vorher-nachher.html', 'Gebäudeausbau Vorher/Nachher')]


def header(active):
    cur = lambda h: ' aria-current="page"' if h == active else ''
    in_l = active in [h for h, _ in LEIST]
    drop = ''.join(f'<a href="{h}"{cur(h)}>{t}</a>' for h, t in LEIST)
    drawer = ''.join(f'<a href="{h}"{cur(h)}>{t}{icon("arrow")}</a>' for h, t in [('index.html', 'Home')] + MENU)
    return f'''<header class="top" data-top>
  <div class="top__in">
    <a class="logo" href="index.html" aria-label="S&amp;R Bau GmbH – Startseite"><img src="assets/img/brand/mark.png" alt="" width="240" height="168"><span>S&amp;R BAU<small>Meisterbetrieb</small></span></a>
    <nav class="top__nav" aria-label="Hauptmenü">
      <a href="index.html"{cur('index.html')}>Home</a>
      <div class="drop{' is-cur' if in_l else ''}">
        <button type="button" aria-expanded="false">Leistungen{icon('chev')}</button>
        <div class="drop__menu">{drop}</div>
      </div>
      <a href="referenzprojekte.html"{cur('referenzprojekte.html')}>Referenzprojekte</a>
      <a href="ueber-uns.html"{cur('ueber-uns.html')}>Über uns</a>
      <a href="kontakt.html"{cur('kontakt.html')}>Kontakt</a>
    </nav>
    <a class="btn btn--blue btn--sm top__cta" href="kontakt.html#anfrage">Angebot anfragen</a>
    <button class="burger" type="button" aria-label="Menü öffnen" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="drawer" id="drawer" hidden>
  <nav aria-label="Alle Seiten">{drawer}</nav>
  <div class="drawer__foot"><a class="btn btn--sun btn--block" href="kontakt.html#anfrage">Angebot anfragen</a><a href="{PHONE_HREF}">{icon('phone')}{PHONE}</a><a href="mailto:{MAIL}">{icon('mail')}{MAIL}</a></div>
</div>'''


def footer():
    nav1 = ''.join(f'<a href="{h}">{t}</a>' for h, t in LEIST[:5])
    nav2 = ''.join(f'<a href="{h}">{t}</a>' for h, t in [('index.html', 'Home'), ('referenzprojekte.html', 'Referenzprojekte'), ('ueber-uns.html', 'Über uns'), ('kontakt.html', 'Kontakt'), ('impressum.html', 'Impressum'), ('datenschutz.html', 'Datenschutz')])
    return f'''<footer class="foot">
  <div class="foot__band">
    <div class="wrap foot__info">
      <a href="{MAPS}" target="_blank" rel="noopener">{icon('pin', 'ic foot__ic')}<span><small>Anschrift</small>{ADDRESS}</span></a>
      <a href="{PHONE_HREF}">{icon('phone', 'ic foot__ic')}<span><small>Telefon</small>{PHONE}</span></a>
      <a href="mailto:{MAIL}">{icon('mail', 'ic foot__ic')}<span><small>E-Mail</small>{MAIL}</span></a>
    </div>
  </div>
  <div class="wrap foot__grid">
    <div class="foot__brand">
      <img src="assets/img/brand/logo-white.png" alt="S&amp;R Bau GmbH" width="640" height="582" loading="lazy">
      <p>Regionaler Meisterbetrieb in Frechen für Photovoltaik, Elektro, Gebäude- und Innenausbau und Poolbau. Perfektion in jedem Detail.</p>
    </div>
    <nav aria-label="Leistungen"><b>Leistungen</b>{nav1}</nav>
    <nav aria-label="Seiten"><b>Links</b>{nav2}</nav>
    <div class="foot__ask">
      <b>Ihr Projekt</b>
      <p>Persönliche Beratung vor Ort und ein faires, transparentes Angebot.</p>
      <a class="btn btn--sun btn--block" href="kontakt.html#anfrage">Angebot anfragen {icon('arrow')}</a>
    </div>
  </div>
  <div class="wrap foot__bottom">
    <span>© 2026 S&amp;R Bau GmbH · Meisterbetrieb, Handwerkskammer zu Köln</span>
    <a class="foot__credit" href="https://naktz.com" target="_blank" rel="noopener"><span>Designed by</span><img src="assets/img/brand/naktz.png" alt="Naktz" width="350" height="100" loading="lazy"></a>
    <span><a href="../niro/index.html">Version Niro</a><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a></span>
  </div>
</footer>'''


LIGHTBOX = f'''<div class="lightbox" hidden>
  <button class="lightbox__close" type="button" aria-label="Schließen">{icon('close')}</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <div class="lightbox__nav"><button class="lightbox__prev" type="button" aria-label="Vorheriges Bild">{icon('left')}</button><button class="lightbox__next" type="button" aria-label="Nächstes Bild">{icon('arrow')}</button></div>
</div>'''


def page(file, title, desc, active, body, hero_img=None):
    pre = f'<link rel="preload" as="image" href="{hero_img}">' if hero_img else ''
    doc = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#0070aa">
<link rel="icon" type="image/png" href="assets/img/brand/favicon.png">
<link rel="apple-touch-icon" href="assets/img/brand/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/outfit-latin.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="assets/css/solvra.css">
<script src="assets/js/solvra.js" defer></script>
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
{header(active)}
<main id="inhalt">
{body}
</main>
{footer()}
{LIGHTBOX}
</body>
</html>
'''
    # pages live in /solvra/, the shared assets one level up
    doc = doc.replace('src="assets/', 'src="../assets/').replace('href="assets/', 'href="../assets/')
    out = ROOT / 'solvra'
    out.mkdir(exist_ok=True)
    (out / file).write_text(doc, encoding='utf-8')


# ---------------------------------------------------------------- shared blocks

def ticker(words=TICKER):
    items = ''.join(f'<span>{w}</span>{icon("spark", "ic tick__ic")}' for w in words)
    return f'<div class="tick" aria-hidden="true"><div class="tick__track">{items}{items}{items}</div></div>'


def title_c(kick, h2, text=''):
    t = f'<p class="lead">{text}</p>' if text else ''
    return f'<div class="tc" data-reveal>{kicker(kick, True)}<h2>{h2}</h2>{t}</div>'


def banner(crumb, title, image):
    return f'''<section class="banner">
  {img(image, '', 'banner__bg', lazy=False)}
  {SUN}
  <div class="wrap banner__in">
    <h1>{title}</h1>
    <p class="crumbs"><a href="index.html">Home</a>{icon('arrow')}<span>{crumb}</span></p>
  </div>
</section>'''


def gallery(items, filt=False):
    out = []
    for cat, i, cap in items:
        s, w, h = photo(cat, i)
        d = f' data-cat="{cat}"' if filt else ''
        out.append(f'<a class="gal__item" href="{s}" data-lightbox{d}>{img(s, cap, "", w, h)}</a>')
    return '<div class="gal">' + ''.join(out) + '</div>'


def stats():
    return '''<section class="stats">
  <div class="wrap stats__in">
    <div><b><span data-count="20">20</span>+</b><span>Jahre Erfahrung im Bauwesen</span></div>
    <div><b data-count="5">5</b><span>Leistungsbereiche aus einer Hand</span></div>
    <div><b><span data-count="100">100</span>+</b><span>Projektfotos in der Galerie</span></div>
    <div><b data-count="2">2</b><span>Geschäftsführer, ein Ansprechpartner</span></div>
  </div>
</section>'''


def cta_band():
    return f'''<section class="ctab">
  <div class="wrap ctab__in">
    <div data-reveal>
      <h2>Lassen Sie uns die passende Lösung für Ihr Projekt finden – persönlich &amp; aus einer Hand!</h2>
      <div class="btns"><a class="btn btn--blue" href="kontakt.html#anfrage">Angebot anfragen {icon('arrow')}</a><a class="btn btn--white" href="{PHONE_HREF}">{icon('phone')} Anrufen</a></div>
    </div>
    <div class="ctab__media" data-reveal>{pimg('poolbau', 2, 'Pool mit Terrasse – gebaut von S&R Bau')}</div>
    {SQUIGGLE}
  </div>
</section>'''


def form(title='Ihre Anfrage'):
    opts = ''.join(f'<option>{s[1]}</option>' for s in SERVICES)
    return f'''<form class="form" data-mailto="Angebotsanfrage über die Website" id="anfrage">
  <h2>{title}</h2>
  <div class="form__grid">
    <label><span>Name</span><input name="Name" autocomplete="name" required></label>
    <label><span>Telefon</span><input name="Telefon" type="tel" autocomplete="tel"></label>
    <label><span>E-Mail</span><input name="E-Mail" type="email" autocomplete="email" required></label>
    <label><span>Leistung</span><select name="Leistung"><option value="">Bitte wählen</option>{opts}<option>Sonstiges</option></select></label>
    <label class="form__wide"><span>Ihr Projekt</span><textarea name="Nachricht" rows="5" placeholder="Was haben Sie vor?"></textarea></label>
  </div>
  <button class="btn btn--sun btn--block" type="submit">Anfrage senden {icon('arrow')}</button>
  <small>Das Formular öffnet Ihr E-Mail-Programm. Hinweise im <a href="datenschutz.html">Datenschutz</a>.</small>
</form>'''


REVIEWS = [
    ('Salvatore Vella', 'Ich kann S&amp;R Bau definitiv weiterempfehlen! Erstklassige Arbeit und jederzeit erreichbar. Sie haben all meine Wünsche erfüllt. Was mich am meisten gefreut hat, ist, dass Sie sauber und sehr zuverlässig arbeiten. Danke für alles!'),
    ('Antonino Marotta', 'Sehr nette, freundliche Mitarbeiter und vor allem saubere und perfekte Arbeit – sehr zufrieden, immer wieder gerne.'),
    ('Andreas Brauner', 'Eigentlich 5 Sterne wert … Aber es muss immer Luft nach oben bleiben! Alle Arbeiten sorgfältig und präzise ausgeführt. Wenn Probleme auftauchten oder Abstimmungen getroffen werden mussten, wurden diese freundlich und offen kommuniziert! Und das Beste: diese wurden eingehalten und umgesetzt!'),
]


def reviews():
    stars = ''.join(icon('star', 'ic st') for _ in range(5))
    cards = ''.join(f'''<figure class="rev">
  <span class="rev__av" aria-hidden="true">{"".join(w[0] for w in n.split())}</span>
  <div class="rev__card"><span class="rev__stars" role="img" aria-label="5 von 5 Sternen">{stars}</span><blockquote>{t}</blockquote>
  <figcaption><b>{n}</b><small>Kunde von S&amp;R Bau</small></figcaption>{icon('quote', 'ic rev__q')}</div>
</figure>''' for n, t in REVIEWS)
    return f'''<section class="sec sec--navy revsec">
  <div class="wrap">
    <div class="revsec__head" data-reveal>
      <div>{kicker('Kundenstimmen')}<h2>Das sagen <span class="hl">unsere Kunden</span></h2></div>
      {SQUIGGLE}
      <div class="railnav"><button class="rbtn rbtn--sun" type="button" data-rail-prev aria-label="Zurück">{icon('left')}</button><button class="rbtn rbtn--blue" type="button" data-rail-next aria-label="Weiter">{icon('arrow')}</button></div>
    </div>
    <div class="rail revs" data-rail>{cards}</div>
  </div>
</section>'''


def checklist(items):
    return '<ul class="checks">' + ''.join(f'<li>{icon("check", "ic")}{t}</li>' for t in items) + '</ul>'


def about_split(media, kick, h2, text, cols, checks, btn):
    c = ''.join(f'<div><h3>{a}</h3><p>{b}</p></div>' for a, b in cols)
    return f'''<section class="sec about">
  <div class="wrap about__in">
    <div class="about__media" data-reveal>{media}</div>
    <div class="about__txt" data-reveal>
      {COIL}
      {kicker(kick)}<h2>{h2}</h2>
      {text}
      {f'<div class="about__cols">{c}</div>' if cols else ''}
      {checklist(checks) if checks else ''}
      {btn}
    </div>
  </div>
</section>'''


def media_block(main, alt, inset=None, inset_alt='', badge=('20', 'Jahre Erfahrung')):
    ins = f'<div class="mb__inset">{img(inset, inset_alt)}</div>' if inset else ''
    return f'''<div class="mb">
  <i class="mb__dots mb__dots--a"></i><i class="mb__dots mb__dots--b"></i>
  <div class="mb__main">{img(main, alt)}</div>
  <div class="mb__badge"><b>{badge[0]}</b><span>{badge[1]}</span></div>
  {ins}
</div>'''


def team():
    return f'''<section class="sec sec--pale">
  <div class="wrap">
    {title_c('Unser Team', 'Unsere <span class="hl">Geschäftsführung</span>', 'Zwei Geschäftsführer, ein Ansprechpartner für Ihr Projekt.')}
    <div class="team">
      <article class="tm" data-reveal><span class="tm__mono">LR</span><h3>Luigi Ruggiero</h3><small>Geschäftsführer · Bau- &amp; Projektleitung</small><p>Verantwortlich für die Organisation, Koordination und Überwachung aller Bauarbeiten auf der Baustelle – und Ihr Ansprechpartner für die gesamte Projektabwicklung, von der Planung bis zur erfolgreichen Fertigstellung.</p></article>
      <article class="tm tm--hl" data-reveal><span class="tm__mono">LK</span><h3>Lukasz Komuda</h3><small>Geschäftsführer · Elektromeister</small><p>Zertifizierter Fachmann für Elektroarbeiten mit höchster Qualität und Sicherheit. Verantwortlich für moderne Elektroinstallationen, Haustechnik und intelligente Gebäudelösungen.</p></article>
      <figure class="tm tm--img" data-reveal>{img('assets/img/brand/schild.jpg', 'Leistungsschild der S&R Bau GmbH: Elektrotechnik, Solar & Photovoltaik, Poolbau, Trockenbau, Bodenlegen, Verleih von Baugerüst, Bau- & Projektleitung', '', 1200, 1800)}<figcaption>Unser Leistungsschild</figcaption></figure>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- home

def build_home():
    cards = ''.join(f'''<a class="scard{' scard--hl' if i == 1 else ''}" href="{s[0]}.html" data-reveal>
  <span class="scard__img">{img(ai(s[3]), s[1])}</span>
  <h3>{s[1]}</h3><p>{s[2]}</p>
  <span class="scard__go">{icon('arrow')}</span>
</a>''' for i, s in enumerate(SERVICES))
    picks = [('photovoltaik', 4, 'Photovoltaik'), ('poolbau', 1, 'Poolbau'), ('innenausbau', 13, 'Innenausbau'),
             ('gebaeudeausbau', 7, 'Gebäudeausbau'), ('elektro', 2, 'Elektro'), ('photovoltaik', 9, 'Photovoltaik'),
             ('gebaeudeausbau', 3, 'Gebäudeausbau'), ('innenausbau', 6, 'Innenausbau')]
    port = ''.join(f'''<a class="pcard" href="{PROJ[c][0]}.html">{pimg(c, i, f'{t} – Projekt von S&R Bau')}<span class="pcard__tag"><small>Referenz</small>{t}</span></a>''' for c, i, t in picks)
    steps = [('hand', 'Beratung', 'Persönliche Beratung vor Ort', ['Termin bei Ihnen vor Ort', 'Gebäude, Dach oder Grundstück ansehen', 'Wünsche &amp; Budget klären']),
             ('doc', 'Angebot', 'Faire Preise &amp; transparente Angebote', ['Klares Angebot ohne versteckte Posten', 'Planung aus einer Hand', 'Ein fester Ansprechpartner']),
             ('tool', 'Umsetzung', 'Saubere &amp; termingerechte Ausführung', ['Eigenes Team &amp; Elektromeister', 'Sauber und zuverlässig', 'Bis zur Fertigstellung begleitet'])]
    step_html = ''.join(f'''<article class="step{' step--hl' if i == 1 else ''}" data-reveal>
  <span class="step__no" aria-hidden="true">0{i + 1}</span>{icon(ic, 'ic step__ic')}
  <h3>{t}</h3><p class="step__sub">{sub}</p>
  <ul>{''.join(f'<li>{icon("check", "ic")}{x}</li>' for x in pts)}</ul>
  <a class="btn {'btn--sun' if i == 1 else 'btn--blue'} btn--sm" href="kontakt.html#anfrage">Termin anfragen</a>
</article>''' for i, (ic, t, sub, pts) in enumerate(steps))
    body = f'''<section class="hero">
  {SUN}
  <div class="wrap hero__in">
    <div class="hero__txt">
      <h1>Modernes <span class="pill">{pimg('photovoltaik', 9, '')}</span> Bauen, <span class="hl">zeitlose</span> <span class="pill pill--2">{pimg('poolbau', 2, '')}</span> Qualität <span class="pill pill--3">{pimg('innenausbau', 13, '')}</span></h1>
      <p>S&amp;R Bau GmbH – Ihr Meisterbetrieb in Frechen für Photovoltaik, Elektroinstallationen, Gebäude- und Innenausbau und Poolbau. Geplant und umgesetzt aus einer Hand.</p>
      <div class="btns"><a class="btn btn--sun" href="kontakt.html#anfrage">Angebot anfragen {icon('arrow')}</a><a class="btn btn--blue" href="#leistungen">Unsere Leistungen {icon('arrow')}</a></div>
      {SQUIGGLE}
    </div>
    <div class="hero__media">
      <div class="hero__img">{img(ai('hero'), 'Modernes Einfamilienhaus mit Photovoltaikanlage auf dem Dach und Pool im Garten', '', 2160, 1215, lazy=False)}</div>
      <div class="hero__badge"><b><span data-count="20">20</span>+</b><span>Jahre Erfahrung</span></div>
    </div>
  </div>
</section>
{ticker()}
{about_split(media_block(ai('meister'), 'Elektromeister auf einem Dach mit Solarmodulen', ai('beratung'), 'Beratung mit Bauplan'),
             'Über uns', 'Perfektion in jedem Detail – wir sind S&amp;R Bau',
             '<p>Als regionaler Meisterbetrieb mit Sitz in Frechen bieten wir unseren Kunden fachgerechte Beratung, präzise Planung und professionelle Umsetzung.</p>',
             [('Unser Ziel:', 'Effiziente, nachhaltige und maßgeschneiderte Lösungen für Privat- und Geschäftskunden.'),
              ('Unsere Stärke:', '20 Jahre Erfahrung im Bauwesen und ein Meistertitel im Elektrobereich.')],
             ['Persönliche Beratung vor Ort', 'Planung &amp; Umsetzung aus einer Hand', 'Saubere &amp; termingerechte Ausführung'],
             f'<a class="btn btn--sun" href="ueber-uns.html">Mehr über uns {icon("arrow")}</a>')}
<section class="sec sec--pale svcsec" id="leistungen">
  {SUN}
  <div class="wrap">
    {title_c('Leistungen', 'Was wir für unsere <span class="hl">Kunden</span> umsetzen')}
    <div class="scards">{cards}</div>
    <div class="btns btns--c"><a class="btn btn--sun" href="referenzprojekte.html">Alle Referenzprojekte {icon('arrow')}</a></div>
  </div>
</section>
{stats()}
<section class="sec portsec">
  <div class="wrap">
    {title_c('Referenzprojekte', 'Projekte, auf die wir <span class="hl">stolz</span> sind')}
    <div class="railwrap">
      <button class="rbtn rbtn--line" type="button" data-rail-prev aria-label="Zurück">{icon('left')}</button>
      <div class="rail ports" data-rail>{port}</div>
      <button class="rbtn rbtn--blue" type="button" data-rail-next aria-label="Weiter">{icon('arrow')}</button>
    </div>
  </div>
</section>
{cta_band()}
<section class="sec">
  <div class="wrap">
    {title_c('Ablauf', 'So läuft Ihr <span class="hl">Projekt</span> ab', 'Von der ersten Beratung bis zur Fertigstellung – mit einem Ansprechpartner.')}
    <div class="steps">{step_html}</div>
  </div>
</section>
<section class="support">
  <div class="wrap support__in" data-reveal>
    <div class="support__img">{img(ai('pv'), 'Monteur auf einem Dach mit Solarmodulen')}</div>
    <div class="support__txt"><h2>Persönlich erreichbar – sprechen Sie direkt mit uns.</h2><a class="btn btn--sun" href="{PHONE_HREF}">{icon('phone')} {PHONE}</a></div>
  </div>
</section>
{team()}
{reviews()}'''
    page('index.html', 'S&R Bau GmbH – Meisterbetrieb in Frechen | Photovoltaik, Elektro, Ausbau, Poolbau',
         'S&R Bau GmbH, Meisterbetrieb in Frechen: Photovoltaikanlagen, Elektroinstallationen, Gebäudeausbau, Innenausbau und Poolbau aus einer Hand.',
         'index.html', body, ai('hero'))


# ---------------------------------------------------------------- services

def build_service(s):
    slug, title, short, aiimg, ic, cat = s
    d = SERVICE_DETAIL[slug]
    pts = ''.join(f'<li class="pt" data-reveal><span class="pt__no">0{i + 1}</span><h3>{t}</h3><p>{x}</p></li>' for i, (t, x) in enumerate(d['points']))
    items = [(cat, i + 1, d['cap']) for i in range(len(PHOTOS[cat]))]
    vn = f'<a class="btn btn--blue" href="{slug}-vorher-nachher.html">{title} Vorher/Nachher {icon("arrow")}</a>' if slug in ('innenausbau', 'gebaeudeausbau') else ''
    others = ''.join(f'''<a class="scard" href="{o[0]}.html" data-reveal><span class="scard__img">{img(ai(o[3]), o[1])}</span><h3>{o[1]}</h3><p>{o[2]}</p><span class="scard__go">{icon('arrow')}</span></a>''' for o in SERVICES if o[0] != slug)
    s1, _, _ = photo(cat, 1)
    body = f'''{banner(title, title, ai(aiimg))}
{about_split(media_block(ai(aiimg), title, s1, d['cap']),
             'Leistungen', title, f"<p>{d['statement']}</p><p>{d['lead']}</p>", [],
             [t for t, _ in d['points']][:3],
             f'<a class="btn btn--sun" href="kontakt.html#anfrage">Angebot anfragen {icon("arrow")}</a>')}
<section class="sec sec--pale">
  <div class="wrap">
    {title_c('Leistungsumfang', f'Das gehört zu <span class="hl">{title}</span>', short)}
    <ol class="pts">{pts}</ol>
  </div>
</section>
<section class="sec" id="projekte">
  <div class="wrap">
    {title_c('Projekte', f'{title} – <span class="hl">Referenzen</span>', f'{len(PHOTOS[cat])} Fotos aus unseren Projekten. Tippen Sie auf ein Bild für die Großansicht.')}
    {gallery(items)}
    {f'<div class="btns btns--c">{vn}</div>' if vn else ''}
  </div>
</section>
{cta_band()}
<section class="sec sec--pale">
  <div class="wrap">
    {title_c('Mehr', 'Weitere <span class="hl">Leistungen</span>')}
    <div class="scards scards--4">{others}</div>
  </div>
</section>'''
    page(f'{slug}.html', f'{title} – S&R Bau GmbH, Meisterbetrieb in Frechen', f'{title}: {short} S&R Bau GmbH aus Frechen.', slug + '.html', body, ai(aiimg))


def build_vn(slug, title, cat, pairs, rest, hero):
    def cmp(a, b):
        sa, _, _ = photo(cat, a)
        sb, w, h = photo(cat, b)
        return f'''<figure class="compare" style="--pos:50%" data-reveal>
  {img(sb, f'{title} – Nachher', 'compare__base', w, h)}
  <div class="compare__over">{img(sa, f'{title} – Vorher', '', w, h)}</div>
  <span class="compare__tag compare__tag--l">Vorher</span><span class="compare__tag compare__tag--r">Nachher</span>
  <input type="range" min="0" max="100" value="50" aria-label="Vorher/Nachher vergleichen">
  <i class="compare__handle"></i>
</figure>'''
    comps = ''.join(cmp(a, b) for a, b in pairs)
    extra = ''
    if rest:
        gal = gallery([(cat, i, f'S&R Bau GmbH {title}') for i in rest])
        extra = f'<section class="sec sec--pale"><div class="wrap">{title_c("Galerie", "Weitere <span class=hl>Bilder</span>")}{gal}</div></section>'
    body = f'''{banner(f'{title} Vorher/Nachher', f'{title} Vorher / Nachher', hero)}
<section class="sec">
  <div class="wrap">
    {title_c('Vorher. Nachher.', 'Ziehen Sie den <span class="hl">Regler</span>', 'Jedes Objekt spiegelt unsere Leidenschaft für Qualität, Präzision und saubere Ausführung wider.')}
    <div class="compares">{comps}</div>
  </div>
</section>
{extra}
{cta_band()}'''
    page(f'{slug}.html', f'{title} Vorher/Nachher – S&R Bau GmbH', f'{title} Vorher/Nachher: Projekte der S&R Bau GmbH aus Frechen im Vergleich.', slug + '.html', body, hero)


def build_refs():
    chips = '<button class="chip is-on" data-filter="all" aria-pressed="true">Alle</button>' + ''.join(
        f'<button class="chip" data-filter="{c}" aria-pressed="false">{t} <small>{len(PHOTOS[c])}</small></button>' for c, (_, t) in PROJ.items())
    items = []
    for c, (_, t) in PROJ.items():
        items += [(c, i + 1, f'{t} – S&R Bau GmbH') for i in range(len(PHOTOS[c]))]
    body = f'''{banner('Referenzprojekte', 'Unsere Referenzen', photo('gebaeude-vn', 4)[0])}
<section class="sec">
  <div class="wrap">
    {title_c('Referenzprojekte', 'Qualität, die <span class="hl">überzeugt</span>', 'Jedes Objekt spiegelt unsere Leidenschaft für Qualität, Präzision und innovative Lösungen wider. Lassen Sie sich von der Vielfalt unserer Arbeit inspirieren – ob im Elektrobau, Trockenbau oder im Garten- und Landschaftsbau.')}
    <div class="chips" role="group" aria-label="Galerie filtern">{chips}</div>
    {gallery(items, filt=True)}
    <div class="btns btns--c"><a class="btn btn--blue" href="innenausbau-vorher-nachher.html">Innenausbau Vorher/Nachher {icon("arrow")}</a><a class="btn btn--sun" href="gebaeudeausbau-vorher-nachher.html">Gebäudeausbau Vorher/Nachher {icon("arrow")}</a></div>
  </div>
</section>
{stats()}
{reviews()}'''
    page('referenzprojekte.html', 'Referenzprojekte – S&R Bau GmbH', 'Referenzprojekte der S&R Bau GmbH: Photovoltaik, Elektroinstallationen, Innenausbau, Gebäudeausbau und Poolbau.',
         'referenzprojekte.html', body, photo('gebaeude-vn', 4)[0])


def build_about():
    leist = [('Wallbox &amp; E-Mobility', 'Ladeinfrastruktur für Elektroautos'), ('Beleuchtungssysteme', 'Moderne LED- und Außenbeleuchtung'),
             ('Zählerschränke &amp; Sicherungskästen', 'Installation &amp; Modernisierung'), ('Photovoltaik', 'Planung, Montage und Anschluss')]
    pts = ''.join(f'<li class="pt" data-reveal><span class="pt__no">0{i + 1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(leist))
    body = f'''{banner('Über uns', 'Über uns', ai('team'))}
{about_split(media_block(ai('team'), 'Team von S&R Bau bei der Planung', 'assets/img/brand/visitenkarte.jpg', 'Visitenkarte der S&R Bau GmbH'),
             'Willkommen', 'Willkommen bei <span class="hl">S&amp;R Bau GmbH!</span>',
             '<p>Als regionaler Meisterbetrieb mit Sitz in Frechen bieten wir unseren Kunden fachgerechte Beratung, präzise Planung und professionelle Umsetzung. Mit 20 Jahren Erfahrung im Bauwesen und einem Meistertitel im Elektrobereich sind wir weit mehr als ein gewöhnliches Bauunternehmen.</p><p>Unser Leistungsspektrum reicht vom Elektrobau über den Trockenbau bis hin zum Garten- und Landschaftsbau und dem umfassenden Innenausbau. Wir setzen auf modernste Technologien und nachhaltige Materialien, um Ihre Vision in die Realität umzusetzen.</p>',
             [('Unser Ziel:', 'Effiziente, nachhaltige und maßgeschneiderte Lösungen für Privat- und Geschäftskunden.'), ('Warum wir?', 'Weil jedes Projekt einzigartig ist – deshalb setzen wir auf individuelle Beratung.')],
             ['Persönliche Beratung vor Ort', 'Planung &amp; Umsetzung aus einer Hand', 'Faire Preise &amp; transparente Angebote', 'Saubere &amp; termingerechte Ausführung'],
             f'<a class="btn btn--sun" href="kontakt.html#anfrage">Kontakt aufnehmen {icon("arrow")}</a>')}
{stats()}
<section class="sec">
  <div class="wrap">
    {title_c('Elektro aus Meisterhand', 'Unsere Leistungen im <span class="hl">Elektrobereich</span>', 'Und alles, was Ihr Gebäude sonst noch braucht.')}
    <ol class="pts">{pts}</ol>
  </div>
</section>
{team()}
{reviews()}'''
    page('ueber-uns.html', 'Über uns – S&R Bau GmbH, Meisterbetrieb in Frechen', 'S&R Bau GmbH: regionaler Meisterbetrieb in Frechen mit 20 Jahren Erfahrung im Bauwesen und Meistertitel im Elektrobereich.',
         'ueber-uns.html', body, ai('team'))


FAQ = [
    ('Welche Leistungen bietet S&amp;R Bau an?', 'Photovoltaikanlagen, Elektroinstallationen, Gebäudeausbau, Innenausbau und Poolbau – dazu Wallboxen, Beleuchtung, Zählerschränke, Trockenbau, Bodenlegen, Baugerüst-Verleih sowie Bau- und Projektleitung.'),
    ('Wo ist S&amp;R Bau tätig?', 'Wir sind ein regionaler Meisterbetrieb mit Sitz in Frechen (Nordrhein-Westfalen) und arbeiten für Privat- und Geschäftskunden in Frechen und Umgebung.'),
    ('Ist S&amp;R Bau ein Meisterbetrieb?', 'Ja. Wir sind bei der Handwerkskammer zu Köln eingetragen; Geschäftsführer Lukasz Komuda ist Elektromeister.'),
    ('Wie läuft ein Projekt ab?', 'Persönliche Beratung vor Ort, ein faires und transparentes Angebot, dann Planung und Umsetzung aus einer Hand – mit sauberer und termingerechter Ausführung bis zur Fertigstellung.'),
    ('Wer ist mein Ansprechpartner?', 'Luigi Ruggiero begleitet die gesamte Projektabwicklung von der Planung bis zur Fertigstellung. Für alle Elektro- und Photovoltaikfragen ist Elektromeister Lukasz Komuda da.'),
]


def build_contact():
    faq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}<span class="faq__ic">{icon("plus")}</span></summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQ))
    body = f'''{banner('Kontakt', 'Kontakt', ai('beratung'))}
<section class="sec">
  <div class="wrap">
    {title_c('Kontakt', 'Wir freuen uns auf <span class="hl">Ihr Projekt</span>', 'Haben Sie Fragen oder wünschen Sie ein individuelles Angebot? Kontaktieren Sie uns!')}
    <div class="contact">
      <div class="contact__info" data-reveal>
        <a class="ccard" href="{PHONE_HREF}">{icon('phone', 'ic ccard__ic')}<span><small>Telefon</small>{PHONE}</span></a>
        <a class="ccard ccard--hl" href="mailto:{MAIL}">{icon('mail', 'ic ccard__ic')}<span><small>E-Mail</small>{MAIL}</span></a>
        <a class="ccard" href="{MAPS}" target="_blank" rel="noopener">{icon('pin', 'ic ccard__ic')}<span><small>Anschrift · Google Maps</small>{ADDRESS}</span></a>
        <div class="ccard ccard--img">{img(ai('beratung'), 'Beratung mit Bauplan')}</div>
      </div>
      {form('Ihre Anfrage an S&amp;R Bau')}
    </div>
  </div>
</section>
<section class="sec sec--pale">
  <div class="wrap faq">
    {title_c('Häufige Fragen', 'Vielleicht fragen Sie sich <span class="hl">gerade …</span>')}
    <div class="faq__list" data-reveal>{faq}</div>
  </div>
</section>'''
    page('kontakt.html', 'Kontakt – S&R Bau GmbH, Frechen', f'Kontakt zur S&R Bau GmbH in Frechen: Telefon {PHONE}, E-Mail {MAIL}.', 'kontakt.html', body, ai('beratung'))


def legal(file, title, inner):
    body = f'''{banner(title, title, ai('beratung'))}
<section class="sec">
  <div class="wrap"><div class="legal">{inner}</div></div>
</section>'''
    page(file, f'{title} – S&R Bau GmbH', f'{title} der S&R Bau GmbH, Frechen.', file, body)


if __name__ == '__main__':
    build_home()
    for s in SERVICES:
        build_service(s)
    build_vn('innenausbau-vorher-nachher', 'Innenausbau', 'innen-vn', [(1, 2), (3, 4), (5, 6), (7, 8)], [], ai('innen'))
    build_vn('gebaeudeausbau-vorher-nachher', 'Gebäudeausbau', 'gebaeude-vn', [(1, 2), (3, 4)], [5, 6, 7, 8, 9], ai('gebaeude'))
    build_refs()
    build_about()
    build_contact()
    legal('impressum.html', 'Impressum', IMPRESSUM)
    legal('datenschutz.html', 'Datenschutzerklärung', DATENSCHUTZ)
    print('built')

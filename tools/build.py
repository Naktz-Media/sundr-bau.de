"""Builds every page of sundr-bau.de (design 2: dark charcoal, brand-blue accent).

Content lives in tools/content.py (taken from the old sundr-bau.de), project photos in tools/photos.json.
Run from the repo root:  python tools/build.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from content import (ROOT, PHOTOS, PHONE, PHONE_HREF, MAIL, ADDRESS, MAPS, SERVICES, MENU, ICONS,
                     SERVICE_DETAIL, IMPRESSUM, DATENSCHUTZ, e)

ICONS = dict(ICONS)
ICONS.update({
    'chev': '<path d="m6 9 6 6 6-6"/>',
    'shield': '<path d="M12 3 4 6v6c0 4.5 3.4 8.2 8 9 4.6-.8 8-4.5 8-9V6z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    'hand': '<path d="M7 11V6a1.5 1.5 0 0 1 3 0v4M10 10V4.5a1.5 1.5 0 0 1 3 0V10M13 10V5.5a1.5 1.5 0 0 1 3 0V12"/><path d="M16 9.5a1.5 1.5 0 0 1 3 0V14a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-2.7L3.5 15a1.5 1.5 0 0 1 2.4-1.8L7 14.5"/>',
    'euro': '<path d="M17 6.5A7 7 0 1 0 17 17.5"/><path d="M4 10h9M4 14h9"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'star': '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
    'spark': '<path d="M12 2v6M12 16v6M2 12h6M16 12h6M5 5l4 4M15 15l4 4M19 5l-4 4M9 15l-4 4"/>',
})

PROJ = {  # photo category -> (service slug, label)
    'photovoltaik': ('photovoltaikanlagen', 'Photovoltaikanlagen'),
    'elektro': ('elektroinstallationen', 'Elektroinstallationen'),
    'innenausbau': ('innenausbau', 'Innenausbau'),
    'gebaeudeausbau': ('gebaeudeausbau', 'Gebäudeausbau'),
    'poolbau': ('poolbau', 'Poolbau'),
}
TICKER = ['Photovoltaik', 'Elektroinstallationen', 'Gebäudeausbau', 'Innenausbau', 'Poolbau', 'Meisterbetrieb']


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
    <a class="logo" href="index.html" aria-label="S&amp;R Bau GmbH – Startseite"><img src="assets/img/brand/mark.png" alt="" width="240" height="168"><span>S&amp;R Bau<small>Meisterbetrieb</small></span></a>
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
    <a class="btn btn--accent btn--sm top__cta" href="kontakt.html#anfrage">Angebot anfragen</a>
    <button class="burger" type="button" aria-label="Menü öffnen" aria-expanded="false" aria-controls="drawer"><span></span><span></span><span></span></button>
  </div>
</header>
<div class="drawer" id="drawer" hidden>
  <nav aria-label="Alle Seiten">{drawer}</nav>
  <div class="drawer__foot"><a class="btn btn--accent btn--block" href="kontakt.html#anfrage">Angebot anfragen</a><a href="{PHONE_HREF}">{icon('phone')}{PHONE}</a><a href="mailto:{MAIL}">{icon('mail')}{MAIL}</a></div>
</div>'''


def footer():
    nav1 = ''.join(f'<a href="{h}">{t}</a>' for h, t in LEIST[:5])
    nav2 = ''.join(f'<a href="{h}">{t}</a>' for h, t in [('referenzprojekte.html', 'Referenzprojekte'), LEIST[5], LEIST[6], ('ueber-uns.html', 'Über uns'), ('kontakt.html', 'Kontakt')])
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="foot__cta">
      <h2>Bereit für Ihr Projekt?</h2>
      <a class="foot__go" href="kontakt.html#anfrage"><span>Kontakt aufnehmen</span><i>{icon('arrow-up')}</i></a>
    </div>
    <div class="foot__grid">
      <div class="foot__brand">
        <img src="assets/img/brand/logo-white.png" alt="S&amp;R Bau GmbH" width="640" height="582" loading="lazy">
        <p>Meisterbetrieb für Photovoltaik, Elektro, Gebäude- und Innenausbau und Poolbau in Frechen.</p>
      </div>
      <address><b>Anschrift</b>S&amp;R Bau GmbH<br>Schützenstraße 10<br>50226 Frechen</address>
      <div class="foot__contact"><b>Kontakt</b><a href="{PHONE_HREF}">{PHONE}</a><a href="mailto:{MAIL}">{MAIL}</a></div>
      <nav aria-label="Leistungen"><b>Leistungen</b>{nav1}</nav>
      <nav aria-label="Seiten"><b>Unternehmen</b>{nav2}</nav>
    </div>
    <div class="foot__bottom">
      <span>© 2026 S&amp;R Bau GmbH · Handwerkskammer zu Köln</span>
      <span>Perfektion in jedem Detail.</span>
      <span><a href="impressum.html">Impressum</a><a href="datenschutz.html">Datenschutz</a></span>
    </div>
  </div>
</footer>'''


LIGHTBOX = f'''<div class="lightbox" hidden>
  <button class="lightbox__close" type="button" aria-label="Schließen">{icon('close')}</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <div class="lightbox__nav"><button class="lightbox__prev" type="button" aria-label="Vorheriges Bild">{icon('arrow')}</button><button class="lightbox__next" type="button" aria-label="Nächstes Bild">{icon('arrow')}</button></div>
</div>'''


def page(file, title, desc, active, body, hero_img=None, light=False):
    pre = f'<link rel="preload" as="image" href="{hero_img}">' if hero_img else ''
    doc = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#121418">
<link rel="icon" type="image/png" href="assets/img/brand/favicon.png">
<link rel="apple-touch-icon" href="assets/img/brand/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/jakarta-latin.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<link rel="stylesheet" href="assets/css/site.css">
<script src="assets/js/site.js" defer></script>
</head>
<body{' class="is-light"' if light else ''}>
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
    (ROOT / file).write_text(doc, encoding='utf-8')


# ---------------------------------------------------------------- shared blocks

def ticker(words=TICKER):
    items = ''.join(f'<span>{w}</span>{icon("spark", "ic tick__ic")}' for w in words)
    return f'<div class="tick" aria-hidden="true"><div class="tick__track">{items}{items}{items}</div></div>'


def head2(title, text, cls=''):
    return f'<div class="h2row {cls}"><h2>{title}</h2><p>{text}</p></div>'


def pagehero(kicker, title, text, image, alt, btn=True):
    b = f'<a class="btn btn--line" href="#mehr">Mehr erfahren {icon("arrow")}</a>' if btn else ''
    return f'''<section class="hero hero--sub">
  {img(image, alt, 'hero__bg', lazy=False)}
  <div class="wrap hero__in">
    <div><p class="eyebrow"><a href="index.html">Home</a> / {kicker}</p><h1>{title}</h1></div>
    <div class="hero__side"><p>{text}</p>{b}</div>
  </div>
</section>'''


def overlap(title, body, extra=''):
    return f'''<section class="ovl" id="mehr">
  <div class="wrap"><div class="ovl__card" data-reveal>
    <h2>{title}</h2>
    <div class="ovl__body">{body}{extra}</div>
  </div></div>
</section>'''


def gallery(items, filt=False):
    out = []
    for cat, i, cap in items:
        s, w, h = photo(cat, i)
        d = f' data-cat="{cat}"' if filt else ''
        out.append(f'<a class="gal__item" href="{s}" data-lightbox{d}>{img(s, cap, "", w, h)}</a>')
    return '<div class="gal">' + ''.join(out) + '</div>'


def form(title='Ihre Anfrage'):
    opts = ''.join(f'<option>{s[1]}</option>' for s in SERVICES)
    return f'''<form class="form" data-mailto="Angebotsanfrage über die Website" id="anfrage">
  <h2>{title}</h2>
  <div class="form__grid">
    <label><span>Name</span><input name="Name" autocomplete="name" required></label>
    <label><span>Telefon</span><input name="Telefon" type="tel" autocomplete="tel"></label>
    <label><span>E-Mail</span><input name="E-Mail" type="email" autocomplete="email" required></label>
    <label><span>Leistung</span><select name="Leistung"><option value="">Bitte wählen</option>{opts}<option>Sonstiges</option></select></label>
    <label class="form__wide"><span>Ihr Projekt</span><textarea name="Nachricht" rows="4" placeholder="Was haben Sie vor?"></textarea></label>
  </div>
  <button class="btn btn--accent btn--block" type="submit">Anfrage senden {icon('arrow')}</button>
  <small>Das Formular öffnet Ihr E-Mail-Programm. Hinweise im <a href="datenschutz.html">Datenschutz</a>.</small>
</form>'''


def projects_accordion():
    items = []
    for i, (cat, (slug, label)) in enumerate(PROJ.items()):
        svc = next(s for s in SERVICES if s[0] == slug)
        pick = {'photovoltaik': 9, 'elektro': 2, 'innenausbau': 13, 'gebaeudeausbau': 7, 'poolbau': 1}[cat]
        on = ' is-on' if i == 0 else ''
        items.append(f'''<article class="acc__item{on}" tabindex="0" aria-label="{label}">
  <div class="acc__tab"><span class="acc__no">{str(i + 1).zfill(2)}</span><span class="acc__lbl">{label}</span></div>
  <div class="acc__body">
    <div class="acc__head"><span class="acc__no">{str(i + 1).zfill(2)}</span><h3>{label}</h3></div>
    <dl><div><dt>Leistung</dt><dd>{label}</dd></div><div><dt>Projektfotos</dt><dd>{len(PHOTOS[cat])}</dd></div></dl>
    <p>{svc[2]}</p>
    <a class="acc__img" href="{slug}.html">{pimg(cat, pick, label + ' – Projekt von S&R Bau')}<span>Projekte ansehen {icon('arrow-up')}</span></a>
  </div>
</article>''')
    return '<div class="acc" data-acc>' + ''.join(items) + '</div>'


REVIEWS = [
    ('Salvatore Vella', 'Ich kann S&amp;R Bau definitiv weiterempfehlen! Erstklassige Arbeit und jederzeit erreichbar. Sie haben all meine Wünsche erfüllt. Was mich am meisten gefreut hat, ist, dass Sie sauber und sehr zuverlässig arbeiten. Danke für alles!'),
    ('Antonino Marotta', 'Sehr nette, freundliche Mitarbeiter und vor allem saubere und perfekte Arbeit – sehr zufrieden, immer wieder gerne.'),
    ('Andreas Brauner', 'Eigentlich 5 Sterne wert … Aber es muss immer Luft nach oben bleiben! Alle Arbeiten sorgfältig und präzise ausgeführt. Wenn Probleme auftauchten oder Abstimmungen getroffen werden mussten, wurden diese freundlich und offen kommuniziert! Und das Beste: diese wurden eingehalten und umgesetzt!'),
]


def reviews():
    cards = ''.join(f'''<figure class="rev" data-reveal><span class="rev__q">“</span><blockquote>{t}</blockquote>
<figcaption><span class="rev__av">{"".join(w[0] for w in n.split())}</span><span><b>{n}</b><small>Kunde von S&amp;R Bau</small></span></figcaption></figure>''' for n, t in REVIEWS)
    return f'''<section class="sec sec--light">
  <div class="wrap">
    {head2('Das sagen unsere Kunden', 'Echte Stimmen von Kunden, für die wir gearbeitet haben – sauber, zuverlässig und erreichbar.')}
    <div class="revs">{cards}</div>
  </div>
</section>'''


FAQ = [
    ('Welche Leistungen bietet S&amp;R Bau an?', 'Photovoltaikanlagen, Elektroinstallationen, Gebäudeausbau, Innenausbau und Poolbau – dazu Wallboxen, Beleuchtung, Zählerschränke, Trockenbau, Bodenlegen, Baugerüst-Verleih sowie Bau- und Projektleitung.'),
    ('Wo ist S&amp;R Bau tätig?', 'Wir sind ein regionaler Meisterbetrieb mit Sitz in Frechen (Nordrhein-Westfalen) und arbeiten für Privat- und Geschäftskunden in Frechen und Umgebung.'),
    ('Ist S&amp;R Bau ein Meisterbetrieb?', 'Ja. Wir sind bei der Handwerkskammer zu Köln eingetragen; Geschäftsführer Lukasz Komuda ist Elektromeister.'),
    ('Wie läuft ein Projekt ab?', 'Persönliche Beratung vor Ort, ein faires und transparentes Angebot, dann Planung und Umsetzung aus einer Hand – mit sauberer und termingerechter Ausführung bis zur Fertigstellung.'),
    ('Wer ist mein Ansprechpartner?', 'Luigi Ruggiero begleitet die gesamte Projektabwicklung von der Planung bis zur Fertigstellung. Für alle Elektro- und Photovoltaikfragen ist Elektromeister Lukasz Komuda da.'),
]


def faq(image='pv'):
    items = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}{icon("plus")}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(FAQ))
    return f'''<section class="sec sec--dark">
  <div class="wrap faq">
    <div class="faq__list" data-reveal><p class="eyebrow">Häufige Fragen</p><h2>Vielleicht fragen Sie sich gerade …</h2>{items}</div>
    <div class="faq__img" data-reveal>{img(ai(image), 'Monteur auf einem Dach mit Solarmodulen')}</div>
  </div>
</section>'''


# ---------------------------------------------------------------- home

def build_home():
    svc = ''.join(f'''<a class="svc" href="{s[0]}.html" data-reveal>{icon(s[4], 'ic svc__ic')}<h3>{s[1]}</h3><p>{s[2]}</p><span>Mehr erfahren {icon('arrow-up')}</span></a>''' for s in SERVICES)
    svc += f'<a class="svc svc--more" href="referenzprojekte.html" data-reveal><h3>Alle Referenzprojekte</h3><p>Über 100 Fotos aus unseren Projekten – nach Leistung sortiert.</p><span>Zur Galerie {icon("arrow-up")}</span></a>'
    why = [('hand', 'Persönliche Beratung vor Ort', 'Wir kommen zu Ihnen und sehen uns Gebäude, Dach oder Grundstück an.'),
           ('layers', 'Planung &amp; Umsetzung aus einer Hand', 'Ein Ansprechpartner – vom Elektrobau bis zum Innenausbau.'),
           ('euro', 'Faire Preise &amp; transparente Angebote', 'Ein klares Angebot ohne versteckte Posten.'),
           ('clock', 'Saubere &amp; termingerechte Ausführung', 'Wir arbeiten sauber, zuverlässig und halten, was wir absprechen.')]
    why_html = ''.join(f'<li data-reveal>{icon(i, "ic why__ic")}<div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in why)
    strip = ''.join(f'<a href="{photo(c, i)[0]}" class="strip__item" data-lightbox>{pimg(c, i, a)}</a>' for c, i, a in [
        ('photovoltaik', 4, 'Photovoltaikanlage auf einem Einfamilienhaus'), ('poolbau', 1, 'Neu gebauter Pool'),
        ('innenausbau', 13, 'Neues Bad nach dem Innenausbau'), ('gebaeude-vn', 4, 'Fertig saniertes Haus'),
        ('elektro', 1, 'Speicher und Wechselrichter'), ('gebaeudeausbau', 3, 'Outdoor-Küche')])
    body = f'''<section class="hero hero--home">
  {img(ai('hero'), 'Modernes Einfamilienhaus mit Photovoltaikanlage auf dem Dach und Pool im Garten', 'hero__bg', 2160, 1215, lazy=False)}
  <div class="wrap hero__in">
    <div>
      <p class="eyebrow">S&amp;R Bau GmbH · Meisterbetrieb in Frechen</p>
      <h1>Modernes <span class="pill">{pimg('photovoltaik', 9, '')}</span> Bauen.<br>Zeitlose <span class="pill pill--2">{pimg('poolbau', 2, '')}</span> Qualität.</h1>
    </div>
    <div class="hero__side">
      <p>Photovoltaik, Elektroinstallationen, Gebäude- und Innenausbau und Poolbau – geplant und umgesetzt aus einer Hand.</p>
      <div class="btns"><a class="btn btn--accent" href="kontakt.html#anfrage">Kontaktieren Sie uns</a><a class="btn btn--line" href="{PHONE_HREF}">{icon('phone')} {PHONE}</a></div>
    </div>
  </div>
</section>
{overlap('Perfektion in jedem Detail.<br>Wir sind S&amp;R Bau.', '<p>Als regionaler Meisterbetrieb mit Sitz in Frechen bieten wir unseren Kunden fachgerechte Beratung, präzise Planung und professionelle Umsetzung. Unser Ziel: effiziente, nachhaltige und maßgeschneiderte Lösungen für Privat- und Geschäftskunden.</p><p>Mit 20 Jahren Erfahrung im Bauwesen und einem Meistertitel im Elektrobereich sind wir weit mehr als ein gewöhnliches Bauunternehmen.</p>', f'<a class="link" href="ueber-uns.html">Mehr über uns {icon("arrow-up")}</a>')}
{ticker()}
<section class="sec sec--dark">
  <div class="wrap">
    {head2('Was wir für Sie<br>umsetzen', 'Wir schaffen Räume, die begeistern – mit fünf Gewerken aus einer Hand und einem Meistertitel im Elektrobereich.')}
    <div class="svcs">{svc}</div>
  </div>
</section>
<section class="sec sec--dark sec--flush">
  <div class="wrap">
    {head2('Referenzprojekte', 'Jedes Objekt spiegelt unsere Leidenschaft für Qualität, Präzision und innovative Lösungen wider. Wählen Sie einen Bereich.')}
    {projects_accordion()}
  </div>
</section>
<section class="sec sec--light">
  <div class="wrap why">
    <div>
      {head2('Warum Kunden uns<br>vertrauen', 'Wir glauben daran, dass jedes Projekt einzigartig ist, und setzen deshalb auf individuelle Beratung und maßgeschneiderte Lösungen.', 'h2row--stack')}
      <ul class="why__list">{why_html}</ul>
    </div>
    <div class="why__media" data-reveal>
      {img(ai('meister'), 'Elektromeister auf einem Dach mit Solarmodulen', '', 1620, 2160)}
      <div class="badge"><b data-count="20">20</b><span>Jahre Erfahrung<br>im Bauwesen</span></div>
      <a class="why__mini" href="ueber-uns.html">{img(ai('beratung'), 'Beratung mit Bauplan')}<span>Planung &amp; Beratung</span></a>
    </div>
  </div>
</section>
<section class="stats">
  <div class="wrap stats__in">
    <div><b data-count="20">20</b><span>Jahre Erfahrung im Bauwesen</span></div>
    <div><b data-count="5">5</b><span>Gewerke aus einer Hand</span></div>
    <div><b data-count="2">2</b><span>Geschäftsführer, ein Ansprechpartner</span></div>
    <div><b>HWK</b><span>Meisterbetrieb, Handwerkskammer zu Köln</span></div>
  </div>
</section>
{reviews()}
{faq()}
<section class="sec sec--light sec--tight">
  <div class="wrap">
    {head2('Ein Blick auf unsere Baustellen', 'Echte Fotos aus unseren Projekten in Frechen und Umgebung.')}
    <div class="strip gal">{strip}</div>
  </div>
</section>'''
    page('index.html', 'S&R Bau GmbH – Meisterbetrieb in Frechen | Photovoltaik, Elektro, Ausbau, Poolbau',
         'S&R Bau GmbH, Meisterbetrieb in Frechen: Photovoltaikanlagen, Elektroinstallationen, Gebäudeausbau, Innenausbau und Poolbau aus einer Hand.',
         'index.html', body, ai('hero'))


# ---------------------------------------------------------------- services

def build_service(s):
    slug, title, short, aiimg, ic, cat = s
    d = SERVICE_DETAIL[slug]
    pts = ''.join(f'<li data-reveal><span>{str(i + 1).zfill(2)}</span><h3>{t}</h3><p>{x}</p></li>' for i, (t, x) in enumerate(d['points']))
    items = [(cat, i + 1, d['cap']) for i in range(len(PHOTOS[cat]))]
    vn = f'<a class="btn btn--line-dark" href="{slug}-vorher-nachher.html">{title} Vorher/Nachher {icon("arrow")}</a>' if slug in ('innenausbau', 'gebaeudeausbau') else ''
    others = ''.join(f'<a class="mini" href="{o[0]}.html">{img(ai(o[3]), o[1])}<span>{o[1]}{icon("arrow-up")}</span></a>' for o in SERVICES if o[0] != slug)
    body = f'''{pagehero('Leistungen', title, d['lead'], ai(aiimg), title)}
{overlap(title, f"<p>{d['statement']}</p>", f'<a class="link" href="kontakt.html#anfrage">Angebot anfragen {icon("arrow-up")}</a>')}
<section class="sec sec--dark">
  <div class="wrap">
    {head2('Leistungsumfang', short)}
    <ol class="pts">{pts}</ol>
  </div>
</section>
<section class="sec sec--light" id="projekte">
  <div class="wrap">
    {head2(f'{title} – Projekte', f'{len(PHOTOS[cat])} Fotos aus unseren Projekten. Tippen Sie auf ein Bild für die Großansicht.')}
    {gallery(items)}
    {f'<div class="btns btns--c">{vn}</div>' if vn else ''}
  </div>
</section>
<section class="sec sec--light sec--tight sec--line">
  <div class="wrap"><h2 class="h-sm">Weitere Leistungen</h2><div class="minis">{others}</div></div>
</section>
'''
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
        extra = f'<section class="sec sec--light sec--line"><div class="wrap">{head2("Weitere Bilder", f"{title} – S&amp;R Bau GmbH")}{gallery([(cat, i, f"S&R Bau GmbH {title}") for i in rest])}</div></section>'
    body = f'''{pagehero('Leistungen', f'{title}<br>Vorher / Nachher', 'Ziehen Sie den Regler und sehen Sie selbst, was aus den Räumen geworden ist.', hero, title)}
<section class="sec sec--light" id="mehr">
  <div class="wrap">
    {head2('Vorher. Nachher.', 'Jedes Objekt spiegelt unsere Leidenschaft für Qualität, Präzision und saubere Ausführung wider.')}
    <div class="compares">{comps}</div>
  </div>
</section>
{extra}
'''
    page(f'{slug}.html', f'{title} Vorher/Nachher – S&R Bau GmbH', f'{title} Vorher/Nachher: Projekte der S&R Bau GmbH aus Frechen im Vergleich.', slug + '.html', body, hero)


def build_refs():
    chips = '<button class="chip is-on" data-filter="all">Alle</button>' + ''.join(
        f'<button class="chip" data-filter="{c}">{t} <small>{len(PHOTOS[c])}</small></button>' for c, (_, t) in PROJ.items())
    items = []
    for c, (_, t) in PROJ.items():
        items += [(c, i + 1, f'{t} – S&R Bau GmbH') for i in range(len(PHOTOS[c]))]
    body = f'''{pagehero('Referenzprojekte', 'Unsere Referenzen – Qualität, die überzeugt', 'Entdecken Sie eine Auswahl unserer erfolgreich abgeschlossenen Projekte.', photo('gebaeude-vn', 4)[0], 'Fertig saniertes Haus')}
{overlap('Projekte, auf die<br>wir stolz sind.', '<p>Jedes Objekt spiegelt unsere Leidenschaft für Qualität, Präzision und innovative Lösungen wider. Lassen Sie sich von der Vielfalt unserer Arbeit inspirieren – ob im Elektrobau, Trockenbau oder im Garten- und Landschaftsbau. Jedes Projekt ist ein Zeugnis unserer Kompetenz und unseres Engagements.</p>')}
<section class="sec sec--dark sec--flush">
  <div class="wrap">{head2('Nach Bereich', 'Fünf Gewerke, ein Ansprechpartner. Wählen Sie einen Bereich für die Projektseite.')}{projects_accordion()}</div>
</section>
<section class="sec sec--light">
  <div class="wrap">
    <div class="h2row"><h2>Alle Projekte</h2><div class="chips" role="group" aria-label="Galerie filtern">{chips}</div></div>
    {gallery(items, filt=True)}
    <div class="btns btns--c"><a class="btn btn--line-dark" href="innenausbau-vorher-nachher.html">Innenausbau Vorher/Nachher {icon("arrow")}</a><a class="btn btn--line-dark" href="gebaeudeausbau-vorher-nachher.html">Gebäudeausbau Vorher/Nachher {icon("arrow")}</a></div>
  </div>
</section>
'''
    page('referenzprojekte.html', 'Referenzprojekte – S&R Bau GmbH', 'Referenzprojekte der S&R Bau GmbH: Photovoltaik, Elektroinstallationen, Innenausbau, Gebäudeausbau und Poolbau.',
         'referenzprojekte.html', body, photo('gebaeude-vn', 4)[0])


def build_about():
    leist = [('Wallbox &amp; E-Mobility', 'Ladeinfrastruktur für Elektroautos'), ('Beleuchtungssysteme', 'Moderne LED- und Außenbeleuchtung'),
             ('Zählerschränke &amp; Sicherungskästen', 'Installation &amp; Modernisierung')]
    pts = ''.join(f'<li data-reveal><span>{str(i + 1).zfill(2)}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(leist))
    why = ['Persönliche Beratung vor Ort', 'Planung &amp; Umsetzung aus einer Hand', 'Faire Preise &amp; transparente Angebote', 'Saubere &amp; termingerechte Ausführung']
    why_html = ''.join(f'<li>{icon("check", "ic why__ic why__ic--sm")}<h3>{w}</h3></li>' for w in why)
    body = f'''{pagehero('Über uns', 'Über uns', 'Als regionaler Meisterbetrieb mit Sitz in Frechen bieten wir unseren Kunden fachgerechte Beratung, präzise Planung und professionelle Umsetzung.', ai('team'), 'Team von S&R Bau bei der Planung')}
{overlap('Willkommen bei<br>S&amp;R Bau GmbH!', '<p>Mit 20 Jahren Erfahrung im Bauwesen und einem Meistertitel im Elektrobereich sind wir weit mehr als ein gewöhnliches Bauunternehmen. Wir glauben daran, dass jedes Projekt einzigartig ist, und setzen deshalb auf individuelle Beratung und maßgeschneiderte Lösungen.</p><p>Unser Leistungsspektrum reicht vom Elektrobau über den Trockenbau bis hin zum Garten- und Landschaftsbau und dem umfassenden Innenausbau. Wir setzen auf modernste Technologien und nachhaltige Materialien, um Ihre Vision in die Realität umzusetzen. Vertrauen Sie auf unsere Leidenschaft und Expertise – wir machen Ihr Projekt zu etwas ganz Besonderem.</p>')}
<section class="sec sec--light">
  <div class="wrap why">
    <div>{head2('Warum wir?', 'Unser Ziel: effiziente, nachhaltige und maßgeschneiderte Lösungen für Privat- und Geschäftskunden.', 'h2row--stack')}<ul class="why__list why__list--plain">{why_html}</ul></div>
    <div class="why__media" data-reveal>{img('assets/img/brand/visitenkarte.jpg', 'Visitenkarte der S&R Bau GmbH', '', 848, 672)}<div class="badge"><b data-count="20">20</b><span>Jahre Erfahrung<br>im Bauwesen</span></div></div>
  </div>
</section>
<section class="sec sec--dark">
  <div class="wrap">
    {head2('Elektro aus Meisterhand', 'Unsere Leistungen im Elektrobereich – und alles, was Ihr Gebäude sonst noch braucht.')}
    <ol class="pts pts--3">{pts}</ol>
  </div>
</section>
<section class="sec sec--light">
  <div class="wrap">
    {head2('Geschäftsführung', 'Zwei Geschäftsführer, ein Ansprechpartner für Ihr Projekt.')}
    <div class="people">
      <article data-reveal><span class="people__role">Geschäftsführer</span><h3>Luigi Ruggiero</h3><p>Verantwortlich für die Organisation, Koordination und Überwachung aller Bauarbeiten auf der Baustelle – und Ihr Ansprechpartner für die gesamte Projektabwicklung, von der Planung bis zur erfolgreichen Fertigstellung.</p></article>
      <article data-reveal><span class="people__role">Geschäftsführer · Elektromeister</span><h3>Lukasz Komuda</h3><p>Zertifizierter Fachmann für Elektroarbeiten mit höchster Qualität und Sicherheit. Verantwortlich für moderne Elektroinstallationen, Haustechnik und intelligente Gebäudelösungen.</p></article>
      <figure class="people__sign" data-reveal>{img('assets/img/brand/schild.jpg', 'Leistungsschild der S&R Bau GmbH: Elektrotechnik, Solar & Photovoltaik, Poolbau, Trockenbau, Bodenlegen, Verleih von Baugerüst, Bau- & Projektleitung', '', 1200, 1800)}</figure>
    </div>
  </div>
</section>
{reviews()}
'''
    page('ueber-uns.html', 'Über uns – S&R Bau GmbH, Meisterbetrieb in Frechen', 'S&R Bau GmbH: regionaler Meisterbetrieb in Frechen mit 20 Jahren Erfahrung im Bauwesen und Meistertitel im Elektrobereich.',
         'ueber-uns.html', body, ai('team'))


def build_contact():
    body = f'''{pagehero('Kontakt', 'Kontakt', 'Haben Sie Fragen oder wünschen Sie ein individuelles Angebot? Kontaktieren Sie uns – wir freuen uns auf Ihr Projekt!', ai('beratung'), 'Beratung mit Bauplan', btn=False)}
<section class="ovl ovl--contact" id="mehr">
  <div class="wrap"><div class="ovl__card contact">
    <div class="contact__info">
      <h2>S&amp;R Bau GmbH</h2>
      <p>Meisterbetrieb · Frechen, Nordrhein-Westfalen</p>
      <ul>
        <li>{icon('phone')}<div><small>Telefon</small><a href="{PHONE_HREF}">{PHONE}</a></div></li>
        <li>{icon('mail')}<div><small>E-Mail</small><a href="mailto:{MAIL}">{MAIL}</a></div></li>
        <li>{icon('pin')}<div><small>Anschrift</small><span>{ADDRESS}</span></div></li>
      </ul>
      <a class="btn btn--line-dark" href="{MAPS}" target="_blank" rel="noopener">Google Map {icon('arrow-up')}</a>
    </div>
    {form('Ihre Anfrage an S&amp;R Bau')}
  </div></div>
</section>
{faq('beratung')}'''
    page('kontakt.html', 'Kontakt – S&R Bau GmbH, Frechen', f'Kontakt zur S&R Bau GmbH in Frechen: Telefon {PHONE}, E-Mail {MAIL}.', 'kontakt.html', body, ai('beratung'))


def legal(file, title, inner):
    body = f'''<section class="sec sec--light legalsec">
  <div class="wrap"><p class="eyebrow eyebrow--dark"><a href="index.html">Home</a> / {title}</p><h1>{title}</h1><div class="legal">{inner}</div></div>
</section>'''
    page(file, f'{title} – S&R Bau GmbH', f'{title} der S&R Bau GmbH, Frechen.', file, body, light=True)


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

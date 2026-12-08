"""Builds every page of the new sundr-bau.de.

Content, structure and project photos come from the old sundr-bau.de (crawled 2026-12-08).
Project photos: tools/photos.json (made from the old galleries, duplicates removed).
Run from the repo root:  python tools/build.py
"""
import html, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHOTOS = json.loads((ROOT / 'tools/photos.json').read_text(encoding='utf-8'))
e = html.escape

PHONE = '+49 173 7317542'
PHONE_HREF = 'tel:+491737317542'
MAIL = 'info@sundr-bau.de'
ADDRESS = 'Schützenstraße 10, 50226 Frechen'
MAPS = 'https://www.google.com/maps/search/?api=1&query=Sch%C3%BCtzenstra%C3%9Fe+10+50226+Frechen'

SERVICES = [
    # slug, title, short text, ai image, icon, photo category
    ('photovoltaikanlagen', 'Photovoltaikanlagen', 'Planung, Lieferung und Montage moderner Solaranlagen zur nachhaltigen Energiegewinnung.', 'pv', 'sun', 'photovoltaik'),
    ('elektroinstallationen', 'Elektroinstallationen', 'Fachgerechte Elektroarbeiten, moderne Installationen und smarte Lösungen für Ihr Gebäude.', 'elektro', 'bolt', 'elektro'),
    ('gebaeudeausbau', 'Gebäudeausbau', 'Komplette Ausbau- und Renovierungsarbeiten für Häuser und Wohnungen – von A bis Z.', 'gebaeude', 'house', 'gebaeudeausbau'),
    ('innenausbau', 'Innenausbau', 'Komplette Ausbau- und Renovierungsarbeiten für Häuser und Wohnungen – von A bis Z.', 'innen', 'layers', 'innenausbau'),
    ('poolbau', 'Poolbau', 'Individuelle Planung und Bau von Schwimmbädern – von klassischen Pools bis zu modernen Wellnessanlagen.', 'pool', 'wave', 'poolbau'),
]

# Same menu as the old site
MENU = [
    ('referenzprojekte.html', 'Referenzprojekte'),
    ('photovoltaikanlagen.html', 'Photovoltaikanlagen'),
    ('elektroinstallationen.html', 'Elektroinstallationen'),
    ('innenausbau.html', 'Innenausbau'),
    ('innenausbau-vorher-nachher.html', 'Innenausbau Vorher/Nachher'),
    ('gebaeudeausbau.html', 'Gebäudeausbau'),
    ('gebaeudeausbau-vorher-nachher.html', 'Gebäudeausbau Vorher/Nachher'),
    ('poolbau.html', 'Poolbau'),
    ('ueber-uns.html', 'Über uns'),
    ('kontakt.html', 'Kontakt'),
]

ICONS = {
    'sun': '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    'bolt': '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
    'house': '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    'layers': '<path d="m12 3 9 5-9 5-9-5z"/><path d="m3 13 9 5 9-5"/>',
    'wave': '<path d="M2 16c2 0 2-1.5 4-1.5S8 16 10 16s2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5"/><path d="M2 20c2 0 2-1.5 4-1.5S8 20 10 20s2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5"/><path d="M8 13V5a2 2 0 0 1 4 0M16 13V5a2 2 0 0 0-4 0M8 8h8"/>',
    'arrow': '<path d="M9 6l6 6-6 6"/>',
    'arrow-up': '<path d="M7 17 17 7M9 7h8v8"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    'check': '<path d="M5 12.5 10 17 19 7"/>',
    'close': '<path d="M6 6l12 12M18 6 6 18"/>',
    'quote': '<path d="M7 7h4v4c0 3-1.5 5-4 6M15 7h4v4c0 3-1.5 5-4 6"/>',
}


def icon(name, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def img(src, alt, cls='', w=None, h=None, lazy=True, sizes=None):
    attrs = [f'src="{src}"', f'alt="{e(alt)}"']
    if w and h:
        attrs += [f'width="{w}"', f'height="{h}"']
    if cls:
        attrs.append(f'class="{cls}"')
    if lazy:
        attrs.append('loading="lazy" decoding="async"')
    return '<img ' + ' '.join(attrs) + '>'


def ai(name):
    return f'assets/img/ai/{name}.jpg'


def photo(cat, i):
    p = PHOTOS[cat][i - 1]
    return 'assets/img/projekte/' + p['file'], p['w'], p['h']


# ---------------------------------------------------------------- chrome

def header(active):
    def link(href, label):
        cur = ' aria-current="page"' if href == active else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    leist = ''.join(link(f'{s[0]}.html', s[1]) for s in SERVICES)
    leist += link('innenausbau-vorher-nachher.html', 'Innenausbau Vorher/Nachher')
    leist += link('gebaeudeausbau-vorher-nachher.html', 'Gebäudeausbau Vorher/Nachher')
    in_leist = active in [f'{s[0]}.html' for s in SERVICES] + ['innenausbau-vorher-nachher.html', 'gebaeudeausbau-vorher-nachher.html']
    menu = '\n      '.join(
        f'<a href="{h}"{" aria-current=page" if h == active else ""}><span>{str(i + 1).zfill(2)}</span>{t}</a>'
        for i, (h, t) in enumerate(MENU))
    return f'''<header class="nav" data-nav>
  <a class="brand" href="index.html" aria-label="S&amp;R Bau GmbH – Startseite">
    <img src="assets/img/brand/mark.png" alt="" width="240" height="168"><span><b>S&amp;R Bau</b><small>Meisterbetrieb</small></span>
  </a>
  <nav class="nav__pill" aria-label="Hauptmenü">
    {link('index.html', 'Home')}
    <div class="nav__drop{' is-active' if in_leist else ''}">
      <button type="button" aria-expanded="false">Leistungen<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
      <div class="nav__menu">{leist}</div>
    </div>
    {link('referenzprojekte.html', 'Referenzprojekte')}
    {link('ueber-uns.html', 'Über uns')}
    {link('kontakt.html', 'Kontakt')}
  </nav>
  <a class="btn btn--glass nav__cta" href="kontakt.html#anfrage">Angebot anfragen {icon('arrow')}</a>
  <button class="nav__burger" type="button" aria-label="Menü öffnen" aria-expanded="false" aria-controls="overlay"><span></span><span></span></button>
</header>
<div class="overlay" id="overlay" hidden>
  <div class="overlay__inner">
    <button class="overlay__close" type="button" aria-label="Menü schließen">{icon('close')}</button>
    <nav class="overlay__nav" aria-label="Alle Seiten">
      <a href="index.html"{" aria-current=page" if active == "index.html" else ""}><span>00</span>Home</a>
      {menu}
    </nav>
    <div class="overlay__foot">
      <a href="{PHONE_HREF}">{icon('phone')} {PHONE}</a>
      <a href="mailto:{MAIL}">{icon('mail')} {MAIL}</a>
      <span>{icon('pin')} {ADDRESS}</span>
    </div>
  </div>
</div>'''


def footer():
    cols = '\n'.join(f'<a href="{h}">{t}</a>' for h, t in MENU)
    return f'''<footer class="foot panel panel--dark">
  <div class="foot__top">
    <a class="foot__logo" href="index.html"><img src="assets/img/brand/logo-white.png" alt="S&amp;R Bau GmbH" width="640" height="582" loading="lazy"></a>
    <nav class="foot__nav" aria-label="Seiten">{cols}</nav>
    <a class="btn btn--line-light" href="kontakt.html#anfrage">Angebot anfragen {icon('arrow')}</a>
  </div>
  <div class="foot__cta">
    <h2 class="h-statement">Haben Sie Fragen oder wünschen Sie ein individuelles Angebot?</h2>
    <form class="foot__form" data-mailto="Rückrufbitte über die Website">
      <label class="sr" for="cb">Telefonnummer oder E-Mail</label>
      <input id="cb" name="kontakt" type="text" placeholder="Ihre Telefonnummer oder E-Mail" required>
      <button class="btn btn--accent" type="submit">Rückruf anfordern {icon('arrow')}</button>
    </form>
    <p class="foot__direct"><a href="{PHONE_HREF}">{PHONE}</a><span class="sep"> · </span><a href="mailto:{MAIL}">{MAIL}</a></p>
  </div>
  <div class="foot__bottom">
    <span>© 2026 <b>S&amp;R Bau GmbH</b> · Meisterbetrieb · {ADDRESS}</span>
    <span><a href="impressum.html">Impressum</a><i>|</i><a href="datenschutz.html">Datenschutzerklärung</a></span>
    <span>Handwerkskammer zu Köln</span>
  </div>
</footer>'''


LIGHTBOX = f'''<div class="lightbox" hidden>
  <button class="lightbox__close" type="button" aria-label="Schließen">{icon('close')}</button>
  <button class="lightbox__prev" type="button" aria-label="Vorheriges Bild">{icon('arrow')}</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <button class="lightbox__next" type="button" aria-label="Nächstes Bild">{icon('arrow')}</button>
</div>'''


def page(file, title, desc, active, body, hero_img=None):
    preload = f'<link rel="preload" as="image" href="{hero_img}">' if hero_img else ''
    html_doc = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#eef1f5">
<link rel="icon" type="image/png" href="assets/img/brand/favicon.png">
<link rel="apple-touch-icon" href="assets/img/brand/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/intertight-latin.woff2" as="font" type="font/woff2" crossorigin>
{preload}
<link rel="stylesheet" href="assets/css/site.css">
<script src="assets/js/site.js" defer></script>
</head>
<body>
<a class="skip" href="#inhalt">Zum Inhalt springen</a>
{body}
{footer()}
{LIGHTBOX}
</body>
</html>
'''
    (ROOT / file).write_text(html_doc, encoding='utf-8')


def marquee(words, big=False):
    items = ''.join(f'<span>/ {w}</span><i>•</i>' for w in words)
    cls = 'marquee marquee--big' if big else 'marquee'
    return f'<div class="{cls}" aria-hidden="true"><div class="marquee__track">{items}{items}</div></div>'


MARQUEE = ['Photovoltaikanlagen', 'Elektroinstallationen', 'Gebäudeausbau', 'Innenausbau', 'Poolbau', 'Meisterbetrieb in Frechen', 'Perfektion in jedem Detail']


def form_card(title='Nur wenige Klicks bis zu Ihrem Angebot!', tag='Kostenlos', cls=''):
    opts = ''.join(f'<option>{s[1]}</option>' for s in SERVICES)
    return f'''<form class="formcard {cls}" data-mailto="Angebotsanfrage über die Website" id="anfrage">
  <div class="formcard__tabs"><span class="chip chip--accent">{tag}</span><span>Projekt kurz beschreiben</span></div>
  <h2>{title}</h2>
  <p>Haben Sie Fragen oder wünschen Sie ein individuelles Angebot? Kontaktieren Sie uns – wir freuen uns auf Ihr Projekt!</p>
  <label><span>Name</span><input name="Name" autocomplete="name" required></label>
  <label><span>Telefon</span><input name="Telefon" type="tel" autocomplete="tel"></label>
  <label><span>E-Mail</span><input name="E-Mail" type="email" autocomplete="email" required></label>
  <label><span>Leistung</span><select name="Leistung"><option value="">Bitte wählen</option>{opts}<option>Sonstiges</option></select></label>
  <label class="formcard__msg"><span>Nachricht</span><textarea name="Nachricht" rows="2"></textarea></label>
  <button class="btn btn--dark btn--block" type="submit">Anfrage senden {icon('plus')}</button>
  <small>Ihre Anfrage öffnet Ihr E-Mail-Programm. Hinweise im <a href="datenschutz.html">Datenschutz</a>.</small>
</form>'''


def subhero(active, kicker, title, text, image, alt, extra=''):
    return f'''{header(active)}
<main id="inhalt">
<section class="panel panel--hero panel--sub">
  <div class="hero">
    {img(image, alt, 'hero__img', lazy=False)}
    <div class="hero__shade"></div>
    <div class="hero__copy">
      <p class="crumb"><a href="index.html">Home</a> / {kicker}</p>
      <h1>{title}</h1>
      <p class="hero__lead">{text}</p>
      {extra}
    </div>
  </div>
</section>
{marquee(MARQUEE)}'''


def gallery(items, cat_labels=None, filt=False):
    """items: list of (cat, index, caption)"""
    out = []
    for cat, i, cap in items:
        src, w, h = photo(cat, i)
        data = f' data-cat="{cat}"' if filt else ''
        out.append(f'<a class="gal__item" href="{src}" data-lightbox{data}>{img(src, cap, "", w, h)}<span>{e(cap)}</span></a>')
    return '<div class="gal">' + ''.join(out) + '</div>'


def cta_band():
    return f'''<section class="panel panel--soft cta">
  <p class="kicker">Ihr Projekt</p>
  <h2 class="h-statement">Modernes Bauen. Zeitlose Qualität.<br>Lassen Sie uns über Ihr Vorhaben sprechen.</h2>
  <div class="btns btns--center">
    <a class="btn btn--dark" href="kontakt.html#anfrage">Kontaktieren Sie uns {icon('arrow')}</a>
    <a class="btn btn--line" href="{PHONE_HREF}">Telefon: {PHONE}</a>
  </div>
</section>'''


# ---------------------------------------------------------------- home

def build_home():
    steps = [
        ('Persönliche Beratung vor Ort', 'Wir kommen zu Ihnen, sehen uns Gebäude, Dach oder Grundstück an und hören zu, was Sie vorhaben.'),
        ('Planung & Umsetzung aus einer Hand', 'Präzise Planung und professionelle Umsetzung durch einen Ansprechpartner – vom Elektrobau bis zum Innenausbau.'),
        ('Faire Preise & transparente Angebote', 'Sie erhalten ein klares Angebot ohne versteckte Posten, damit Sie sicher entscheiden können.'),
        ('Saubere & termingerechte Ausführung', 'Wir arbeiten sauber, zuverlässig und halten, was wir absprechen – bis zur erfolgreichen Fertigstellung.'),
    ]
    steps_html = ''.join(
        f'<li class="step{" is-on" if i == 1 else ""}" tabindex="0"><div class="step__top"><h3>{t}</h3><span>{str(i + 1).zfill(2)}</span></div><p>{d}</p></li>'
        for i, (t, d) in enumerate(steps))

    svc_line = ''.join(
        f'''<a class="tl__item{" is-on" if i == 2 else ""}" href="{s[0]}.html"><span class="tl__dot">{icon(s[4])}</span><b>{s[1]}</b><small>{s[2]}</small></a>'''
        for i, s in enumerate(SERVICES))

    team = [
        ('meister', 'Elektromeister', 'Zertifizierter Fachmann für Elektroarbeiten mit höchster Qualität und Sicherheit.', 'Lukasz Komuda'),
        ('team', 'Geschäftsführer', 'Verantwortlich für die Organisation, Koordination und Überwachung aller Bauarbeiten auf der Baustelle.', 'Luigi Ruggiero'),
        ('beratung', 'Projektabwicklung', 'Ihr Ansprechpartner für die gesamte Projektabwicklung – von der Planung bis zur erfolgreichen Fertigstellung.', 'Luigi Ruggiero'),
        ('wallbox', 'Elektro- und Gebäudetechnik', 'Fachkräfte für moderne Elektroinstallationen, Haustechnik und intelligente Gebäudelösungen.', 'Lukasz Komuda'),
    ]
    team_html = ''.join(
        f'<article class="bcard">{img(ai(a), t)}<h3>{t}</h3><p>{d}</p><span class="bcard__name">{n}</span></article>'
        for a, t, d, n in team)

    reviews = [
        ('Salvatore Vella', 'Kunde', 'Ich kann <b>S&amp;R Bau</b> definitiv weiterempfehlen! Erstklassige Arbeit und jederzeit erreichbar. Sie haben all meine Wünsche erfüllt. Was mich am meisten gefreut hat, ist, dass Sie sauber und sehr zuverlässig arbeiten. Danke für alles!'),
        ('Antonino Marotta', 'Kunde', 'Sehr nette, freundliche Mitarbeiter und vor allem saubere und perfekte Arbeit – sehr zufrieden, immer wieder gerne.'),
        ('Andreas Brauner', 'Kunde', 'Eigentlich 5 Sterne wert … Aber es muss immer Luft nach oben bleiben! Alle Arbeiten sorgfältig und präzise ausgeführt. Wenn Probleme auftauchten oder Abstimmungen getroffen werden mussten, wurden diese freundlich und offen kommuniziert! Und das Beste: diese wurden eingehalten und umgesetzt!'),
    ]
    rev_html = ''.join(
        f'<article class="rcard{" is-on" if i == 1 else ""}" tabindex="0"><header><h3>{n}</h3><span>{r}</span></header>{icon("quote", "rcard__q")}<p>{t}</p></article>'
        for i, (n, r, t) in enumerate(reviews))
    rev_html += f'<a class="rcard rcard--cta" href="kontakt.html#anfrage"><header><h3>Ihr Projekt</h3><span>Als Nächstes?</span></header><p>Erzählen Sie uns, was Sie vorhaben – wir melden uns schnell mit einer ehrlichen Einschätzung.</p><span class="btn btn--accent btn--sm">Anfrage starten {icon("arrow")}</span></a>'

    p1 = photo('photovoltaik', 9)
    thumbs = [photo('photovoltaik', 4), photo('poolbau', 1), photo('innenausbau', 13), photo('gebaeude-vn', 4)]
    thumb_html = ''.join(f'<figure class="float float--{i + 1}" data-par="{[0.06, -0.05, 0.08, -0.07][i]}">{img(s, "Projektfoto S&R Bau", "", w, h)}</figure>' for i, (s, w, h) in enumerate(thumbs))

    body = f'''{header('index.html')}
<main id="inhalt">
<section class="panel panel--hero">
  <div class="hero hero--home">
    {img(ai('hero'), 'Modernes Einfamilienhaus mit Photovoltaikanlage auf dem Dach und Pool im Garten', 'hero__img', 2160, 1215, lazy=False)}
    <div class="hero__shade"></div>
    <div class="hero__copy">
      <p class="hero__eyebrow"><span class="chip chip--glass">Meisterbetrieb in Frechen</span></p>
      <h1 data-split>Modernes Bauen.<br>Zeitlose Qualität.</h1>
      <p class="hero__lead">Perfektion in jedem Detail – Photovoltaik, Elektro, Gebäude- und Innenausbau und Poolbau aus einer Hand.</p>
      <div class="btns">
        <a class="btn btn--light" href="kontakt.html#anfrage">Kontaktieren Sie uns</a>
        <a class="btn btn--glass" href="{PHONE_HREF}">Telefon: {PHONE} {icon('arrow')}</a>
      </div>
    </div>
    {form_card(cls='formcard--hero')}
  </div>
</section>
{marquee(MARQUEE)}

<section class="panel intro" data-reveal>
  <p class="kicker">Dienstleistungen</p>
  <h2 class="h-statement">Wir schaffen Räume, die begeistern. Als regionaler Meisterbetrieb bieten wir fachgerechte Beratung, präzise Planung und professionelle Umsetzung.</h2>
  <div class="tl" data-timeline>
    <div class="tl__line"><i></i></div>
    {svc_line}
  </div>
</section>

<section class="panel facts" data-reveal>
  <div class="facts__stats">
    <span class="chip chip--line">Warum S&amp;R Bau</span>
    <p class="facts__intro">Weit mehr als ein gewöhnliches Bauunternehmen – mit Meistertitel im Elektrobereich.</p>
    <div class="stat"><b data-count="20">20</b><span>Jahre Erfahrung<br>im Bauwesen</span></div>
    <div class="stat"><b data-count="5">5</b><span>Gewerke aus<br>einer Hand</span></div>
    <div class="facts__tiles">
      {img(p1[0], 'Photovoltaikanlage von S&R Bau', 'tile', p1[1], p1[2])}
      <div class="tile tile--dark"><img src="assets/img/brand/mark.png" alt="" width="240" height="168"><span>Meisterbetrieb<br>Handwerkskammer Köln</span></div>
    </div>
  </div>
  <a class="tall" href="photovoltaikanlagen.html">
    {img(ai('meister'), 'Elektromeister auf einem Dach mit Solarmodulen', '', 1440, 1920)}
    <div class="tall__copy">
      <h3>Smarte, zuverlässige Solar- und Elektrolösungen für Ihr Zuhause</h3>
      <p>Planung, Lieferung und Montage moderner Solaranlagen – fachgerecht installiert von unserem Elektromeister.</p>
      <span class="btn btn--glass btn--sm">Mehr erfahren {icon('arrow')}</span>
    </div>
  </a>
  <div class="calc" data-calc>
    <p class="calc__title">Was bringt eine PV-Anlage auf Ihrem Dach?</p>
    <p class="calc__sub">Geschätzter Stromertrag pro Jahr</p>
    <p class="calc__big"><b data-calc-kwh>7.650</b> kWh <small>/ Jahr</small></p>
    <div class="calc__row"><div><small>Anlagengröße</small><b data-calc-kwp>9 kWp</b></div><div><small>Module ca.</small><b data-calc-mod>21</b></div></div>
    <input type="range" min="3" max="30" value="9" step="1" aria-label="Anlagengröße in kWp" data-calc-range>
    <div class="calc__scale"><span>3 kWp</span><span>30 kWp</span></div>
    <p class="calc__note">Unverbindliche Beispielrechnung mit ca. 850 kWh je kWp (Rheinland). Den genauen Wert ermitteln wir bei der Beratung vor Ort.</p>
  </div>
</section>

<section class="panel process" data-reveal>
  {thumb_html}
  <p class="kicker">Warum wir?</p>
  <h2 class="h-statement h-statement--center">Von der persönlichen Beratung vor Ort bis zur sauberen Übergabe – <b>Planung &amp; Umsetzung aus einer Hand.</b> Wir setzen auf modernste Technologien und nachhaltige Materialien, um Ihre Vision in die Realität umzusetzen.</h2>
  <ol class="steps">{steps_html}</ol>
</section>

<section class="panel benefits" data-reveal>
  <p class="kicker">Qualifikationen</p>
  <h2 class="h-statement">Meisterqualität und kurze Wege: ein Team, das Ihr Projekt von der Planung bis zur Fertigstellung begleitet.</h2>
  <div class="bcards">{team_html}</div>
</section>

<section class="panel panel--sky region" data-reveal>
  <p class="kicker">Frechen &amp; Umgebung</p>
  <h2 class="h-statement h-statement--center">Regional verwurzelt – Ihr Meisterbetrieb für Frechen, Köln und das Rheinland</h2>
  <div class="btns btns--center">
    <a class="btn btn--dark" href="kontakt.html#anfrage">Projekt anfragen</a>
    <a class="btn btn--line" href="{MAPS}" target="_blank" rel="noopener">Route planen {icon('arrow')}</a>
  </div>
  <div class="map">
    <img src="assets/img/brand/de-dots.svg" alt="" width="604" height="800" loading="lazy">
    <i class="map__ray map__ray--1"></i><i class="map__ray map__ray--2"></i><i class="map__ray map__ray--3"></i>
    <span class="map__city" style="left:15.6%;top:53.25%">Köln</span>
    <button class="map__pin is-open" type="button" style="left:12.6%;top:53.6%" aria-label="Standort Frechen">
      <span class="map__card">{icon('pin')}<b>S&amp;R Bau GmbH</b><small>{ADDRESS}<br>Telefon {PHONE}</small></span>
    </button>
  </div>
</section>

<section class="panel reviews" data-reveal>
  <p class="kicker">Referenzen Kunden</p>
  <h2 class="h-statement h-statement--center">Was unsere Kunden<br>sagen.</h2>
  <div class="rcards">{rev_html}</div>
</section>

<section class="panel panel--hero bigtype">
  <div class="hero hero--band">
    {img(ai('team'), 'Handwerker besprechen Baupläne auf der Baustelle', 'hero__img', 2160, 1215)}
    <div class="hero__shade hero__shade--soft"></div>
    {marquee(['Perfektion in jedem Detail', 'Modernes Bauen. Zeitlose Qualität', 'S&amp;R Bau GmbH'], big=True)}
  </div>
</section>
</main>'''
    page('index.html', 'S&R Bau GmbH – Meisterbetrieb in Frechen | Photovoltaik, Elektro, Ausbau, Poolbau',
         'S&R Bau GmbH, Meisterbetrieb in Frechen: Photovoltaikanlagen, Elektroinstallationen, Gebäudeausbau, Innenausbau und Poolbau aus einer Hand.',
         'index.html', body, ai('hero'))


# ---------------------------------------------------------------- services

SERVICE_DETAIL = {
    'photovoltaikanlagen': {
        'lead': 'Planung, Lieferung und Montage moderner Solaranlagen zur nachhaltigen Energiegewinnung – inklusive Speicher und Anschluss durch unseren Elektromeister.',
        'statement': 'Sauberer Strom vom eigenen Dach: Wir planen Ihre Photovoltaikanlage passend zu Dach, Verbrauch und Budget und übernehmen die komplette Montage.',
        'points': [('Planung', 'Dachbegutachtung vor Ort, Modulbelegung und Auslegung von Wechselrichter und Speicher.'),
                   ('Lieferung & Montage', 'Montage auf Steil- und Flachdach, inklusive Gerüst und sauberer Kabelführung.'),
                   ('Speicher & Zählerschrank', 'Stromspeicher, Zählerschrank-Modernisierung und fachgerechter Netzanschluss.'),
                   ('Wallbox & E-Mobility', 'Ladeinfrastruktur für Elektroautos – ideal kombiniert mit Ihrer PV-Anlage.')],
        'cap': 'Photovoltaikanlage S&R Bau GmbH',
    },
    'elektroinstallationen': {
        'lead': 'Fachgerechte Elektroarbeiten, moderne Installationen und smarte Lösungen für Ihr Gebäude – ausgeführt vom Meisterbetrieb.',
        'statement': 'Mit einem Meistertitel im Elektrobereich sind wir weit mehr als ein gewöhnliches Bauunternehmen: von der Steckdose bis zur kompletten Gewerbefläche.',
        'points': [('Wallbox & E-Mobility', 'Ladeinfrastruktur für Elektroautos.'),
                   ('Beleuchtungssysteme', 'Moderne LED- und Außenbeleuchtung.'),
                   ('Zählerschränke & Sicherungskästen', 'Installation und Modernisierung.'),
                   ('Gewerbe & Neubau', 'Komplette Elektroinstallation für Wohn- und Gewerbeflächen.')],
        'cap': 'Elektroinstallation S&R Bau GmbH',
    },
    'gebaeudeausbau': {
        'lead': 'Komplette Ausbau- und Renovierungsarbeiten für Häuser und Wohnungen – von A bis Z.',
        'statement': 'Anbau, Umbau oder Außenanlage: Wir koordinieren alle Gewerke auf der Baustelle und übergeben Ihr Projekt sauber und termingerecht.',
        'points': [('Anbau & Umbau', 'Mauerwerk, Decken und Bodenplatten – von der Baugrube bis zum fertigen Anbau.'),
                   ('Außenanlagen', 'Pflaster, Terrassen, Einfahrten, Tore und Outdoor-Küchen.'),
                   ('Baugerüst', 'Verleih und Stellung von Baugerüsten für Ihr Projekt.'),
                   ('Bau- & Projektleitung', 'Organisation, Koordination und Überwachung aller Bauarbeiten.')],
        'cap': 'Gebäudeausbau S&R Bau GmbH',
    },
    'innenausbau': {
        'lead': 'Komplette Ausbau- und Renovierungsarbeiten für Häuser und Wohnungen – von A bis Z.',
        'statement': 'Vom Rohbau zum Wohlfühlraum: Trockenbau, Böden, Bäder und Treppen aus einer Hand – mit modernen Technologien und nachhaltigen Materialien.',
        'points': [('Trockenbau', 'Wände, Decken, Vorsatzschalen und Einbauten wie Kaminwände.'),
                   ('Bodenlegen', 'Estrich, Fliesen und Bodenbeläge für Wohn- und Gewerbeflächen.'),
                   ('Badsanierung', 'Komplette Bäder – vom Rückbau bis zur fertigen Fliese.'),
                   ('Treppen & Dachausbau', 'Treppen, Dachgeschosse und Holzbalkendecken.')],
        'cap': 'Innenausbau S&R Bau GmbH',
    },
    'poolbau': {
        'lead': 'Individuelle Planung und Bau von Schwimmbädern – von klassischen Pools bis zu modernen Wellnessanlagen.',
        'statement': 'Ihr eigener Pool im Garten: Wir planen Form, Einstieg und Technik mit Ihnen und bauen ihn vom Aushub bis zum ersten Sprung ins Wasser.',
        'points': [('Planung', 'Form, Größe, Einstieg und Lage – passend zu Garten und Nutzung.'),
                   ('Bau', 'Aushub, Becken, Randsteine und Terrassenanschluss.'),
                   ('Technik & Elektro', 'Pumpen, Beleuchtung und Anschluss vom Elektromeister.'),
                   ('Wellness', 'Von klassischen Pools bis zu modernen Wellnessanlagen.')],
        'cap': 'Poolbau S&R Bau GmbH',
    },
}


def build_service(s):
    slug, title, short, aiimg, ic, cat = s
    d = SERVICE_DETAIL[slug]
    pts = ''.join(f'<li class="step" tabindex="0"><div class="step__top"><h3>{t}</h3><span>{str(i + 1).zfill(2)}</span></div><p>{x}</p></li>' for i, (t, x) in enumerate(d['points']))
    items = [(cat, i + 1, d['cap']) for i in range(len(PHOTOS[cat]))]
    vn = ''
    if slug in ('innenausbau', 'gebaeudeausbau'):
        vn = f'<a class="btn btn--line" href="{slug}-vorher-nachher.html">{title} Vorher/Nachher {icon("arrow")}</a>'
    others = ''.join(
        f'<a class="mini" href="{o[0]}.html">{img(ai(o[3]), o[1])}<span>{o[1]}</span>{icon("arrow-up")}</a>'
        for o in SERVICES if o[0] != slug)
    body = f'''{subhero(slug + '.html', 'Leistungen', title, d['lead'], ai(aiimg), title,
                       f'<div class="btns"><a class="btn btn--light" href="kontakt.html#anfrage">Angebot anfragen</a><a class="btn btn--glass" href="#projekte">Projekte ansehen {icon("arrow")}</a></div>')}
<section class="panel" data-reveal>
  <p class="kicker">{title}</p>
  <h2 class="h-statement">{d['statement']}</h2>
  <ol class="steps steps--plain">{pts}</ol>
</section>
<section class="panel" id="projekte" data-reveal>
  <div class="head-row"><div><p class="kicker">Referenzprojekte</p><h2 class="h-statement">{title} – Projekte von S&amp;R Bau</h2></div>{vn}</div>
  {gallery(items)}
</section>
<section class="panel" data-reveal>
  <p class="kicker">Weitere Leistungen</p>
  <div class="minis">{others}</div>
</section>
{cta_band()}
</main>'''
    page(f'{slug}.html', f'{title} – S&R Bau GmbH, Meisterbetrieb in Frechen', f'{title}: {short} S&R Bau GmbH aus Frechen.',
         slug + '.html', body, ai(aiimg))


def build_vn(slug, title, cat, pairs, rest, hero):
    comps = ''.join(f'''<figure class="compare" style="--pos:50%">
  {img(photo(cat, b)[0], f'{title} – Nachher', 'compare__base', *photo(cat, b)[1:])}
  <div class="compare__over">{img(photo(cat, a)[0], f'{title} – Vorher', '', *photo(cat, b)[1:])}</div>
  <span class="compare__tag compare__tag--l">Vorher</span><span class="compare__tag compare__tag--r">Nachher</span>
  <input type="range" min="0" max="100" value="50" aria-label="Vorher/Nachher vergleichen">
  <i class="compare__handle"></i>
</figure>''' for a, b in pairs)
    items = [(cat, i, f'S&R Bau GmbH {title}') for i in rest]
    body = f'''{subhero(slug + '.html', 'Leistungen', f'{title}<br>Vorher/Nachher', 'Ziehen Sie den Regler und sehen Sie selbst, was aus den Räumen geworden ist.', hero, title)}
<section class="panel" data-reveal>
  <p class="kicker">Vorher / Nachher</p>
  <h2 class="h-statement">Jedes Objekt spiegelt unsere Leidenschaft für Qualität, Präzision und saubere Ausführung wider.</h2>
  <div class="compares">{comps}</div>
</section>
{f'<section class="panel" data-reveal><p class="kicker">Weitere Bilder</p>{gallery(items)}</section>' if items else ''}
{cta_band()}
</main>'''
    page(f'{slug}.html', f'{title} Vorher/Nachher – S&R Bau GmbH', f'{title} Vorher/Nachher: Projekte der S&R Bau GmbH aus Frechen im Vergleich.', slug + '.html', body, hero)


# ---------------------------------------------------------------- referenzen

def build_refs():
    cats = [('photovoltaik', 'Photovoltaikanlagen'), ('elektro', 'Elektroinstallationen'), ('innenausbau', 'Innenausbau'),
            ('gebaeudeausbau', 'Gebäudeausbau'), ('poolbau', 'Poolbau')]
    chips = '<button class="chip chip--filter is-on" data-filter="all">Alle</button>' + ''.join(
        f'<button class="chip chip--filter" data-filter="{c}">{t} <small>{len(PHOTOS[c])}</small></button>' for c, t in cats)
    items = []
    for c, t in cats:
        items += [(c, i + 1, f'{t} – S&R Bau GmbH') for i in range(len(PHOTOS[c]))]
    cards = ''.join(
        f'<a class="bcard bcard--link" href="{s[0]}.html">{img(ai(s[3]), s[1])}<h3>{s[1]}</h3><p>{s[2]}</p><span class="bcard__name">{len(PHOTOS[s[5]])} Projektfotos {icon("arrow")}</span></a>'
        for s in SERVICES)
    body = f'''{subhero('referenzprojekte.html', 'Referenzprojekte', 'Unsere Referenzen – Qualität, die überzeugt', 'Entdecken Sie eine Auswahl unserer erfolgreich abgeschlossenen Projekte.', photo('gebaeude-vn', 4)[0], 'Fertig sanierte Hausfassade')}
<section class="panel" data-reveal>
  <p class="kicker">Referenzprojekte</p>
  <h2 class="h-statement">Jedes Objekt spiegelt unsere Leidenschaft für Qualität, Präzision und innovative Lösungen wider. Lassen Sie sich von der Vielfalt unserer Arbeit inspirieren – ob im Elektrobau, Trockenbau oder im Garten- und Landschaftsbau.</h2>
  <div class="bcards bcards--5">{cards}</div>
</section>
<section class="panel" data-reveal>
  <div class="head-row"><div><p class="kicker">Galerie</p><h2 class="h-statement">Alle Projekte</h2></div>
  <div class="filters" role="group" aria-label="Galerie filtern">{chips}</div></div>
  {gallery(items, filt=True)}
  <div class="btns btns--center"><a class="btn btn--line" href="innenausbau-vorher-nachher.html">Innenausbau Vorher/Nachher {icon("arrow")}</a><a class="btn btn--line" href="gebaeudeausbau-vorher-nachher.html">Gebäudeausbau Vorher/Nachher {icon("arrow")}</a></div>
</section>
{cta_band()}
</main>'''
    page('referenzprojekte.html', 'Referenzprojekte – S&R Bau GmbH', 'Referenzprojekte der S&R Bau GmbH: Photovoltaik, Elektroinstallationen, Innenausbau, Gebäudeausbau und Poolbau.',
         'referenzprojekte.html', body, photo('gebaeude-vn', 4)[0])


# ---------------------------------------------------------------- über uns

def build_about():
    why = ['Persönliche Beratung vor Ort', 'Planung & Umsetzung aus einer Hand', 'Faire Preise & transparente Angebote', 'Saubere & termingerechte Ausführung']
    why_html = ''.join(f'<li>{icon("check")}{e(w)}</li>' for w in why)
    leist = [('Wallbox & E-Mobility', 'Ladeinfrastruktur für Elektroautos'), ('Beleuchtungssysteme', 'moderne LED- und Außenbeleuchtung'),
             ('Zählerschränke & Sicherungskästen', 'Installation & Modernisierung')]
    leist_html = ''.join(f'<li class="step" tabindex="0"><div class="step__top"><h3>{a}</h3><span>{str(i + 1).zfill(2)}</span></div><p>{b}</p></li>' for i, (a, b) in enumerate(leist))
    body = f'''{subhero('ueber-uns.html', 'Über uns', 'Über uns', 'Als regionaler Meisterbetrieb mit Sitz in Frechen bieten wir unseren Kunden fachgerechte Beratung, präzise Planung und professionelle Umsetzung.', ai('team'), 'Team von S&R Bau bei der Planung')}
<section class="panel about" data-reveal>
  <div class="about__text">
    <p class="kicker">Willkommen bei S&amp;R Bau GmbH</p>
    <h2 class="h-statement">Unser Ziel: effiziente, nachhaltige und maßgeschneiderte Lösungen für Privat- und Geschäftskunden.</h2>
    <p>Mit 20 Jahren Erfahrung im Bauwesen und einem Meistertitel im Elektrobereich sind wir weit mehr als ein gewöhnliches Bauunternehmen. Wir glauben daran, dass jedes Projekt einzigartig ist, und setzen deshalb auf individuelle Beratung und maßgeschneiderte Lösungen.</p>
    <p>Unser Leistungsspektrum reicht vom Elektrobau über den Trockenbau bis hin zum Garten- und Landschaftsbau und dem umfassenden Innenausbau. Wir setzen auf modernste Technologien und nachhaltige Materialien, um Ihre Vision in die Realität umzusetzen. Vertrauen Sie auf unsere Leidenschaft und Expertise – wir machen Ihr Projekt zu etwas ganz Besonderem.</p>
  </div>
  <div class="about__side">
    <div class="whycard"><p class="kicker">Warum wir?</p><ul class="checks">{why_html}</ul></div>
    <div class="stat-row"><div class="stat"><b data-count="20">20</b><span>Jahre Erfahrung</span></div><div class="stat"><b data-count="2">2</b><span>Geschäftsführer</span></div></div>
  </div>
</section>
<section class="panel" data-reveal>
  <p class="kicker">Leistungen</p>
  <h2 class="h-statement">Elektro aus Meisterhand – und alles, was Ihr Gebäude sonst noch braucht.</h2>
  <ol class="steps steps--plain steps--3">{leist_html}</ol>
  <div class="duo">
    <figure>{img('assets/img/brand/visitenkarte.jpg', 'Visitenkarte der S&R Bau GmbH', '', 848, 672)}</figure>
    <figure>{img('assets/img/brand/schild.jpg', 'Leistungsschild der S&R Bau GmbH: Elektrotechnik, Solar & Photovoltaik, Poolbau, Trockenbau, Bodenlegen, Verleih von Baugerüst, Bau- & Projektleitung', '', 1200, 1800)}</figure>
  </div>
</section>
<section class="panel" data-reveal>
  <p class="kicker">Geschäftsführung</p>
  <div class="people">
    <article><h3>Luigi Ruggiero</h3><span>Geschäftsführer</span><p>Verantwortlich für die Organisation, Koordination und Überwachung aller Bauarbeiten auf der Baustelle – und Ihr Ansprechpartner für die gesamte Projektabwicklung, von der Planung bis zur erfolgreichen Fertigstellung.</p></article>
    <article><h3>Lukasz Komuda</h3><span>Geschäftsführer · Elektromeister</span><p>Zertifizierter Fachmann für Elektroarbeiten mit höchster Qualität und Sicherheit. Verantwortlich für moderne Elektroinstallationen, Haustechnik und intelligente Gebäudelösungen.</p></article>
  </div>
</section>
{cta_band()}
</main>'''
    page('ueber-uns.html', 'Über uns – S&R Bau GmbH, Meisterbetrieb in Frechen', 'S&R Bau GmbH: regionaler Meisterbetrieb in Frechen mit 20 Jahren Erfahrung im Bauwesen und Meistertitel im Elektrobereich.',
         'ueber-uns.html', body, ai('team'))


# ---------------------------------------------------------------- kontakt

def build_contact():
    body = f'''{subhero('kontakt.html', 'Kontakt', 'Kontakt', 'Haben Sie Fragen oder wünschen Sie ein individuelles Angebot? Kontaktieren Sie uns – wir freuen uns auf Ihr Projekt!', ai('beratung'), 'Beratung mit Bauplan')}
<section class="panel contact" data-reveal>
  <div class="contact__info">
    <img src="assets/img/brand/logo.png" alt="S&amp;R Bau GmbH Meisterbetrieb" width="640" height="582" class="contact__logo">
    <h2 class="h-statement">S&amp;R Bau GmbH</h2>
    <p>Frechen, Nordrhein-Westfalen</p>
    <ul class="contact__list">
      <li>{icon('phone')}<a href="{PHONE_HREF}">{PHONE}</a></li>
      <li>{icon('mail')}<a href="mailto:{MAIL}">{MAIL}</a></li>
      <li>{icon('pin')}<span>{ADDRESS}</span></li>
    </ul>
    <a class="btn btn--line" href="{MAPS}" target="_blank" rel="noopener">Google Map {icon('arrow')}</a>
  </div>
  {form_card('Ihre Anfrage an S&amp;R Bau', 'Anfrage')}
</section>
</main>'''
    page('kontakt.html', 'Kontakt – S&R Bau GmbH, Frechen', f'Kontakt zur S&R Bau GmbH in Frechen: Telefon {PHONE}, E-Mail {MAIL}.', 'kontakt.html', body, ai('beratung'))


# ---------------------------------------------------------------- legal

def legal(file, title, inner):
    body = f'''{header(file)}
<main id="inhalt">
<section class="panel panel--legal">
  <p class="crumb"><a href="index.html">Home</a> / {title}</p>
  <h1 class="h-statement">{title}</h1>
  <div class="legal">{inner}</div>
</section>
</main>'''
    page(file, f'{title} – S&R Bau GmbH', f'{title} der S&R Bau GmbH, Frechen.', file, body)


IMPRESSUM = f'''<h2>Angaben</h2>
<p>S&amp;R Bau GmbH<br>Meisterbetrieb<br>Schützenstraße 10<br>50226 Frechen</p>
<p>Geschäftsführer: Luigi Ruggiero &amp; Lukasz Komuda</p>
<h2>Kontakt</h2>
<p>Telefon: <a href="{PHONE_HREF}">0173 73 17 542</a><br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a><br>Webseite: www.sundr-bau.de</p>
<h2>Register und Steuer</h2>
<p>Handelsregister: Amtsgericht Köln, HRB 112133<br>Steuernummer: 224/5739/3722</p>
<h2>Berufsrechtliche Angaben</h2>
<p>Zuständige Handwerkskammer: Handwerkskammer zu Köln, Heumarkt 12, 50667 Köln<br>Berufsbezeichnung: Elektromeister<br>Verliehen in: Deutschland<br>Rechtsgrundlage: Handwerksordnung (HwO)</p>
<h2>Verantwortlich für den Inhalt nach § 55 Abs. 2 RStV</h2>
<p>Luigi Ruggiero &amp; Lukasz Komuda<br>Schützenstraße 10<br>50226 Frechen</p>'''

DATENSCHUTZ = f'''<h2>1. Verantwortlicher</h2>
<p>S&amp;R Bau GmbH<br>Meisterbetrieb<br>Geschäftsführer: Luigi Ruggiero &amp; Lukasz Komuda<br>Schützenstraße 10<br>50226 Frechen<br>Telefon: 0173 73 17542<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>2. Erhebung und Speicherung personenbezogener Daten</h2>
<p>Wir erheben und verarbeiten personenbezogene Daten, wenn Sie uns diese im Rahmen einer Anfrage (z. B. per Kontaktformular, E-Mail oder Telefon) mitteilen.</p>
<p>Diese Daten werden ausschließlich zur Bearbeitung Ihrer Anfrage genutzt und nicht ohne Ihre Einwilligung weitergegeben.</p>
<h2>3. Zwecke der Datenverarbeitung</h2>
<p>Die Verarbeitung erfolgt insbesondere zu folgenden Zwecken:</p>
<ul><li>Beantwortung von Anfragen</li><li>Angebotserstellung</li><li>Abwicklung von Verträgen</li><li>Kundenkommunikation</li></ul>
<p>Rechtsgrundlage:</p>
<ul><li>Art. 6 Abs. 1 lit. b DSGVO (Vertrag/Vertragsanbahnung)</li><li>Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an der Kundenkommunikation)</li></ul>
<h2>4. Speicherdauer</h2>
<p>Wir speichern personenbezogene Daten nur solange, wie dies für die Bearbeitung Ihrer Anfrage oder die Erfüllung gesetzlicher Aufbewahrungspflichten erforderlich ist.</p>
<h2>5. Weitergabe von Daten</h2>
<p>Eine Weitergabe an Dritte erfolgt nur, wenn:</p>
<ul><li>Sie ausdrücklich eingewilligt haben (Art. 6 Abs. 1 lit. a DSGVO),</li><li>die Verarbeitung zur Vertragserfüllung erforderlich ist (Art. 6 Abs. 1 lit. b DSGVO),</li><li>eine rechtliche Verpflichtung besteht (Art. 6 Abs. 1 lit. c DSGVO).</li></ul>
<h2>6. Ihre Rechte</h2>
<p>Sie haben jederzeit das Recht auf:</p>
<ul><li>Auskunft über Ihre gespeicherten Daten (Art. 15 DSGVO),</li><li>Berichtigung unrichtiger Daten (Art. 16 DSGVO),</li><li>Löschung Ihrer Daten (Art. 17 DSGVO),</li><li>Einschränkung der Verarbeitung (Art. 18 DSGVO),</li><li>Widerspruch gegen die Verarbeitung (Art. 21 DSGVO),</li><li>Datenübertragbarkeit (Art. 20 DSGVO).</li></ul>
<p>Außerdem haben Sie das Recht, sich bei einer zuständigen Datenschutzaufsichtsbehörde zu beschweren.</p>
<h2>7. Kontaktformular</h2>
<p>Wenn Sie uns über das Kontaktformular kontaktieren, speichern wir Ihre Angaben (Name, E-Mail, Nachricht) ausschließlich zur Bearbeitung Ihrer Anfrage. Das Formular dieser Website öffnet dazu Ihr eigenes E-Mail-Programm; die Daten werden erst übertragen, wenn Sie die E-Mail selbst absenden.</p>
<p>Eine Weitergabe erfolgt nicht ohne Ihre Zustimmung.</p>
<h2>8. Datensicherheit</h2>
<p>Wir setzen technische und organisatorische Maßnahmen ein, um Ihre Daten vor Verlust, Manipulation und unberechtigtem Zugriff zu schützen.</p>
<p>Diese Website lädt Schriften und Bilder ausschließlich vom eigenen Server und setzt keine Cookies.</p>
<h2>9. Aktualität und Änderung</h2>
<p>Diese Datenschutzerklärung ist aktuell gültig (Stand: September 2025).</p>
<p>Wir behalten uns vor, sie bei Bedarf anzupassen, insbesondere bei Änderungen unserer Website oder gesetzlicher Vorgaben.</p>'''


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

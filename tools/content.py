"""Content of the S&R Bau site, taken from the old sundr-bau.de (crawled 2026-12-08). Used by tools/build.py."""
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



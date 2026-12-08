# sundr-bau.de

Neue Website für die S&R Bau GmbH, Meisterbetrieb in Frechen (Photovoltaik, Elektro, Gebäudeausbau, Innenausbau, Poolbau).

Zwei Design-Versionen mit denselben Inhalten, Bildern und Seiten:

- `niro/` – **Version Niro**: dunkles Layout in Anthrazit mit Markenblau (nach der Dribbble-Vorlage „Niro“), Schrift Plus Jakarta Sans.
- `solvra/` – **Version Solvra**: helles Layout mit Markenblau und Sonnengelb (nach der Dribbble-Vorlage „Solvra“), Schrift Outfit.
- `index.html` – Startseite zur Auswahl der Version. Im Footer jeder Version führt ein Link zur anderen.

Statische Seite ohne Build-Schritt. Seiten und Menü entsprechen der alten sundr-bau.de (je Version):
`index.html`, `referenzprojekte.html`, `photovoltaikanlagen.html`, `elektroinstallationen.html`, `innenausbau.html`, `innenausbau-vorher-nachher.html`, `gebaeudeausbau.html`, `gebaeudeausbau-vorher-nachher.html`, `poolbau.html`, `ueber-uns.html`, `kontakt.html`, `impressum.html`, `datenschutz.html`.

Alle Seiten beider Versionen erzeugt `python tools/build.py`. Texte stehen in `tools/content.py`, das Layout in `tools/build_niro.py` bzw. `tools/build_solvra.py`, die Styles in `assets/css/niro.css` bzw. `assets/css/solvra.css`. Bilder und Schriften in `assets/` nutzen beide Versionen gemeinsam. Die HTML-Dateien nicht direkt ändern.

## Inhalte

- Texte, Logo, Kundenstimmen, Impressum, Datenschutz und alle Projektfotos stammen von der alten sundr-bau.de (Stand 08.12.2026).
- Projektfotos: `assets/img/projekte/<bereich>/`, Doppelte entfernt, auf 1600 px verkleinert; Liste in `tools/photos.json`.
- Schriften und Bilder liegen lokal, keine Drittanbieter, keine Cookies.
- Die Formulare öffnen das E-Mail-Programm (mailto an info@sundr-bau.de), es gibt keinen Server.

## KI-Bilder

Hero- und Bereichsbilder in `assets/img/ai/` sind mit LetzAI (Seedream 5.5) erzeugte Beispielmotive.
Neu erzeugen: Prompts in `tools/images.json`, dann

```
NODE_USE_ENV_PROXY=1 node tools/letzai-images.mjs tools/images.json [name ...]
```

Das Skript liest `LETZAI_API_KEY` und optional `LETZAI_ORGANIZATION_ID` aus `.env` oder der Umgebung. Originale landen in `assets/img-src/` (ignoriert).

## Lokal ansehen

```
python -m http.server 5190
```

## Vor dem Start klären

- KI-Beispielbilder ggf. durch echte Fotos ersetzen (v. a. Personen auf `index.html`)
- PV-Rechner auf der Startseite ist eine Beispielrechnung (850 kWh je kWp) – Wert mit dem Kunden abstimmen
- Kontaktformular: mailto oder echter Formular-Dienst
- Datenschutzerklärung um Hosting ergänzen

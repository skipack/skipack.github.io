# SkiPack · Alps

Packliste für den Skitag **in den Alpen**. Jede mitfahrende Person hakt ihre eigene Liste ab, dazu kommen
gemeinsame Ausrüstung, 425 Skigebiete der Alpen mit Wetter, Schneehöhe und Nullgradgrenze
sowie Entfernung, Fahrzeit und Streckenwetter für die Anfahrt. Zehn Sprachen.

Eine einzelne HTML-Datei, keine Abhängigkeiten, kein Build, kein Server, kein Konto.
Namen und Haken liegen im `localStorage` des jeweiligen Geräts und verlassen es nicht.

**Live:** https://skipack.github.io · **Anleitung:** https://skipack.github.io/anleitung.html · **Guide (EN):** https://skipack.github.io/guide.html

## Dateien

| Datei | Zweck |
|---|---|
| `index.html` | Die ganze App |
| `manifest.json` | Name und Icons für „Zum Home-Bildschirm" |
| `logo/` | Logo als SVG, App-Icons in 180/192/512/1024 px |
| `sw.js` | Service Worker: Installierbarkeit auf Android, Bedienbarkeit ohne Empfang |
| `build_artifact.py` | Erzeugt `artifact.html` für die Claude-Artifact-Fassung |
| `artifact.html` | Abgeleitet — nie von Hand bearbeiten |

## Lokal ansehen

```bash
python3 -m http.server 8765
```

Dann `http://localhost:8765` öffnen.

## Personen

Beliebig viele. Im Quelltext stehen keine Namen — beim ersten Öffnen fragt die App „Wer fährt
mit?" und legt an, was eingetippt wird. Über „+ Person" kommen weitere dazu, der Stift neben der
Überschrift benennt um oder entfernt. Jede Person bekommt dieselbe Teileliste als eigene Spalte.

Die Namen liegen im `localStorage` des jeweiligen Geräts und sind beim nächsten Öffnen wieder da.
Sie verlassen das Gerät nicht: zwei Leute, die dieselbe Adresse öffnen, sehen einander nicht.

## Auf dem Telefon

**iPhone:** in Safari öffnen, Teilen, „Zum Home-Bildschirm". **Android:** in Chrome öffnen,
Menü, „App installieren". Beide starten danach im Vollbild mit eigenem Symbol.

Der Service Worker legt Seite, Manifest und Symbole ab. Ohne Empfang bleibt die Packliste
vollständig bedienbar; Wetter, Schnee und Route werden bewusst nie zwischengespeichert, damit
keine veralteten Schneehöhen angezeigt werden. Nach einer neuen Fassung genügt einmal Öffnen
mit Empfang — Seitenaufrufe gehen zuerst ans Netz.

## Sprachen

Deutsch, English, Français, Italiano, Nederlands, Slovenščina, Čeština, Polski, Magyar,
Română. Beim ersten Start wählt die App die Sprache des Geräts, sonst Englisch; der Knopf
rechts oben in der Kopfzeile stellt sie um. Die Teile-Listen haben feste Schlüssel, die
Beschriftung kommt aus der Sprachtabelle — gesetzte Haken überleben einen Sprachwechsel.

## Skigebiete

425 Gebiete in sieben Ländern und 27 Regionen, Auswahl über Land → Region → Gebiet oder
per Volltextsuche. Quellliste und Prüfskript liegen in `data/`; die Koordinaten stammen aus
der Open-Meteo-Ortssuche und sind gegen Land und Alpenraum geprüft.

## Eigene Domain (skipack.app)

Noch nicht eingerichtet. Sobald die Domain registriert ist:

1. Beim Registrar diese vier A-Records auf den Scheitelpunkt (`skipack.app`) setzen:
   `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   — und optional `www` als CNAME auf `skipack.github.io`.
2. Erst **danach** eine Datei `CNAME` mit dem Inhalt `skipack.app` ins Repository legen
   (oder in Settings → Pages → Custom domain eintragen). Vorher angelegt, wäre die Seite
   unerreichbar, weil GitHub dann schon auf die Domain umleitet.
3. In Settings → Pages *Enforce HTTPS* anhaken, sobald das Zertifikat ausgestellt ist
   (dauert nach der DNS-Umstellung bis zu einer Stunde).
4. Danach in `index.html` die `og:url` und `og:image` auf die neue Domain umstellen.

## Spenden

In `index.html` steht ganz oben `var SUPPORT_URL = ""`. Solange die Zeile leer ist,
erscheint im Fuß nichts. Trägt man dort eine Adresse ein (etwa ein Ko-fi-Profil), zeigt die
App eine stille Zeile im Fuß — in allen zehn Sprachen, verlinkt, ohne eingebettetes Widget,
damit keine fremden Cookies auf die Seite kommen.

Hinweis zur Lizenz: Open-Meteo erlaubt die kostenlose Nutzung für Anwendungen *ohne Abos und
ohne Werbung*. Eine Spendenbitte fällt nach meiner Lesart nicht darunter, ein Werbebanner oder
eine Bezahlversion schon — dann wäre das kostenpflichtige Abo nötig.

## Anleitung

`anleitung.html` (deutsch) und `guide.html` (englisch) führen in sechs Schritten durch die App, mit echten Bildschirmfotos
(`anleitung/schritt1–6.png` und `guide/step1–6.png`, 560 px breit, jeweils in der passenden Sprache aufgenommen). Die Bilder entstehen nicht von Hand: Die App wird
mit vorbereiteten Zuständen lokal geladen und über das DevTools-Protokoll von Chrome in
Telefongröße (390 × 844, doppelte Auflösung) fotografiert. Das Skript dafür liegt im
Scratchpad, nicht im Repository — bei Bedarf neu erzeugen lassen.

## Video

Drei Formate, je 15,7 s, 30 Bilder je Sekunde, ohne Ton (Musik fügt man in der jeweiligen
App hinzu):

| Datei | Maße | Sprache | Wofür |
|---|---|---|---|
| `video/skipack-vertical.mp4` | 1080 × 1920 | deutsch | TikTok, Reels, Stories |
| `video/skipack-feed.mp4` | 1080 × 1350 | deutsch | Instagram- und Facebook-Feed |
| `video/skipack-square.mp4` | 1080 × 1080 | deutsch | quadratische Platzierungen |
| `video/skipack-vertical-en.mp4` | 1080 × 1920 | englisch | TikTok, Reels, Stories |
| `video/skipack-feed-en.mp4` | 1080 × 1350 | englisch | Feed |
| `video/skipack-square-en.mp4` | 1080 × 1080 | englisch | quadratisch |

Die englische Fassung zeigt die App auf Englisch — eigene Bildschirmfotos, nicht dieselben
Bilder mit anderem Text. Die Werkzeugkette liegt in `werkzeug/`, der Ablauf steht in
`werkzeug/LIESMICH.md`: `seeds.py` baut die vorbereiteten Zustände, `szenen.py` fotografiert
sie, `clip.py` setzt daraus ein Video je Sprache und Format zusammen.

Im Quadrat steht der Text neben dem Telefon statt darüber — senkrecht ist dort zu wenig Platz.

**Kein Vorspann.** Die erste Fassung begann mit 2,2 Sekunden Titelkarte: Logo und Frage auf
leerem Grund, ein echtes Standbild ohne jede Bewegung. Auf TikTok wurde sie im Mittel nach
1,6 Sekunden weggewischt — also mitten in dieser Karte, bevor überhaupt die App zu sehen war.
Ein Klang war dabei ausgewählt, daran lag es also nicht.
Jetzt beginnt das Video in der App, und bei 1,2 s springt die leere Liste in einem einzigen
Bild auf sechs grüne Haken. Dort wird hart geschnitten, nicht geblendet: die Liste ist auf
beiden Seiten dieselbe, der Sprung liest sich also als "jemand hat gerade abgehakt". Die
Marke steht am Schluss, wo sie niemanden vertreibt.

Nicht abgefilmt, sondern gebaut: Acht Zustände der App werden über Chromes DevTools-Protokoll
in Telefongröße fotografiert, in Python mit Bewegung und Überblendungen zu Einzelbildern
komponiert und mit ffmpeg kodiert. Eine echte Bildschirmaufnahme schaffte hier nur 4,4 Bilder
je Sekunde — die SVG-Filter der Zeichnung kosten zu viel Rechenzeit. Das gebaute Video läuft
dafür gleichmäßig.

## Werbematerial

`logo/qr-karte.svg` und `logo/qr-karte.png` (840 × 840) sind druckfertig für Kärtchen und
Aushänge; `logo/qr-plain.svg` ist derselbe Code ohne Gestaltung. Fehlerkorrektur H, das Logo
in der Mitte verdeckt 4,7 % der dunklen Module — weit unter den 30 %, die der Code verträgt.

Fertig zum Drucken liegen in `druck/` drei A4-Bögen, je als HTML-Quelle und als PDF:

| Datei | Was |
|---|---|
| `druck/qr-kaertchen-a4.pdf` | zehn Kärtchen 85 × 54 mm zum Ausschneiden, deutsch |
| `druck/qr-aushang-a4.pdf` | ein Aushang für Pinnwände, Code 90 mm, deutsch |
| `druck/qr-poster-a4-en.pdf` | derselbe Aushang auf Englisch |

Neu erzeugen nach einer Änderung am HTML (Chrome druckt die Seite wie der Browserdialog):

```bash
python3 -m http.server 8766 &
for n in qr-kaertchen-a4 qr-aushang-a4 qr-poster-a4-en; do
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \
    --no-pdf-header-footer --virtual-time-budget=8000 \
    --print-to-pdf="druck/$n.pdf" "http://localhost:8766/druck/$n.html"
done
```

Faustregel für die Größe: ein Code trägt etwa bis zum Zehnfachen seiner Kantenlänge. 38 mm
auf dem Kärtchen reichen für knapp 40 cm, 90 mm auf dem Aushang für rund 90 cm — weit genug,
um im Vorbeigehen stehen zu bleiben. Alle drei Vorlagen wurden nach dem Rendern wieder
eingelesen und ergeben `https://skipack.github.io/`; das Kärtchen noch bei 300 px Bildbreite.

## Verbrauch bei den Datendiensten

Open-Meteo erlaubt kostenlos 600 Aufrufe je Minute, 5.000 je Stunde, 10.000 je Tag und
300.000 je Monat; Aufrufe werden nach Variablenzahl und Zeitraum gewichtet. Grob pro Besuch:

| Vorgang | Gewicht |
|---|---|
| Gebiet wählen → Wetter (11 Variablen, 7 Tage) | ca. 1,1 Aufrufe |
| Freitextsuche nach einem Ort | 1 Aufruf |
| Anfahrt (3 Variablen × 3 Streckenpunkte) | ca. 3 Aufrufe |

Bei einer Mischung, in der jeder Vierte die Anfahrt nutzt, sind das rund 1,6 Aufrufe je Besuch —
also etwa 6.000 Besuche am Tag und 180.000 im Monat, bevor eine Grenze greift. Die Stundengrenze
ist bei einem plötzlichen Zulauf die engste.

Antwortet ein Dienst mit 429 oder 503, zeigt die App eine eigene Meldung statt leerer Felder;
die Packliste selbst bleibt davon unberührt. OSRM nennt keine Zahlen, nur „excessive use is not
allowed" — ohne Verfügbarkeitszusage.

## Datenquellen

* Wetter, Vorhersage, Schneehöhe und Nullgradgrenze: [Open-Meteo](https://open-meteo.com) — frei,
  ohne Schlüssel, Abruf direkt aus dem Browser.
* Lifte und Pisten in Betrieb: dafür gibt es keine freie Schnittstelle. Die App verlinkt
  stattdessen direkt auf den Pistenbericht des jeweiligen Gebiets.

* Entfernung und Fahrzeit: [OSRM](https://project-osrm.org) (öffentlicher Demo-Server, ohne Schlüssel).
  Die Luftlinie rechnet die App selbst.
* Fahrbahnverhältnisse: dafür gibt es ebenfalls keine freie Schnittstelle. Die App fragt stattdessen
  Temperatur und Schneefall an drei Punkten entlang der tatsächlich gefahrenen Route ab und leitet
  daraus einen Hinweis ab — ausdrücklich kein amtlicher Straßenbericht. Darunter stehen die Links
  zu ASFINAG und ÖAMTC.

Die Schneehöhe gilt für die Modellhöhe des Gitterpunkts, die im Panel mit angezeigt wird —
nicht für die Bergstation.

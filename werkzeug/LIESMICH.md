# Werkzeug für Anleitungsbilder und Videos

Die Bilder in `anleitung/`, `guide/` und die Dateien in `video/` sind nicht
abgefilmt, sondern gebaut. Drei Schritte, in dieser Reihenfolge:

```bash
# Arbeitsverzeichnis, irgendwo außerhalb des Repos
SC=/tmp/skipack-bau; mkdir -p "$SC"
cp -r logo "$SC/"

# 1. Sechzehn vorbereitete Zustände aus dem aktuellen index.html
python3 werkzeug/seeds.py "$SC"

# 2. Die Zustände fotografieren (braucht einen Server auf 8799)
python3 -m http.server 8799 --directory "$SC" &
python3 werkzeug/szenen.py "$SC" de
python3 werkzeug/szenen.py "$SC" en

# 3. Videos bauen, je Sprache und Format
python3 werkzeug/clip.py "$SC" de hochkant   # 1080x1920
python3 werkzeug/clip.py "$SC" de feed       # 1080x1350
python3 werkzeug/clip.py "$SC" de quadrat    # 1080x1080
python3 werkzeug/clip.py "$SC" en hochkant
python3 werkzeug/clip.py "$SC" en feed
python3 werkzeug/clip.py "$SC" en quadrat
```

Die Anleitungsbilder entstehen aus denselben Aufnahmen: Szene 1, 3, 5, 6, 7, 8
auf 560 px Breite gebracht, nach `anleitung/schritt1–6.png` und
`guide/step1–6.png`.

Nötig: Google Chrome, dazu `websocket-client`, `Pillow` und `imageio-ffmpeg`
(am besten in einem eigenen venv).

## Was dabei leicht schiefgeht

- **Der Kopf schrumpft beim Scrollen.** Rollziele, die rechnerisch bei rund
  48 px landen, lassen die Seite zwischen beiden Kopfhöhen pendeln. `szenen.py`
  rollt deshalb dreimal und misst jedes Mal neu; Szene 3 rollt gar nicht.
- **`Page.captureScreenshot` hängt sich gelegentlich auf.** `szenen.py` baut
  die Verbindung dann neu auf und versucht die Szene bis zu dreimal.
- **Fraunces und Figtree sind hier nicht installiert.** Die Schriften in den
  Videorahmen sind Georgia und Arial; im Browser sieht es anders aus. Nie
  Grafik an Schriftmaßen ausrichten.

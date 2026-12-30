# -*- coding: utf-8 -*-
"""Nimmt die acht vorbereiteten Zustände als Einzelbilder auf.
   Aufruf: szenen.py <scratchpad> <de|en>

Seit die App drei Reiter hat, steht der Zustand schon im Speicher: die
Seite öffnet auf dem richtigen Reiter, es muss nichts mehr geklickt
werden. Gewartet wird nur noch auf Wetter und Route aus dem Netz."""
import base64, json, pathlib, subprocess, sys, time, urllib.request
import websocket

PORT = 9346
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SC = pathlib.Path(sys.argv[1]); SPRACHE = sys.argv[2]
PRA = "v" if SPRACHE == "de" else "w"
ZIEL = SC / ("szenen" if SPRACHE == "de" else "szenen_en"); ZIEL.mkdir(exist_ok=True)

WORT = {
 "de": dict(land="Österreich", schnee="Schneehöhe", fahrt="Fahrzeit",     pass_="Skipass"),
 "en": dict(land="Austria",    schnee="Snow depth", fahrt="Driving time", pass_="Lift pass"),
}[SPRACHE]

proc = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
  "--force-color-profile=srgb", f"--remote-debugging-port={PORT}", "--remote-allow-origins=*",
  "--user-data-dir=" + str(SC / ("cp3" if SPRACHE == "de" else "cp4")), "about:blank"],
  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
for _ in range(80):
    try:
        z = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
        if z: break
    except Exception: time.sleep(0.3)
else:
    print("Chrome antwortet nicht"); sys.exit(1)

URL = z[0]["webSocketDebuggerUrl"]
ws = websocket.create_connection(URL, timeout=45); _id = [0]
def neu_verbinden():
    """Page.captureScreenshot hängt sich gelegentlich auf. Dann hilft nur
       eine frische Verbindung - der Browser selbst lebt weiter."""
    global ws
    try: ws.close()
    except Exception: pass
    for _ in range(40):
        try:
            zz = json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json"))
            seiten = [a for a in zz if a.get("type") == "page"]
            if seiten:
                ws = websocket.create_connection(seiten[0]["webSocketDebuggerUrl"], timeout=45)
                cmd("Page.enable"); cmd("Runtime.enable")
                cmd("Emulation.setDeviceMetricsOverride", width=390, height=844,
                    deviceScaleFactor=2, mobile=True, screenWidth=390, screenHeight=844)
                return True
        except Exception: time.sleep(0.5)
    return False
def cmd(m, **p):
    _id[0] += 1; ws.send(json.dumps({"id": _id[0], "method": m, "params": p}))
    while True:
        a = json.loads(ws.recv())
        if a.get("id") == _id[0]:
            if "error" in a: raise RuntimeError(m + ": " + str(a["error"]))
            return a.get("result", {})
def js(c): return cmd("Runtime.evaluate", expression=c, returnByValue=True).get("result", {}).get("value")

cmd("Page.enable"); cmd("Runtime.enable")
cmd("Emulation.setDeviceMetricsOverride", width=390, height=844, deviceScaleFactor=2,
    mobile=True, screenWidth=390, screenHeight=844)

# (Nummer, Warte-Element, Warte-Text, Rollziel, Zusatz-JS)
PLAN = [
 (1, None,      None,            None,       None),
 (2, "list",    WORT["pass_"],   None,       None),
 (3, "list",    WORT["pass_"],   None,       None),
 (4, "resort",  WORT["land"],    None,       None),
 (5, "resort",  "Achenkirch",    None,       None),
 (6, "wx",      WORT["schnee"],  "#wx",      None),
 (7, "tripout", WORT["fahrt"],   "#tripout", None),
 (8, None,      None,            None,       'document.getElementById("langbtn").click();'),
]
def nimm_auf(nr, wid, wtext, ziel, extra):
    cmd("Page.navigate", url=f"http://localhost:8799/{PRA}{nr}.html"); time.sleep(1.2)
    if wid:
        for _ in range(220):
            if js('(function(){var e=document.getElementById(%s);'
                  'return !!(e && e.innerText.toLowerCase().indexOf(%s) > -1);})()'
                  % (json.dumps(wid), json.dumps(wtext.lower()))):
                break
            time.sleep(0.15)
        else:
            print(f"  ! szene{nr}: „{wtext}“ nie erschienen")
    else:
        time.sleep(1.6)
    js('document.activeElement && document.activeElement.blur && document.activeElement.blur();')
    if extra: js(extra); time.sleep(0.5)
    if ziel:
        # Zweimal rollen: der Kopf schrumpft beim Scrollen, sonst schaut der
        # Rest des Feldes darüber unter ihm hervor.
        for _ in range(3):
            js('(function(){var e=document.querySelector(%s); if(!e) return;'
               'var k=document.querySelector("header");'
               'var ab=(k?k.getBoundingClientRect().height:120)+8;'
               'window.scrollTo(0, e.getBoundingClientRect().top+window.pageYOffset-ab);})()'
               % json.dumps(ziel))
            time.sleep(0.6)
        js('window.scrollBy(0, 24);')
    else:
        js('window.scrollTo(0,0);')
    time.sleep(1.3)
    b = cmd("Page.captureScreenshot", format="jpeg", quality=96, captureBeyondViewport=False)
    (ZIEL / f"szene{nr}.jpg").write_bytes(base64.b64decode(b["data"]))

for eintrag in PLAN:
    for versuch in range(3):
        try:
            nimm_auf(*eintrag)
            print(f"  szene{eintrag[0]}.jpg aus {PRA}{eintrag[0]}.html" +
                  (f"  (Versuch {versuch+1})" if versuch else ""))
            break
        except Exception as e:
            print(f"  ... szene{eintrag[0]}: {type(e).__name__}, neuer Versuch")
            if not neu_verbinden():
                print("  Browser nicht mehr erreichbar"); proc.terminate(); sys.exit(1)
    else:
        print(f"  szene{eintrag[0]} bleibt aus"); proc.terminate(); sys.exit(1)
ws.close(); proc.terminate()

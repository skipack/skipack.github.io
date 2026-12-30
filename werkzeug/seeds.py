# -*- coding: utf-8 -*-
"""Baut die acht vorbereiteten Zustände je Sprache aus dem aktuellen index.html.

Jede Datei ist index.html mit einem vorgeschriebenen localStorage-Eintrag.
So steht die App beim Laden schon auf dem gewünschten Reiter, ohne dass
ein Drehbuch klicken muss - das war früher die Quelle wackliger Aufnahmen.
"""
import json, pathlib, shutil, sys

SC = pathlib.Path(sys.argv[1])
QUELLE = pathlib.Path("/Users/dieterminarik/Ski Checkliste/index.html")
basis = QUELLE.read_text(encoding="utf-8")
(SC / "basis.html").write_text(basis, encoding="utf-8")

ANKER = "</div>\n\n<nav class=\"tabbar\""
assert basis.count(ANKER) == 1, "Anker für die Einfügung nicht gefunden"

SOELDEN = {"name":"Sölden","lat":46.9679,"lon":11.0075,"q":"Sölden Tirol Skigebiet",
           "region":"Tirol","cc":"AT","hoehe":1368}
WIEN = {"lat":48.2082,"lon":16.3738,"name":"Wien"}
HAKEN = {"p1|skipass":1,"p1|ski":1,"p1|boots":1,"p1|poles":1,"p1|helmet":1,"p1|gloves":1,
         "p2|skipass":1,"p2|ski":1,"__g|wax":1}

def leute(sprache):
    zweit = "Lukas" if sprache == "de" else "Luke"
    return [{"id":"p1","name":"Anna"},{"id":"p2","name":zweit},{"id":"p3","name":"Mia"}]

def zustand(sprache, **ueber):
    z = {"lang":sprache, "people":[], "checked":{}, "custom":{}, "extras":False,
         "tab":"__g", "resort":None, "start":None, "nav":None,
         "pickOffen":None, "view":"pack"}
    z.update(ueber); return z

def plan(sprache):
    p = leute(sprache)
    return [
      zustand(sprache),                                                            # 1 leerer Start
      zustand(sprache, people=p, tab="p1"),                                        # 2 drei Personen
      zustand(sprache, people=p, tab="p1", checked=dict(HAKEN)),                   # 3 abgehakt
      zustand(sprache, people=p, tab="p1", checked=dict(HAKEN), view="ziel"),      # 4 Länder
      zustand(sprache, people=p, tab="p1", checked=dict(HAKEN), view="ziel",
              nav={"c":"AT","r":0}),                                               # 5 Gebiete in Tirol
      zustand(sprache, people=p, tab="p1", checked=dict(HAKEN), view="ziel",
              nav={"c":"AT","r":0}, resort=dict(SOELDEN), pickOffen=False),        # 6 Wetter
      zustand(sprache, people=p, tab="p1", checked=dict(HAKEN), view="anfahrt",
              nav={"c":"AT","r":0}, resort=dict(SOELDEN), pickOffen=False,
              start=dict(WIEN)),                                                   # 7 Anfahrt
      zustand(sprache, people=p, tab="p1", checked=dict(HAKEN), view="pack",
              resort=dict(SOELDEN), pickOffen=False),                              # 8 Sprachen
    ]

for sprache, praefix in (("de","v"), ("en","w")):
    for i, z in enumerate(plan(sprache), start=1):
        saat = ('\n<script>\ntry { localStorage.setItem("pistenpack.v1", '
                + json.dumps(json.dumps(z, ensure_ascii=False)) + '); } catch(e){}\n</script>\n')
        # vor die Reiterleiste, also noch vor das Hauptskript der Seite
        text = basis.replace(ANKER, saat + ANKER)
        (SC / f"{praefix}{i}.html").write_text(text, encoding="utf-8")
    print(f"  {praefix}1..{praefix}8.html ({sprache})")

# -*- coding: utf-8 -*-
"""Holt Koordinaten zu jedem Gebiet und prueft sie gegen Land und Alpenraum."""
import json, time, urllib.parse, urllib.request, sys
from resorts_source import RESORTS

BBOX = (43.0, 48.7, 4.0, 16.7)   # lat min/max, lon min/max

def fetch(name, country):
    url = ("https://geocoding-api.open-meteo.com/v1/search?name="
           + urllib.parse.quote(name) + "&count=10&language=de&format=json")
    for attempt in range(3):
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                j = json.loads(r.read().decode("utf-8"))
            break
        except Exception:
            time.sleep(1.5)
    else:
        return None
    for hit in (j.get("results") or []):
        if hit.get("country_code") != country:
            continue
        la, lo = hit["latitude"], hit["longitude"]
        if not (BBOX[0] <= la <= BBOX[1] and BBOX[2] <= lo <= BBOX[3]):
            continue
        return {"la": round(la, 4), "lo": round(lo, 4),
                "e": int(hit.get("elevation") or 0), "adm": hit.get("admin1") or ""}
    return None

out, failed = [], []
total = sum(len(v) for v in RESORTS.values())
done = 0
for (cc, region), names in RESORTS.items():
    for entry in names:
        display, query = (entry, entry) if isinstance(entry, str) else entry
        hit = fetch(query, cc)
        done += 1
        if hit:
            out.append({"c": cc, "r": region, "n": display,
                        "la": hit["la"], "lo": hit["lo"], "e": hit["e"]})
        else:
            failed.append((cc, region, display, query))
        if done % 40 == 0:
            print(f"  {done}/{total} …", flush=True)
        time.sleep(0.12)

json.dump(out, open("resorts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"\nGeocodiert: {len(out)} von {total}")
print(f"Ohne Treffer: {len(failed)}")
for f in failed:
    print("   ", f[0], "|", f[1], "|", f[2], "(gesucht:", f[3] + ")")

/* Service Worker für Pistenpack.
   Zweck: Android installiert die Seite erst dann als echte App, wenn sie einen
   Service Worker mitbringt - und im Funkloch am Berg bleibt die Liste bedienbar.

   Regeln:
   - Seitenaufrufe zuerst aus dem Netz, damit eine neue Fassung sofort ankommt;
     ohne Empfang aus dem Speicher.
   - Eigene Dateien (Logo, Manifest) zuerst aus dem Speicher.
   - Wetter und Route nie aus dem Speicher: veraltete Schneehöhen wären
     schlimmer als gar keine.                                                 */

var VERSION = "pistenpack-2026-12-12";
var SHELL = [
  "./", "./index.html", "./manifest.json",
  "./logo/apple-touch-icon-180.png", "./logo/icon-192.png",
  "./logo/icon-512.png", "./logo/icon-maskable-512.png", "./logo/pistenpack-icon.svg"
];

self.addEventListener("install", function(ev){
  ev.waitUntil(
    caches.open(VERSION)
      .then(function(c){ return c.addAll(SHELL); })
      .then(function(){ return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function(ev){
  ev.waitUntil(
    caches.keys().then(function(keys){
      return Promise.all(keys.map(function(k){
        return k === VERSION ? null : caches.delete(k);
      }));
    }).then(function(){ return self.clients.claim(); })
  );
});

function store(req, res){
  var copy = res.clone();
  caches.open(VERSION).then(function(c){ c.put(req, copy); });
  return res;
}

self.addEventListener("fetch", function(ev){
  var req = ev.request;
  if (req.method !== "GET") return;

  var url;
  try { url = new URL(req.url); } catch(e){ return; }
  if (url.origin !== self.location.origin) return;   /* Open-Meteo und OSRM durchlassen */

  if (req.mode === "navigate"){
    ev.respondWith(
      fetch(req).then(function(res){ return store(req, res); })
                .catch(function(){ return caches.match("./index.html"); })
    );
    return;
  }

  ev.respondWith(
    caches.match(req).then(function(hit){
      return hit || fetch(req).then(function(res){ return store(req, res); });
    })
  );
});

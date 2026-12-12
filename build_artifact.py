#!/usr/bin/env python3
"""Erzeugt artifact.html aus index.html.

index.html ist die eigenstaendige App (vollstaendiges HTML-Dokument, PWA-Metas).
Die Artifact-Plattform setzt ihr eigenes <!doctype>/<head>/<body> drumherum,
also enthaelt artifact.html nur Titel, Font-Link, Style und den Body-Inhalt.
artifact.html niemals von Hand bearbeiten - wird ueberschrieben.
"""
import re, pathlib

here = pathlib.Path(__file__).parent
src = (here / "index.html").read_text(encoding="utf-8")

title = re.search(r"<title>.*?</title>", src, re.S).group(0)
font = re.search(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>', src).group(0)
style = re.search(r"<style>.*?</style>", src, re.S).group(0)
body = re.search(r"<body>(.*)</body>", src, re.S).group(1).strip()

out = "\n".join([title, font, style, "", body, ""])
(here / "artifact.html").write_text(out, encoding="utf-8")
print(f"artifact.html geschrieben ({len(out)} Zeichen)")

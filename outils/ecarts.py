#!/usr/bin/env python3
"""Principe de rétention (Simon, 2/12) : jamais plus de ~3 s sans événement. Usage : python3 outils/ecarts.py sorties/minutage/<nom>.json
Affiche le plus grand trou entre deux événements (coup, flèche, zoom, étiquette, position) ; > 3 s = couper une phrase, ajouter une flèche ou un zoom."""
import json, sys
for f in sys.argv[1:]:
    d = json.load(open(f)); ts = sorted({e["t"] for e in d.get("evenements", [])} | {c["t"] for c in d.get("coups", [])} | {0.0, d.get("duree_s", 0)})
    g = max(((b - a, a, b) for a, b in zip(ts, ts[1:])), default=(0, 0, 0))
    print(f"{d.get('nom', f)}: trou max {g[0]:.1f} s entre {g[1]:.1f} et {g[2]:.1f} s" + ("  ← TROP LONG (> 3 s)" if g[0] > 3.0 else "  ok"))

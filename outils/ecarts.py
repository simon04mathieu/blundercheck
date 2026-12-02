#!/usr/bin/env python3
"""Principe de rétention (Simon, 2/12) : en général pas plus de ~3 s sans événement (PAS une obligation ; la fin après le dernier coup, mat + humour/Follow, est libre). Usage : python3 outils/ecarts.py sorties/minutage/<nom>.json
Affiche le plus grand trou entre deux événements (coup, flèche, zoom, étiquette, position) ; > 3 s au milieu = à regarder : couper une phrase, ajouter une flèche ou un zoom, sauf si c'est voulu."""
import json, sys
for f in sys.argv[1:]:
    d = json.load(open(f)); ts = sorted({e["t"] for e in d.get("evenements", [])} | {c["t"] for c in d.get("coups", [])} | {0.0})
    fin = max((c["t"] for c in d.get("coups", [])), default=0)
    ts = [t for t in ts if t <= fin + 1e-9]  # Simon 2/12 : la fin parlée après le dernier coup (mat, puis humour/Follow) est libre, hors règle
    g = max(((b - a, a, b) for a, b in zip(ts, ts[1:])), default=(0, 0, 0))
    print(f"{d.get('nom', f)}: trou max {g[0]:.1f} s entre {g[1]:.1f} et {g[2]:.1f} s" + ("  ← à regarder (> 3 s)" if g[0] > 3.0 else "  ok"))

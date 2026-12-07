"""Calage automatique : script à repères + mots horodatés -> spec pour coach.run.
Usage : python3 coach2.py <nom> <mots.txt> <sortie_muette.mp4> <sortie_fx.wav> <tempo>
mots.txt : lignes « début-fin mot » (sortie de faster-whisper).
"""
import sys, re, difflib, unicodedata
import chess
import coach
from scripts_coach import SCRIPTS, PERSO, HOOKS, TEASERS, QUESTIONS, QUESTION_DEFAUT

def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", w)

def tokens(script):
    """Liste de mots du script, avec les repères rattachés au mot qui les suit."""
    out = []; pending = []
    for part in re.split(r"(\[[^\]]*\])", script):
        if part.startswith("["):
            pending.append(part[1:-1].split())
            continue
        for w in part.split():
            out.append({"w": w, "marks": pending}); pending = []
    if pending and out:
        out[-1]["marks_after"] = pending
    return out

def aligner(toks, mots):
    a = [norm(t["w"]) for t in toks]
    b = [norm(m[2]) for m in mots]
    times = [None] * len(toks)
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            times[blk.a + k] = (mots[blk.b + k][0], mots[blk.b + k][1])
    # remplissage des mots non reconnus (cases mal transcrites…) par interpolation
    for opcode, i1, i2, j1, j2 in sm.get_opcodes():
        if opcode in ("replace", "delete") and i2 > i1:
            if j2 > j1:
                t0, t1 = mots[j1][0], mots[j2 - 1][1]
            else:
                t0 = mots[j1 - 1][1] if j1 > 0 else 0.0
                t1 = mots[j1][0] if j1 < len(mots) else t0 + 0.3
            n = i2 - i1
            for k in range(n):
                if times[i1 + k] is None:
                    s = t0 + (t1 - t0) * k / n
                    times[i1 + k] = (s, s + (t1 - t0) / n)
    last = 0.0
    for i, t in enumerate(times):
        if t is None:
            times[i] = (last, last + 0.2)
        last = times[i][1]
    return times

# ---- 7/12 soir (Studio, validé par Simon) : garde-fou de cadrage des zooms automatiques posés sur une flèche ----
# La case d'arrivée de la flèche ET le roi adverse doivent rester ENTIÈREMENT dans le cadre. Flèche de plus de 4 cases : zoom 1,10,
# ou centre à mi-chemin entre la pièce qui bouge et le roi. Si aucun cadrage ne convient, on ne pose pas de zoom (le moteur n'en force aucun).
def _plateau_a(actions, t):
    """Rejoue positions et coups du script jusqu'à l'instant t ; None si le rejeu échoue."""
    b = chess.Board()
    try:
        for a_ in sorted(actions, key=lambda x: x[0]):
            if a_[0] > t + 1e-9: break
            if a_[1] == "position":
                d = a_[2]
                if d and d[0].startswith("fen:"): b = chess.Board(d[0][4:].replace("_", " ")); rest = d[1:]
                else: b = chess.Board(); rest = d
                for s_ in rest: b.push_san(s_)
            elif a_[1] == "coup":
                b.push_san(a_[2][0])
    except Exception:
        return None
    return b

def _cadre_ok(sq_str, fz, must):
    """Le zoom (centre = milieu des cases de sq_str, facteur fz) garde-t-il toutes les cases de `must` entièrement visibles ?"""
    pts = [chess.parse_square(sq_str[k:k + 2]) for k in range(0, len(sq_str), 2)]
    cx = sum(chess.square_file(q) + 0.5 for q in pts) / len(pts); cy = sum(chess.square_rank(q) + 0.5 for q in pts) / len(pts)
    w = 8.0 / fz
    x0 = min(max(cx - w / 2, 0.0), 8.0 - w); y0 = min(max(cy - w / 2, 0.0), 8.0 - w)
    e = 1e-6
    return all(x0 - e <= chess.square_file(q) and chess.square_file(q) + 1 <= x0 + w + e and
               y0 - e <= chess.square_rank(q) and chess.square_rank(q) + 1 <= y0 + w + e for q in must)

def cadrage_sur_fleche(actions, t, a, c):
    """(cases-centre, facteur) du zoom automatique sur la flèche a->c à l'instant t, ou None si rien ne garde le cadre sûr."""
    qa, qc = chess.parse_square(a), chess.parse_square(c)
    longue = max(abs(chess.square_file(qa) - chess.square_file(qc)), abs(chess.square_rank(qa) - chess.square_rank(qc))) > 4
    b = _plateau_a(actions, t); roi = None
    if b is not None:
        pc = b.piece_at(qa); roi = b.king(not (pc.color if pc else b.turn))
    if roi is None:
        return (a + c, 1.10) if longue else (a + c, 1.18)   # rejeu impossible : on ne peut pas vérifier le roi, on reste prudent
    rk = chess.square_name(roi); must = [qc, roi]
    cands = ([] if longue else [(a + c, 1.18)]) + [(a + rk, 1.18), (a + c + rk, 1.18), (a + c, 1.10), (a + rk, 1.10)]
    return next(((sq, fz) for sq, fz in cands if _cadre_ok(sq, fz, must)), None)

def construire(nom, mots):
    """Scripts coach (SCRIPTS) ou PERSO (dict avec cote, script, hook)."""
    opts = {}
    if nom in PERSO:
        opts = PERSO[nom]; cote, script = opts["cote"], opts["script"]
    else:
        cote, script = SCRIPTS[nom]
    toks = tokens(script)
    times = aligner(toks, mots)
    actions = []; hook_end = None; pauses = []
    for t, (s, e) in zip(toks, times):
        for mk in t["marks"]:
            typ = mk[0]
            if typ == "m":
                actions.append((s, "coup", (mk[1], mk[2] if len(mk) > 2 else None)))
            elif typ == "f":
                # "!" devant une paire de cases = flèche rouge (le mauvais coup / la case piège, cahier des charges Studio du 7/12) ; voir outils/coach.py.
                actions.append((s, "fleches", [(("!" + x[1:3] if x[0] == "!" else x[:2]), x[3:] if x[0] == "!" else x[2:]) for x in mk[1:]]))
            elif typ == "p":  # une position posée sur le premier mot vaut dès l'image 1
                actions.append((0.0 if not actions else s - 0.05, "position", mk[1:]))  # 4/12 : la 1re position vaut toujours dès 0 s (voix FR démarrée à 1,0 s → « illegal san »)
            elif typ == "s":   # autocollant : genre case durée [texte]
                actions.append((s, "sticker", tuple(mk[1:])))
            elif typ == "z":   # zoom : case(s) facteur durée ; 29/10 : 3 au plus, à 4 s d'intervalle au moins
                zs = [a_[0] for a_ in actions if a_[1] == "zoom"]
                if len(zs) < 8 and all(abs(s - z_) >= 2.2 for z_ in zs):   # 7/12 (Simon) : plus de zooms ; écart 2,2 s au lieu de 4 s
                    actions.append((s, "zoom", (mk[1], float(mk[2]), float(mk[3]))))
            elif typ == "x":   # bruitage
                actions.append((s, "son", mk[1]))
            elif typ == "h":   # fin du hook
                hook_end = s
            elif typ == "q":   # pause « trouve le coup » : secondes, texte (silence inséré dans la voix)
                pauses.append((s - 0.02, float(mk[1]), " ".join(mk[2:]).replace("_", " ")))
    # 26/11 (Simon) : « la première image ne doit pas être zoomée : un premier plan large de 0,3-0,4 s, puis zoom et mouvement
    # en même temps » -> le 1er coup et le zoom collé dessus sont jamais avant 0,7 s (28/11), quel que soit le calage de la voix
    i0 = next((i for i, a_ in enumerate(actions) if a_[1] == "coup"), None)
    # 2/12 (Simon, RÈGLE D'OR) : « UN MOUVEMENT ENTRE 0,4 ET 0,8 SEC » (le 1er coup tombait dans [0,7 ; 0,8] s, 0,7 = compromis du 28/11).
    # 7/12 (cahier des charges Studio, version unifiée, marketing/cahier-des-charges-shorts-7-12.md : « la pièce adverse glisse
    # dès 0:00.5 » ; Simon confirme le changement pour toutes les vidéos) : le 1er coup tombe TOUJOURS à 0,5 s pile, qu'il soit
    # trop tôt ou trop tard dans le script ; un script doit donc commencer par un coup (coup d'installation) avant la voix.
    if i0 is not None:
        t0 = actions[i0][0]; cible = 0.50
        if cible != t0:
            actions = [((cible if (a_[1] == "coup" and i == i0) or (a_[1] == "zoom" and abs(a_[0] - t0) <= 0.1) else a_[0]),) + a_[1:]
                       for i, a_ in enumerate(actions)]
    # 2/12 11 h 50 (Simon, « masterclass, un poil plus resserré ») : le zoom d'entrée collé au 1er coup est d'au moins 1,24 (tous les agents, quel que soit le script)
    if i0 is not None:
        t0_ = actions[i0][0]
        actions = [((a_[0], a_[1], (a_[2][0], max(float(a_[2][1]), 1.24), a_[2][2])) if (a_[1] == "zoom" and abs(a_[0] - t0_) <= 0.1) else a_) for a_ in actions]
    # 1/12 (Simon) : « la tour part hyper vite, on a pas le temps de voir » (mat du couloir, riposte à 0,3 s du coup précédent)
    # -> deux coups consécutifs sont toujours espacés d'au moins ECART_COUPS s ; ce qui est collé au coup (flèche, autocollant,
    # bruitage) le suit, et la fin de la vidéo est repoussée du retard accumulé.
    # 7/12 soir (Simon : « tu tranches, pas de contresens » ; Studio : 0,8 s entre coups) : 1,0 -> 0,8 s ; le glissement dure 0,25 s, la pièce reste lisible.
    ECART_COUPS = 0.8; duree_plus = 0.0
    idx = [i for i, a_ in enumerate(actions) if a_[1] == "coup"]
    if len(idx) > 1:
        orig = [actions[i][0] for i in idx]
        neufs = [orig[0]]
        for t_ in orig[1:]:
            neufs.append(max(t_, neufs[-1] + ECART_COUPS))
        decal = [n_ - o_ for n_, o_ in zip(neufs, orig)]
        if any(d_ > 0 for d_ in decal):
            def _dec(t_):
                k = max([j for j in range(len(orig)) if t_ >= orig[j] - 1e-9], default=-1)
                return decal[k] if k >= 0 else 0.0
            def _nouv(a_):   # 2/12 : une position/flèche/zoom ne doit jamais passer APRÈS le coup suivant (sinon le coup s'applique sur l'ancien plateau : « illegal san »)
                t_ = a_[0]
                if a_[1] == "coup": return t_ + _dec(t_)
                n_ = t_ + _dec(t_)
                suiv = [j for j in range(len(orig)) if orig[j] > t_ + 1e-9]
                if suiv: n_ = min(n_, neufs[suiv[0]] - 0.02)
                return n_
            actions = [(_nouv(a_),) + a_[1:] for a_ in actions]
            retard = decal[-1]
            if retard > 0.3: duree_plus = retard - 0.3
    # sous-titres : groupes de 2 à 3 mots max, coupés sur la ponctuation (cahier des charges Studio du 7/12,
    # §4 « règles anti-bug » : « 2-3 mots max/bloc » ; avant le 7/12 c'était 2 à 5 mots, moins lisible au rythme voulu)
    caps = []; cur = []; t0 = None
    for t, (s, e) in zip(toks, times):
        if not cur: t0 = s
        cur.append(t["w"])
        w = t["w"]; fin_phrase = w[-1] in ".!?…"; virgule = w[-1] in ",:;"
        if fin_phrase or (virgule and len(cur) >= 2) or len(cur) >= 3:
            caps.append((t0, e, " ".join(cur))); cur = []
    if cur:
        caps.append((t0, times[-1][1], " ".join(cur)))
    caps = [(a, b, re.sub(r"[,:]$", "", c)) for a, b, c in caps]
    duree = times[-1][1] + 0.3 + duree_plus
    # 7/12 17 h 31 (Simon : « au moins 2-3 zooms en tout, voire plus si la vidéo est longue ») : cible = 2 (≤ 11 s), 3 (≤ 16,5 s),
    # puis +1 tous les ~5 s ; les zooms manquants sont posés sur les flèches du script (case de départ + d'arrivée), à 2,2 s au
    # moins d'un autre zoom, facteur 1,18, 1,0 s. Les zooms automatiques de badge gaffe/mat (coach.py) comptent comme zooms.
    cible_z = 2 if duree <= 11 else 3 + int(max(0.0, duree - 16.5) // 5 + (1 if duree > 16.5 else 0))
    zt = [a_[0] for a_ in actions if a_[1] == "zoom"]
    for a_ in actions:
        if a_[1] == "coup" and a_[2][1] in ("gaffe", "mat") and all(abs(a_[0] + 0.25 - z_) >= 2.2 for z_ in zt):
            zt.append(a_[0] + 0.25)
    if len(zt) < cible_z:
        fin_z = duree - 1.2
        for a_ in sorted((a_ for a_ in actions if a_[1] == "fleches"), key=lambda a_: a_[0]):
            if len(zt) >= cible_z: break
            if a_[0] > fin_z or any(abs(a_[0] - z_) < 2.2 for z_ in zt): continue
            f_, t_ = a_[2][0]
            cad = cadrage_sur_fleche(actions, a_[0], f_.lstrip("!"), t_)   # 7/12 soir : garde-fou de cadrage (roi adverse + case cible visibles)
            if cad is None: continue
            actions.append((a_[0], "zoom", (cad[0], cad[1], 1.0))); zt.append(a_[0])
    max_z = max(cible_z + 1, len(zt))
    spec = {"duree": duree, "captions": caps, "actions": actions, "noirs": cote == "noirs", "max_zooms": max_z}
    if not opts and nom in HOOKS:  # coach : bandeau jusqu'à la fin de la première phrase
        fin = next((e for t, (s, e) in zip(toks, times) if t["w"][-1] in ".!?…"), 2.0)
        spec["hook"] = (HOOKS[nom], fin)
    if opts:
        # mot géant : chaque mot du script, en majuscules, sans ponctuation (« ? » et « ! » gardés)
        spec["mots"] = [(s, e, re.sub(r"[.,:;…]", "", t["w"]).upper()) for t, (s, e) in zip(toks, times)
                        if re.search(r"\w", t["w"])]  # « ? » ou « ! » isolés ne deviennent pas un mot géant
        spec["sous_titres"] = opts.get("sous_titres", "phrase")   # 29/10 : sous-titres en phrases par défaut (le mot géant au centre rendait la vidéo illisible)
        spec["musique"] = opts.get("musique", 0.0)          # PERSO : pas de musique sous la voix
        spec["fx"] = opts.get("fx", {"gaffe": "bwomp", "brillant": "impact"})
        spec["serie"] = opts.get("serie")               # badge de série permanent (29/10)
        if opts.get("hook"):
            spec["hook"] = (opts["hook"], hook_end if hook_end is not None else 2.0)
    spec["teaser"] = TEASERS.get(nom)
    spec["question"] = QUESTIONS.get(nom, QUESTION_DEFAUT)
    if pauses: decaler(spec, pauses)
    return spec

def decaler(spec, pauses):
    """Insère les pauses « trouve le coup » : tout ce qui suit est décalé, et la pause devient une action quiz."""
    def sh(t): return t + sum(d for p, d, _ in pauses if t >= p)
    spec["actions"] = [(sh(t), typ, data) for t, typ, data in spec["actions"]]
    spec["captions"] = [(sh(a), sh(b), c) for a, b, c in spec["captions"]]
    if "mots" in spec: spec["mots"] = [(sh(a), sh(b), w) for a, b, w in spec["mots"]]
    if spec.get("hook"): spec["hook"] = (spec["hook"][0], sh(spec["hook"][1]))
    spec["duree"] = sh(spec["duree"])
    for k, (p, d, txt) in enumerate(pauses):
        t0 = p + sum(dd for pp, dd, _ in pauses[:k])
        spec["actions"].append((t0, "quiz", (d, txt)))
    spec["pauses"] = [(p, d) for p, d, _ in pauses]  # en temps de voix d'origine, pour couper l'audio

if __name__ == "__main__":
    nom, fmots, out_v, out_a, tempo = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5])
    mots = []
    for line in open(fmots, encoding="utf-8"):
        line = line.strip()
        if not line: continue
        tt, w = line.split(" ", 1)
        a, b = tt.split("-"); mots.append((float(a), float(b), w))
    spec = construire(nom, mots)
    coach.FLIP = spec["noirs"]
    coach.BG = coach.fond(spec.get("serie"))
    d = coach.run(spec, out_v, out_a, tempo)
    print(nom, "durée", round(d, 1), "actions", len(spec["actions"]), "sous-titres", len(spec["captions"]))

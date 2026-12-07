"""Fabrication automatique (GitHub Actions) : une commande JSON -> une vidéo finie dans sorties/.
Commandes (fichiers commandes/*.json) :
  {"type": "boucle", "nom": "lasker"}                          BOUCLE sans voix (outils/boucle.py)
  {"type": "perso", "nom": "perso_lasker", "voix": "<id>"?}     voix ElevenLabs + calage + rendu + mixage
  {"type": "prof", "nom": "prof_1", "source": "essai_1", "langue": "en", "voix": "<id>"}  « Le prof corrige ma partie » (outils/prof_montage.py)
  {"type": "coach", "nom": "v_stafford"}                        idem pour un script coach (sous-titres en phrases)
  options : "aucune_musique": true (sans musique ; par défaut : musique libre en rotation, "sans_musique" ignoré depuis le 14/11), "volume_musique": 0.30, "musique_fichier": "investigations.mp3", "duree_max": 52, "look": "bois|papier|emeraude|ardoise|corail|mono",
            "fin_carte": "New endgame every day · Follow" (image de fin 2 s), "muet": true + "duree_cible": 35 (sans voix, 0 crédit)
  {"type": "test_voix", "nom": "cases", "versions": ["..."]}  une phrase par version, voix habituelle
  {"type": "echantillons", "n": 5}                              voix françaises de la bibliothèque, à écouter
La voix par défaut est dans outils/voix.json ; sinon la première voix des échantillons.
"""
import sys, os, json, re, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE); SORTIES = os.path.join(ROOT, "sorties")
import eleven

def sh(*a): subprocess.run(a, check=True)

def duree(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True, check=True).stdout)

LETTRES = {"a": "a", "b": "bé", "c": "cé", "d": "dé", "e": "e", "f": "effe", "g": "gé", "h": "hache"}
CHIFFRES = {"1": "un", "2": "deux", "3": "trois", "4": "quatre", "5": "cinq", "6": "six", "7": "sept", "8": "huit"}
def texte_parle(script):
    """Script à repères -> texte lu (cases en toutes lettres : « dé quatre »)."""
    # « d prend [m dxc3] c3 » s'entendait « dé prend c'est trois » : on dit « le pion prend en c3 » (remarque de Simon, 21/10)
    script = re.sub(r"\b[a-h] prend (\[m [a-h]x[a-h][1-8][^\]]*\]\s*)", r"le pion prend en \1", script)
    t = re.sub(r"\[[^\]]*\]\s*", "", script)
    return re.sub(r"\b([a-h])([1-8])\b", lambda m: f"{LETTRES[m.group(1)]} {CHIFFRES[m.group(2)]}", t)

def test_voix(cmd):
    """Plusieurs écritures lues par la voix habituelle, un mp3 par version (sorties/echantillons/test_<nom>_<n>.mp3)."""
    d = os.path.join(SORTIES, "echantillons"); os.makedirs(d, exist_ok=True)
    vd = voix_defaut(); vid = cmd.get("voix") or vd.get("voice_id")
    # 29/11 (Simon : « voix trop robotique » selon Studio) : "essais" = liste de {nom, voix, stabilite, texte, langue} -> un mp3 par essai
    for e in cmd.get("essais", []):
        f = os.path.join(d, f"test_{cmd['nom']}_{e['nom']}.mp3")
        eleven.tts(e["texte"], e.get("voix") or vid, f, e.get("stabilite", vd.get("stabilite", 0.5)), langue=e.get("langue", "en"))
        print("essai", e["nom"], e.get("voix"), e.get("stabilite"), flush=True)
    for i, t in enumerate(cmd.get("versions", []), 1):
        f = os.path.join(d, f"test_{cmd['nom']}_{i}.mp3")
        eleven.tts(t, vid, f, vd.get("stabilite", 0.5)); print("version", i, ":", t, flush=True)
    return d, {"versions": len(cmd.get("versions", [])), "essais": len(cmd.get("essais", []))}

def voix_defaut():
    f = os.path.join(HERE, "voix.json")
    return json.load(open(f)) if os.path.exists(f) else {}

def couper_silences(wav, mots, garde=0.15, tete=0.08):
    """7/12 soir (Studio, validé par Simon) : coupe les silences de plus de 0,15 s dans la voix (gain de nervosité).
    Chaque trou entre deux mots est ramené à 0,15 s (0,075 s gardés de chaque côté, marge contre l'imprécision des horodatages) ;
    le silence d'attaque est ramené à 0,08 s. Les horodatages des mots sont décalés en conséquence, le wav réécrit (fondus de 8 ms).
    Désactivable par commande : \"silences\": false. Renvoie (mots décalés, durée du wav)."""
    import numpy as np
    from scipy.io import wavfile
    sr, x = wavfile.read(wav)
    mots = sorted(mots)
    coupes = []
    if mots and mots[0][0] > tete + 0.05: coupes.append((0.0, mots[0][0] - tete))
    for (a0, b0, _), (a1, b1, _) in zip(mots, mots[1:]):
        if a1 - b0 > garde + 0.03: coupes.append((b0 + garde / 2, a1 - garde / 2))
    if not coupes: return mots, len(x) / sr
    morceaux = []; prev = 0; fn_ = int(0.008 * sr)
    for c0, c1 in coupes:
        i0, i1 = int(c0 * sr), int(c1 * sr)
        seg = x[prev:i0].astype(np.float32)
        if len(seg) > 2 * fn_ and prev > 0: seg[:fn_] *= np.linspace(0, 1, fn_)
        if len(seg) > 2 * fn_: seg[-fn_:] *= np.linspace(1, 0, fn_)
        morceaux.append(seg); prev = i1
    seg = x[prev:].astype(np.float32)
    if len(seg) > 2 * fn_: seg[:fn_] *= np.linspace(0, 1, fn_)
    morceaux.append(seg)
    y = np.concatenate(morceaux).astype(x.dtype)
    wavfile.write(wav, sr, y)
    def sh(t): return t - sum(c1 - c0 for c0, c1 in coupes if c1 <= t + 1e-9)
    return [(sh(a), sh(b), w) for a, b, w in mots], len(y) / sr

def transcrire(audio, langue="fr"):
    from faster_whisper import WhisperModel
    import numpy as np
    from scipy.io import wavfile
    w16 = audio + ".16k.wav"  # on décode nous-mêmes : la lecture de fichier de faster-whisper casse avec PyAV récent
    sh("ffmpeg", "-y", "-loglevel", "error", "-i", audio, "-ac", "1", "-ar", "16000", w16)
    sr, x = wavfile.read(w16)
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(x.astype(np.float32) / 32768.0, language=langue, word_timestamps=True)
    return [(w.start, w.end, w.word.strip()) for s in segs for w in s.words]

def echantillons(cmd):
    d = os.path.join(SORTIES, "echantillons"); os.makedirs(d, exist_ok=True)
    phrase = cmd.get("texte", "[mischievously] Arrête de faire une dame à chaque promotion. Ici, tu fais un poney. "
                              "[excited] Il prend le poney ? Fou gé quatre, échec. [laughs] Et la Gourmande tombe.")
    lignes = ["# Échantillons de voix (ElevenLabs v3)", "", "| # | Nom | voice_id | Accent | Fichier |", "|---|---|---|---|---|"]
    for i, v in enumerate(eleven.voix_francaises(cmd.get("n", 5), cmd.get("genre", "male")), 1):
        vid = eleven.ajouter(v)
        nom = re.sub(r"[^A-Za-z0-9]+", "_", v["nom"])[:30]
        f = os.path.join(d, f"{i}_{nom}.mp3"); eleven.tts(phrase, vid, f)
        lignes.append(f"| {i} | {v['nom']} | `{vid}` | {v.get('accent') or ''} | {os.path.basename(f)} |")
        print("échantillon", i, v["nom"], flush=True)
    open(os.path.join(d, "liste.md"), "w").write("\n".join(lignes) + "\n")
    return d

MUSIQUE_PROMPT = ("Calm, pleasant lo-fi hip hop instrumental, warm Rhodes piano, soft brushed drums, mellow bass, "
                  "85 BPM, relaxed and focused, light and positive, no vocals, seamless loop")

def musique_fond(cmd):
    """Musique de fond LIBRE (14/11, Simon) : outils/musique/libre/*.mp3 (bibliothèque audio YouTube + Kevin MacLeod CC BY,
    normalisées à -16 LUFS), choisie en rotation selon le nom de la vidéo (0 crédit, 0 token). "musique_fichier" force un titre.
    ElevenLabs Music seulement si "musique_prompt" est donné explicitement (jamais par défaut). None = vidéo sans musique."""
    d = os.path.join(HERE, "musique", "libre")
    if cmd.get("musique_fichier"):
        f = os.path.join(d, cmd["musique_fichier"])
        return f if os.path.exists(f) else None
    if cmd.get("musique_prompt"):
        f = os.path.join(HERE, "musique", "fond_genere.mp3")
        try:
            return f if os.path.exists(f) else eleven.musique(cmd["musique_prompt"], f, 60000)
        except SystemExit as e:
            print("MUSIQUE INDISPONIBLE :", e, flush=True); return None
    import hashlib
    titres = sorted(x for x in os.listdir(d) if x.endswith(".mp3")) if os.path.isdir(d) else []
    if not titres: return None
    return os.path.join(d, titres[int(hashlib.sha1(cmd.get("nom", "").encode()).hexdigest(), 16) % len(titres)])

def video_voix(cmd):
    """Format coach (SCRIPTS) ou PERSO : voix ElevenLabs + calage + rendu + mixage (voix devant, musique douce dessous)."""
    import coach, coach2
    from scripts_coach import PERSO, SCRIPTS
    nom = cmd["nom"]
    script = PERSO[nom]["script"] if nom in PERSO else SCRIPTS[nom][1]
    lu = PERSO[nom].get("voix") if nom in PERSO else None
    vd = voix_defaut(); voice_id = cmd.get("voix") or vd.get("voice_id")
    if not voice_id:
        voice_id = eleven.ajouter(eleven.voix_francaises(1)[0])
    tmp = tempfile.mkdtemp()
    # voix gardée dans le dépôt (sorties/voix/) : une relance ne repaie jamais les crédits ElevenLabs
    texte = lu or texte_parle(script)
    import hashlib
    cle = hashlib.sha1(f"{voice_id}|{texte}".encode()).hexdigest()[:10]
    dv = os.path.join(SORTIES, "voix"); os.makedirs(dv, exist_ok=True)
    brut = os.path.join(dv, f"{nom}_{cle}.mp3")
    langue = cmd.get("langue", "fr")
    wav = os.path.join(tmp, "voix.wav")
    if cmd.get("muet"):  # vidéo SANS voix (sous-titres + musique, 0 crédit) : mots calés à vitesse de lecture
        mots = mots_muets(texte, cmd.get("duree_cible", 35.0))
        import numpy as np
        from scipy.io import wavfile
        d0 = mots[-1][1] + 0.3; wavfile.write(wav, 48000, np.zeros(int(d0 * 48000), np.int16))
        print("sans voix (0 crédit)", flush=True)
    else:
        if not os.path.exists(brut):
            try:
                eleven.tts(texte, voice_id, brut, cmd.get("stabilite", vd.get("stabilite", 0.5)), langue=langue)
            except SystemExit as e:  # voix demandée indisponible (404…) : voix habituelle, rien n'est facturé sur un refus
                if not cmd.get("voix"): raise
                print("VOIX INDISPONIBLE, voix habituelle :", str(e)[:120], flush=True)
                voice_id = vd.get("voice_id"); eleven.tts(texte, voice_id, brut, vd.get("stabilite", 0.5), langue=langue)
            print("voix générée :", len(texte), "caractères", flush=True)
        else:
            print("voix réutilisée (0 crédit)", flush=True)
        d0 = duree(brut)
        sh("ffmpeg", "-y", "-loglevel", "error", "-i", brut, "-ac", "1", "-ar", "48000", wav)
        mots = transcrire(wav, langue)
        if cmd.get("silences", True):  # 7/12 soir (Simon/Studio) : silences > 0,15 s coupés dans la voix
            n0 = len(mots); d_av = d0; mots, d0 = couper_silences(wav, mots)
            print(f"silences coupés : voix {d_av:.2f} s -> {d0:.2f} s", flush=True)
    spec = coach2.construire(nom, mots)
    if spec.get("pauses"):  # silences « trouve le coup » insérés dans la voix
        import numpy as np
        from scipy.io import wavfile
        sr, x = wavfile.read(wav); parts = []; prev = 0
        for p0, d in sorted(spec["pauses"]):
            i = int(p0 * sr); parts += [x[prev:i], np.zeros(int(d * sr), x.dtype)]; prev = i
        parts.append(x[prev:]); wavfile.write(wav, sr, np.concatenate(parts))
    d1 = d0 + sum(d for _, d in spec.get("pauses", []))
    vmax = cmd.get("duree_max", 55.0)
    tempo = min(1.18, d1 / vmax) if d1 > vmax else 1.0
    if cmd.get("sans_musique") is not True: spec["musique"] = 0.0
    if cmd.get("hook") and spec.get("hook"): spec["hook"] = (cmd["hook"], spec["hook"][1])  # test A/B du hook (0 crédit)  # la musique de fond vient d'ElevenLabs, pas du synthé
    minutage = ecrire_minutage(cmd.get("sortie", nom), spec, tempo)
    if cmd.get("fin_carte"): spec["fin_carte"] = cmd["fin_carte"]  # T22 : image de fin 2 s (8/11)
    coach.appliquer_look(cmd.get("look"))  # looks variés (Simon, 8/11) ; absent = style Club
    coach.FLIP = spec["noirs"]; coach.BG = coach.fond(spec.get("serie"))
    muet, fx = os.path.join(tmp, "muet.mp4"), os.path.join(tmp, "fx.wav")
    coach.run(spec, muet, fx, tempo)
    os.makedirs(SORTIES, exist_ok=True); out = os.path.join(SORTIES, f"{cmd.get('sortie', nom)}.mp4")
    # 14/11 (Simon) : musique libre légère sur TOUTES les vidéos ; l'ancien "sans_musique" est ignoré (commandes recopiées), seul "aucune_musique": true la coupe
    mus = None if cmd.get("aucune_musique") else musique_fond(cmd)
    vol = cmd.get("volume_musique", 0.30)  # 14/11 : musique légère, montée deux fois à la demande de Simon, ≈ 12 dB sous la voix, volume constant (18/11 : plus baissée pendant la voix)
    if mus:  # musique notée dans le minutage : outils/credits_musique.py ajoute le crédit (CC BY) aux textes publiés
        fm = os.path.join(SORTIES, "minutage", f"{cmd.get('sortie', nom)}.json")
        try:
            mm = json.load(open(fm)); mm["musique"] = os.path.basename(mus)
            json.dump(mm, open(fm, "w"), ensure_ascii=False, indent=1)
        except (OSError, ValueError): pass
    if mus:
        # 18/11 (Simon) : « ne baisse pas le volume quand l'IA parle, ça fait bizarre » : plus de compresseur, musique à volume constant
        fc = (f"[1:a]atempo={tempo:.4f}[v];[2:a]aresample=48000,aformat=channel_layouts=mono,volume=0.45[f];"
              f"[3:a]aresample=48000,aformat=channel_layouts=mono,volume={vol}[m];"
              "[v][f][m]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        ins = ["-i", muet, "-i", wav, "-i", fx, "-stream_loop", "-1", "-i", mus]
    else:
        fc = (f"[1:a]atempo={tempo:.4f}[v];[2:a]volume=0.45[f];"
              "[v][f]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        ins = ["-i", muet, "-i", wav, "-i", fx]
    sh("ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", fc,
       "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
       "-movflags", "+faststart", out)
    return out, {"voix_brute_s": round(d0, 1), "tempo": round(tempo, 3), "video_s": round(duree(out), 1),
                 "voice_id": "aucune" if cmd.get("muet") else voice_id, "musique": os.path.basename(mus) if mus else "aucune", "mots_transcrits": len(mots), "minutage": minutage}

perso = video_voix

def mots_muets(texte, cible):
    """Horodatage synthétique pour une vidéo sans voix : durée de lecture par mot + respiration en fin de phrase,
    le tout mis à l'échelle de `cible` secondes (pauses « [q] » non comprises)."""
    ws = [w for w in re.sub(r"\[[^\]]*\]", " ", texte).split()]
    base = [(0.28 + 0.045 * len(w), 0.75 if w[-1] in ".!?…" else (0.25 if w[-1] in ",:;" else 0.0)) for w in ws]
    k = cible / max(0.1, sum(a + b for a, b in base))
    out, t = [], 0.2
    for w, (a, b) in zip(ws, base):
        out.append((t, t + (a + b) * k - 0.05, w)); t += (a + b) * k  # sous-titre gardé jusqu'au suivant (rien à entendre)
    return out

def ecrire_minutage(nom, spec, tempo=1.0):
    """sorties/minutage/<nom>.json : seconde (dans la vidéo finie) du début de chaque phrase lue, de chaque coup
    montré, de chaque pause, du hook et de la question finale. Sert au data analyst (rétention seconde par seconde)."""
    k = 1.0 / tempo if tempo else 1.0
    r = lambda t: round(float(t) * k, 2)
    phrases, cur, t0 = [], [], None
    for a, b, txt in spec.get("captions", []):
        if not cur: t0 = a
        cur.append(txt)
        if txt.rstrip()[-1:] in ".!?…":
            phrases.append({"t": r(t0), "texte": " ".join(cur)}); cur = []
    if cur: phrases.append({"t": r(t0), "texte": " ".join(cur)})
    coups = [{"t": r(t), "coup": d[0], "badge": d[1]} for t, typ, d in spec.get("actions", []) if typ == "coup"]
    pauses = [{"t": r(t), "duree": round(float(d[0]) * k, 2), "texte": d[1]}
              for t, typ, d in spec.get("actions", []) if typ == "quiz"]
    duree_v = r(spec.get("duree", 0))
    m = {"nom": nom, "tempo": round(tempo, 3), "duree_s": duree_v,
         "hook": {"texte": spec["hook"][0], "fin": r(spec["hook"][1])} if spec.get("hook") else None,
         "question": {"texte": spec.get("question"), "t": round(max(0.0, duree_v - 3.2), 2)} if spec.get("question") else None,
         "phrases": phrases, "coups": coups, "pauses": pauses,
         # 13/11 : tous les événements visuels (coup, flèche, zoom, étiquette, position) pour la porte du hook (plus grand trou)
         "evenements": sorted([{"t": r(t), "type": typ} for t, typ, d in spec.get("actions", [])
                               if typ in ("coup", "fleches", "zoom", "sticker", "position")], key=lambda e: e["t"])}
    d = os.path.join(SORTIES, "minutage"); os.makedirs(d, exist_ok=True)
    json.dump(m, open(os.path.join(d, f"{nom}.json"), "w"), ensure_ascii=False, indent=1)
    return f"{len(phrases)} phrases, {len(coups)} coups, {len(pauses)} pauses"  # dans la ligne OK : le journal ne garde que 3 lignes

def gaffe(cmd):
    """Démo « Ta pire gaffe » sans voix : puzzle du jour Lichess, bruitages + musique jazz chill."""
    import coach, gaffe as G
    spec, info = G.spec_depuis_puzzle(G.puzzle_du_jour())
    coach.FLIP = spec["noirs"]; coach.BG = coach.fond()
    tmp = tempfile.mkdtemp(); muet, fx = os.path.join(tmp, "muet.mp4"), os.path.join(tmp, "fx.wav")
    coach.run(spec, muet, fx, 1.0)
    os.makedirs(SORTIES, exist_ok=True); out = os.path.join(SORTIES, f"gaffe_{info['partie']}.mp4")
    mus = musique_fond(cmd)
    if mus:
        fc = ("[1:a]aresample=48000,aformat=channel_layouts=mono[f];[2:a]aresample=48000,aformat=channel_layouts=mono,volume=0.35[m];"
              "[f][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        sh("ffmpeg", "-y", "-loglevel", "error", "-i", muet, "-i", fx, "-stream_loop", "-1", "-i", mus, "-filter_complex", fc,
           "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out)
    else:
        sh("ffmpeg", "-y", "-loglevel", "error", "-i", muet, "-i", fx, "-c:v", "copy", "-c:a", "aac", "-shortest", out)
    info["video_s"] = round(duree(out), 1)
    return out, info

def boucle(cmd):
    import boucle as B
    out = os.path.join(SORTIES, f"boucle_{cmd['nom']}.mp4")
    B.fabriquer(cmd["nom"], out)
    return out, {"video_s": round(duree(out), 1)}

if __name__ == "__main__":
    os.makedirs(SORTIES, exist_ok=True)
    cmd = json.load(open(sys.argv[1]))
    res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle, "gaffe": gaffe, "test_voix": test_voix,
           "prof": lambda c: __import__("prof_montage").prof_video(c)}[cmd["type"]](cmd)  # prof_corrige (Simon, 29/10)
    print("OK", res[0], json.dumps(res[1], ensure_ascii=False))

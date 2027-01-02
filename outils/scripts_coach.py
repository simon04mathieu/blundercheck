"""Textes des vidéos coach. Repères entre crochets, placés juste avant le mot où l'action doit tomber :
[m SAN badge?]  joue un coup (badge : livre, bizarre, erreur, gaffe, mat, meilleur, bon)
[f a1b2 c3d4]   flèches
[p SAN SAN ...] remet la position (coups depuis le départ)
"""
SCRIPTS = {
"blackburne": ("blancs", """[m e4 livre] Après e4 [m e5 livre] e5, [m Nf3 livre] cavalier f3, [m Nc6 livre] cavalier c6, tu joues [m Bc4 livre] fou c4 ?
C'est l'Italienne, l'ouverture préférée des débutants. Mais fais très attention à ce coup : [m Nd4 bizarre] cavalier d4.
Ça ressemble à une erreur. Le pion e5 n'est plus défendu, [f f3e5] et ton cavalier peut le prendre.
Beaucoup de joueurs le prennent. [m Nxe5 erreur] Erreur. La dame noire sort en [m Qg5] g5.
Regarde : elle attaque [f g5e5 g5g2] ton cavalier, et ton pion g2.
Si tu continues avec [m Nxf7 gaffe] cavalier prend f7, pour attaquer la tour, c'est fini.
Dame prend [m Qxg2] g2. Tour [m Rf1] f1. Dame prend [m Qxe4+] e4, échec. Fou [m Be2] e2, et cavalier [m Nf3# mat] f3.
Échec et mat. Le bon coup, c'était simplement [p e4 e5 Nf3 Nc6 Bc4 Nd4] [f f3d4] cavalier prend [m Nxd4 meilleur] d4.
Tu échanges le cavalier gênant, et c'est toi qui es mieux.
Tu veux savoir quelles erreurs te coûtent tes parties ? Analyse-les gratuitement sur BlunderCheck."""),

"berger": ("noirs", """Tu joues les Noirs. Après e4 [m e4] [m e5 livre] e5, ton adversaire sort son fou en [m Bc4 livre] c4.
Tu joues [m Nc6 livre] cavalier c6, normal. Et là, la dame sort en [m Qh5 bizarre] h5.
C'est le coup du berger : la dame et le fou visent tous les deux [f h5f7 c4f7] le pion f7.
Et ce pion n'est défendu que par ton roi.
Le réflexe de beaucoup de joueurs, c'est d'attaquer la dame avec [m Nf6 gaffe] cavalier f6. Erreur fatale.
Dame prend [m Qxf7# mat] f7, et c'est mat en quatre coups. Ton roi ne peut pas reprendre, parce que le fou protège la dame.
Alors, comment se défendre ? [p e4 e5 Bc4 Nc6 Qh5] Il faut d'abord fermer la route de la dame avec [m g6 meilleur] g6.
La dame doit reculer, souvent en [m Qf3] f3, pour viser f7 encore une fois.
Et maintenant seulement, [m Nf6 bon] cavalier f6 : la route vers f7 est bloquée, et tu es même un peu mieux.
Tu veux savoir quelles erreurs te coûtent tes parties ? Analyse-les gratuitement sur BlunderCheck."""),

"petrov": ("noirs", """Tu joues la défense russe avec les Noirs : [m e4] e4 [m e5 livre] e5, [m Nf3] cavalier f3, [m Nf6 livre] cavalier f6.
Les Blancs prennent ton pion [m Nxe5] e5. Le réflexe, c'est de copier : cavalier prend [m Nxe4] e4.
Attention, ici la copie s'arrête. Dame [m Qe2] e2 ! La dame attaque ton cavalier [f e2e4] en e4.
Beaucoup de joueurs reculent avec [m Nf6 gaffe] cavalier f6. Et là, catastrophe.
Cavalier c6, [m Nc6+ bon] échec à la découverte ! La dame donne échec sur la colonne e,
et en même temps, le cavalier attaque [f c6d8] ta dame en d8.
Tu dois parer l'échec, [m Qe7] et tu perds ta [m Nxe7] dame.
Le bon coup, c'était [p e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2] dame [m Qe7 meilleur] e7. Tu bloques la colonne e.
Les Blancs reprennent ton cavalier, puis d6 attaque le cavalier cloué, et tu récupères ta pièce.
Retiens : dans la défense russe, on joue d'abord d6, avant de reprendre en e4.
Analyse tes parties gratuitement sur BlunderCheck."""),

"damiano": ("noirs", """Après e4 [m e4] [m e5 livre] e5, cavalier [m Nf3] f3, ton pion e5 est attaqué.
Beaucoup de débutants le défendent avec [m f6 erreur] f6. Mauvaise idée, et je vais te montrer pourquoi.
Les Blancs sacrifient leur cavalier : cavalier prend [m Nxe5 bon] e5 !
Si tu reprends avec f prend [m fxe5 gaffe] e5, la dame arrive en [m Qh5+] h5, échec.
Ton pion f6 a ouvert la diagonale [f h5e8] de ton roi.
Tu bloques avec [m g6] g6, et la dame prend [m Qxe5+] e5, échec, et elle attaque [f e5h8] ta tour h8 en même temps.
Tu pares l'échec, [m Qe7] et ta tour [m Qxh8] tombe.
Le bon coup, c'était [p e4 e5 Nf3 f6 Nxe5] dame [m Qe7 meilleur] e7. Tu ne prends pas le cavalier, tu l'attaques avec ta dame.
Tu restes moins bien, mais tu évites le désastre.
Et la vraie leçon : pour défendre e5, joue cavalier c6, pas f6.
Analyse tes parties gratuitement sur BlunderCheck."""),

"carokann": ("noirs", """Tu joues la Caro-Kann : e4 [m e4] [m c6 livre] c6, d4 [m d4] [m d5 livre] d5, cavalier [m Nc3] c3, d prend [m dxe4] e4, cavalier prend [m Nxe4] e4.
Tu développes ton cavalier en [m Nd7 livre] d7. Les Blancs jouent dame [m Qe2 bizarre] e2.
Ça a l'air d'un coup bizarre, mais regarde : la dame est sur la même colonne [f e2e8] que ton roi.
Ton pion e7 est cloué. Si tu sors l'autre cavalier en f6, [m Ngf6 gaffe] sans réfléchir,
c'est cavalier [m Nd6# mat] d6, échec et mat ! Le pion e7 ne peut pas prendre : il est cloué.
Et ton roi n'a aucune case : ton propre cavalier en d7 lui bloque la sortie.
Le bon coup, c'était [p e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Qe2] le cavalier de d7 en [m Ndf6 meilleur] f6.
Le même coup, mais avec l'autre cavalier : la case d7 se libère, et ton roi peut respirer.
Analyse tes parties gratuitement sur BlunderCheck."""),

"canne": ("blancs", """Tu joues l'Espagnole avec les Blancs : e4 [m e4 livre] [m e5 livre] e5, cavalier [m Nf3 livre] f3, cavalier [m Nc6 livre] c6, fou [m Bb5 livre] b5.
Les Noirs jouent [m Nf6 livre] cavalier f6, tu [m O-O livre] roques. Et là, coup bizarre : cavalier [m Ng4 bizarre] g4.
Tu le chasses avec [m h3] h3, et au lieu de reculer, les Noirs jouent [m h5 bizarre] h5 !
Le cavalier reste en prise. C'est un appât.
Si tu le prends, [m hxg4 gaffe] h prend g4, [m hxg4] la colonne h s'ouvre vers ton roi. [f h8h1]
Ton cavalier [m Ne1] recule, la dame arrive en [m Qh4] h4, tu joues [m f3] f3, pion [m g3] g3,
et rien n'arrête la dame : [m Bxc6] dame [m Qh1# mat] h1, échec et mat.
Le bon réflexe : ne mords pas à l'hameçon. [p e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4 h3 h5] Joue [m c3 meilleur] c3,
et ce cavalier en g4 est juste mal placé : c'est toi qui es mieux.
Analyse tes parties gratuitement sur BlunderCheck."""),

"magnus": ("noirs", """Tu joues la Sicilienne avec les Noirs. e4 [m e4] [m c5 livre] c5, cavalier [m Nf3] f3, [m d6 livre] d6,
d4, [m d4] c prend [m cxd4] d4, cavalier prend [m Nxd4] d4, cavalier [m Nf6 livre] f6, cavalier [m Nc3] c3, cavalier [m Nc6 livre] c6.
Les Blancs sortent leur fou en [m Bc4] c4, tu joues [m g6] g6.
Échange en [m Nxc6] c6, b prend [m bxc6] c6. Et là, pion [m e5 bon] e5 ! Il attaque [f e5f6] ton cavalier f6.
Le réflexe, c'est de prendre : d prend [m dxe5 gaffe] e5. Grave erreur.
Fou prend [m Bxf7+ bon] f7, échec ! Ton roi doit [m Kxf7] reprendre,
et la colonne d est ouverte : [f d1d8] dame prend [m Qxd8] d8. Ta dame tombe.
Le bon coup, c'était [p e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 Nc6 Bc4 g6 Nxc6 bxc6 e5] cavalier [m Ng4 meilleur] g4.
Tu sauves ton cavalier, ta dame reste protégée, et la partie reste jouable.
Analyse tes parties gratuitement sur BlunderCheck."""),

"elephant": ("blancs", """Tu joues le gambit dame avec les Blancs : d4 [m d4 livre] [m d5 livre] d5, c4 [m c4 livre] [m e6 livre] e6, cavalier [m Nc3 livre] c3, cavalier [m Nf6 livre] f6, fou [m Bg5 livre] g5.
Les Noirs jouent [m Nbd7] cavalier d7. Tu échanges en [m cxd5] d5, [m exd5] e prend d5,
et le pion d5 a l'air gratuit : ton cavalier peut [f c3d5] le prendre.
Ne le prends pas ! C'est le piège de l'éléphant.
Si tu prends, [m Nxd5 gaffe] les Noirs reprennent avec leur cavalier [m Nxd5 bizarre] et te laissent leur dame.
Tu la prends, [m Bxd8] et fou b4, [m Bb4+ bon] échec !
Ta dame doit s'interposer, [m Qd2] fou prend [m Bxd2+] d2, roi prend [m Kxd2] d2, roi prend [m Kxd8] d8.
Résultat : tu as perdu une pièce entière.
Le bon coup, c'était [p d4 d5 c4 e6 Nc3 Nf6 Bg5 Nbd7 cxd5 exd5] [m e3 meilleur] e3. Tranquille, solide, et la partie est égale.
Analyse tes parties gratuitement sur BlunderCheck."""),
}

import re
def texte_voix(s):
    t = re.sub(r"\[[^\]]*\]", "", s)
    return re.sub(r"\s+", " ", t).strip()

# ---------- lot 2 : quiz, légendes, rafales (21/10) ----------
F_TOUR = "fen:r1bqk2r/ppppbpp1/2n2n2/4p3/2B1P3/5N2/PPPP1PP1/RNBQK2R_w_KQkq_-_0_6"
F_CASE = "fen:r1bqk1nr/pppp1ppp/2n5/4p3/2b1P3/5N2/PPP2PPP/RNBQK2R_w_KQkq_-_0_6"
F_ROIS = "fen:8/8/4k3/8/4K3/8/8/8_w_-_-_0_1"
F_DAMES = "fen:6k1/1P3ppp/8/8/8/8/5PPP/3Q2K1_w_-_-_0_1"
OPERA = "e4 e5 Nf3 d6 d4 Bg4 dxe5 Bxf3 Qxf3 dxe5 Bc4 Nf6 Qb3 Qe7 Nc3 c6 Bg5 b5"
IMM = "e4 e5 f4 exf4 Bc4 Qh4+ Kf1 b5 Bxb5 Nf6 Nf3 Qh6 d3 Nh5 Nh4 Qg5 Nf5 c6 g4 Nf6 Rg1 cxb5"
SCRIPTS.update({
"enpassant": ("blancs", """Ce pion va prendre… dans le vide. Et pourtant, c'est un coup légal. Regarde. [m e4] e4, cavalier [m Nf6] f6.
Le pion avance en [m e5] e5 et chasse le cavalier. Les Noirs jouent [m d5] d5 : leur pion avance de deux cases, [f d7d5] et arrive juste à côté du pion blanc.
Et là, le pion blanc prend [m exd6 bon] en d6, sur une case vide. Le pion d5 disparaît.
C'est la prise en passant. Quand un pion avance de deux cases et arrive à côté d'un pion adverse, celui-ci peut le prendre comme s'il n'avait avancé que d'une case.
Une seule condition : il faut le faire tout de suite, au coup suivant. Si tu attends, c'est trop tard.
Beaucoup de joueurs croient à un bug quand ça leur arrive en ligne. Maintenant, tu sais.
Analyse tes parties gratuitement sur BlunderCheck."""),

"tour_attaquee": ("blancs", f"""[p {F_TOUR}] Les Blancs veulent roquer. Mais regarde : la tour h1 est attaquée [f h8h1] par la tour noire.
Est-ce qu'ils ont le droit de roquer ? Réfléchis deux secondes…
La réponse : oui ! [m O-O bon] Le roque est légal.
Pour roquer, il y a trois conditions, et elles concernent toutes le roi.
Un : le roi ne doit pas être en échec. Deux : il ne doit pas traverser une case attaquée. Trois : il ne doit pas arriver sur une case attaquée.
Ici, le roi passe par f1 et arrive en g1, deux cases que personne n'attaque. La tour, elle, a le droit d'être attaquée.
Beaucoup de joueurs n'osent pas roquer dans cette situation, alors qu'ils pourraient.
Analyse tes parties gratuitement sur BlunderCheck."""),

"case_attaquee": ("blancs", f"""[p {F_CASE}] Les Blancs veulent roquer. Le roi n'est pas en échec, il n'a jamais bougé, la tour non plus.
Alors, le roque est permis ? Réfléchis…
La réponse : non, c'est interdit ! Regarde le fou noir en c4. [f c4f1] Il contrôle la case f1.
Et pour roquer, le roi doit passer par f1. [f e1g1 c4f1] Or le roi n'a jamais le droit de traverser une case attaquée.
Même s'il n'est pas en échec au départ, et même s'il n'est pas en échec à l'arrivée.
La bonne idée, c'est de bloquer la diagonale du fou. Par exemple, dame [m Qe2 meilleur] e2.
La case f1 n'est plus attaquée, et le roque redevient possible.
Analyse tes parties gratuitement sur BlunderCheck."""),

"rois": ("blancs", f"""[p {F_ROIS}] Le roi blanc veut avancer en e5, [f e4e5] pour se rapprocher du roi noir.
Est-ce que c'est permis ? Réfléchis…
Non ! C'est interdit. La case e5 touche le roi noir : [f e6e5] elle est attaquée par lui.
Et un roi n'a jamais le droit d'aller sur une case attaquée.
Donc deux rois ne peuvent jamais se toucher. Il reste toujours au moins une case entre eux.
C'est ce qu'on appelle l'opposition, et en finale, elle décide souvent de la partie : le roi qui doit jouer est obligé de céder le passage.
Ici, les Blancs peuvent jouer roi [m Kd4 bon] d4, ou f4, mais jamais e5.
Analyse tes parties gratuitement sur BlunderCheck."""),

"deux_dames": ("blancs", f"""[p {F_DAMES}] Les Blancs ont déjà une dame. Et leur pion b7 arrive au bout de l'échiquier.
Est-ce qu'il a le droit de devenir une deuxième dame ? Réfléchis…
Oui ! Pion b8, [m b8=Q# mat] dame. Et en plus, c'est échec et mat !
La nouvelle dame attaque le roi sur la dernière rangée, [f b8g8] et ses propres pions l'empêchent de fuir.
La règle est simple : quand un pion arrive au bout, il se transforme en la pièce de ton choix. Dame, tour, fou ou cavalier, mais jamais un roi.
Et ça ne dépend pas des pièces que tu as déjà. En théorie, tu peux avoir jusqu'à neuf dames en même temps.
Analyse tes parties gratuitement sur BlunderCheck."""),

"opera": ("blancs", f"""Paris, 1858. Paul Morphy joue contre deux nobles, pendant un opéra. Il va gagner en dix-sept coups.
[p {OPERA}] Après neuf coups, Morphy a sorti toutes ses pièces. Les Noirs, eux, n'ont presque rien développé.
Alors il frappe : cavalier prend [m Nxb5 bon] b5 ! [m cxb5] Les Noirs prennent. Fou prend [m Bxb5+] b5, échec. [m Nbd7] Cavalier d7.
[m O-O-O] Grand roque, [m Rd8] tour d8. Tour prend [m Rxd7 bon] d7 ! Encore un sacrifice.
[m Rxd7] Tour prend, [m Rd1] l'autre tour arrive. [m Qe6] Dame e6. Fou prend [m Bxd7+] d7, échec, [m Nxd7] cavalier prend.
Et maintenant, dame [m Qb8+ meilleur] b8, échec ! Il donne sa dame. [m Nxb8] Le cavalier la prend, et tour [m Rd8# mat] d8. Échec et mat.
Tu veux savoir si tu développes tes pièces assez vite ? Analyse tes parties gratuitement sur BlunderCheck."""),

"reti": ("blancs", """Vienne, 1910. Réti contre Tartakower, un grand maître. La partie va durer onze coups.
[m e4] e4, [m c6] c6, [m d4] d4, [m d5] d5, cavalier [m Nc3] c3, d prend [m dxe4] e4, cavalier prend [m Nxe4] e4, cavalier [m Nf6] f6.
Dame [m Qd3] d3, [m e5] e5. d prend [m dxe5] e5, dame [m Qa5+] a5, échec, fou [m Bd2] d2, dame prend [m Qxe5] e5.
Et là, Réti fait le grand roque, [m O-O-O bizarre] et laisse son cavalier e4 en prise.
Les Noirs le prennent. [m Nxe4 erreur] Erreur. Dame [m Qd8+ meilleur] d8, échec ! Il sacrifie sa dame. Le roi doit [m Kxd8] la prendre.
Fou [m Bg5+ bon] g5 : échec double, du fou et de la tour. [f g5d8 d1d8] Le roi fuit en [m Kc7] c7.
Et fou [m Bd8# mat] d8. Échec et mat, en onze coups.
Tu veux voir les coups que tu rates dans tes parties ? Analyse-les gratuitement sur BlunderCheck."""),

"lasker": ("blancs", """Londres, 1912. Edward Lasker contre George Thomas. Un roi va traverser tout l'échiquier… pour mourir.
[p d4 e6 Nf3 f5 Nc3 Nf6 Bg5 Be7 Bxf6 Bxf6 e4 fxe4 Nxe4 b6 Ne5 O-O Bd3 Bb7] Après neuf coups, tout a l'air calme.
Dame [m Qh5 bizarre] h5, [m Qe7] dame e7. Et là : dame prend [m Qxh7+ meilleur] h7, échec ! Il sacrifie sa dame. [m Kxh7] Le roi prend.
Cavalier prend [m Nxf6+] f6, échec double. [m Kh6] Le roi monte en h6. Cavalier [m Neg4+] g4, échec, [m Kg5] le roi avance.
[m h4+] h4, échec, [m Kf4] f4. [m g3+] g3, échec, [m Kf3] f3. Fou [m Be2+] e2, échec, [m Kg2] g2. Tour [m Rh2+] h2, échec, [m Kg1] g1.
Le roi est parti de g8. Il est arrivé en g1. Et le mat, c'est un coup de roi : [m Kd2# mat] roi d2. La tour a1 donne échec, à la découverte.
Tu veux savoir quelles erreurs te coûtent tes parties ? Analyse-les gratuitement sur BlunderCheck."""),

"immortelle": ("blancs", f"""Londres, 1851. Anderssen contre Kieseritzky. Une partie qu'on appelle l'Immortelle.
[p {IMM}] Les Blancs ont déjà laissé un fou. Et ce n'est que le début.
[p {IMM} h4 Qg6 h5 Qg5 Qf3 Ng8 Bxf4 Qf6 Nc3 Bc5] Cavalier [m Nd5 bon] d5. La dame noire prend [m Qxb2] b2 et attaque la tour a1.
Anderssen s'en fiche. Fou [m Bd6 meilleur] d6 ! [m Bxg1] Les Noirs prennent la tour g1. Pion [m e5] e5.
[m Qxa1+] Et la dame prend l'autre tour, échec. Deux tours en moins. Roi [m Ke2] e2, [m Na6] cavalier a6.
Cavalier prend [m Nxg7+] g7, échec, [m Kd8] roi d8. Et maintenant, dame [m Qf6+ meilleur] f6, échec ! Il donne aussi sa dame.
[m Nxf6] Le cavalier prend, et fou [m Be7# mat] e7. Échec et mat, avec trois petites pièces.
Tu veux savoir quelles erreurs te coûtent tes parties ? Analyse-les gratuitement sur BlunderCheck."""),

"rafale1": ("blancs", """Cinq positions. À chaque fois, un seul coup fait mat. Tu as trois secondes.
[p fen:6k1/5ppp/8/8/8/8/5PPP/3R2K1_w_-_-_0_1] Un. Les Blancs jouent. Trois… deux… un… Tour [m Rd8# mat] d8 ! Le roi est enfermé par ses propres pions.
[p fen:6rk/6pp/8/6N1/8/8/6PP/6K1_w_-_-_0_1] Deux. Les Blancs jouent. Trois… deux… un… Cavalier [m Nf7# mat] f7 ! Le mat à l'étouffée.
[p e4 e5 Bc4 Nc6 Qh5 Nf6] Trois. Les Blancs jouent. Trois… deux… un… Dame prend [m Qxf7# mat] f7 ! Le coup du berger.
[p fen:7k/8/5K2/8/8/8/8/6Q1_w_-_-_0_1] Quatre. Les Blancs jouent. Trois… deux… un… Dame [m Qg7# mat] g7 ! Protégée par le roi.
[p fen:3r2k1/8/8/8/8/8/5PPP/6K1_b_-_-_0_1] Cinq. Cette fois, ce sont les Noirs. Trois… deux… un… Tour [m Rd1# mat] d1 ! Le mat du couloir.
Alors, combien sur cinq ? Dis-le en commentaire. Et pour t'entraîner sur tes propres erreurs, analyse tes parties gratuitement sur BlunderCheck."""),

"rafale2": ("blancs", """Cinq mats en un, niveau deux. Ils viennent tous de pièges et de parties célèbres. Trois secondes à chaque fois.
[p e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5 Bxd1 Bxf7+ Ke7] Un. Les Blancs jouent. Trois… deux… un… Cavalier [m Nd5# mat] d5 ! Le mat de Légal.
[p e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Qe2 Ngf6] Deux. Les Blancs jouent. Trois… deux… un… Cavalier [m Nd6# mat] d6 ! Le pion e7 est cloué.
[p e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 e6 Bc4 Qc7 O-O Nf6 Qe2 Ng4 h3 Nd4 Nxd4] Trois. Les Noirs jouent. Trois… deux… un… Dame [m Qh2# mat] h2 ! Le piège sibérien.
[p d4 Nf6 c4 e5 dxe5 Ng4 Bf4 Nc6 Nf3 Bb4+ Nbd2 Qe7 a3 Ngxe5 axb4] Quatre. Les Noirs jouent. Trois… deux… un… Cavalier [m Nd3# mat] d3 ! Le pion e2 ne peut pas prendre : il est cloué par la dame.
[p e4 e5 Nf3 d6 d4 Bg4 dxe5 Bxf3 Qxf3 dxe5 Bc4 Nf6 Qb3 Qe7 Nc3 c6 Bg5 b5 Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7 Rxd7 Rd1 Qe6 Bxd7+ Nxd7 Qb8+ Nxb8] Cinq. Les Blancs jouent. Trois… deux… un… Tour [m Rd8# mat] d8 ! La fin de la partie de l'Opéra.
Combien sur cinq ? Dis-le en commentaire. Et analyse tes propres parties gratuitement sur BlunderCheck."""),

"rafale3": ("blancs", """Quatre mats en un, niveau trois. Trois secondes à chaque fois.
[p d4 e5 dxe5 Nc6 Nf3 Qe7 Bf4 Qb4+ Bd2 Qxb2 Bc3 Bb4 Qd2 Bxc3 Qxc3] Un. Le gambit Englund. Les Noirs jouent. Trois… deux… un… Dame [m Qc1# mat] c1 !
[p e4 e5 Nf3 Nf6 Nxe5 Nc6 Nxc6 dxc6 d3 Bc5 Bg5 Nxe4 Bxd8 Bxf2+ Ke2] Deux. Le gambit Stafford. Les Noirs jouent. Trois… deux… un… Fou [m Bg4# mat] g4 ! Les Blancs ont pris la dame, et ils sont mat.
[p e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5 Nxf7 Qxg2 Rf1 Qxe4+ Be2] Trois. Le piège Blackburne. Les Noirs jouent. Trois… deux… un… Cavalier [m Nf3# mat] f3 !
[p e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nf6 Qd3 e5 dxe5 Qa5+ Bd2 Qxe5 O-O-O Nxe4 Qd8+ Kxd8 Bg5+ Kc7] Quatre. Réti contre Tartakower. Les Blancs jouent. Trois… deux… un… Fou [m Bd8# mat] d8 ! Un grand maître, mat en onze coups.
Tu les as tous trouvés ? Dis-le en commentaire. Et analyse tes propres parties gratuitement sur BlunderCheck."""),
})

# ---------- lot 3 : formats viraux US adaptés (21/10, 17 h 30) ----------
FISCH = "Nf3 Nf6 c4 g6 Nc3 Bg7 d4 O-O Bf4 d5 Qb3 dxc4 Qxc4 c6 e4 Nbd7 Rd1 Nb6 Qc5 Bg4 Bg5 Na4 Qa3 Nxc3 bxc3 Nxe4 Bxe7 Qb6 Bc4 Nxc3 Bc5 Rfe8+ Kf1"
FISCH_FIN = FISCH + " Be6 Bxb6 Bxc4+ Kg1 Ne2+ Kf1 Nxd4+ Kg1 Ne2+ Kf1 Nc3+ Kg1 axb6 Qb4 Ra4 Qxb6 Nxd1 h3 Rxa2 Kh2 Nxf2 Re1 Rxe1 Qd8+ Bf8 Nxe1 Bd5 Nf3 Ne4 Qb8 b5 h4 h5 Ne5 Kg7 Kg1 Bc5+ Kf1 Ng3+ Ke1 Bb4+ Kd1 Bb3+ Kc1 Ne2+ Kb1 Nc3+ Kc1"
KASP = "e4 d6 d4 Nf6 Nc3 g6 Be3 Bg7 Qd2 c6 f3 b5 Nge2 Nbd7 Bh6 Bxh6 Qxh6 Bb7 a3 e5 O-O-O Qe7 Kb1 a6 Nc1 O-O-O Nb3 exd4 Rxd4 c5 Rd1 Nb6 g3 Kb8 Na5 Ba8 Bh3 d5 Qf4+ Ka7 Rhe1 d4 Nd5 Nbxd5 exd5 Qd6"
KASP_FIN = KASP + " Rxd4 cxd4 Re7+ Kb6 Qxd4+ Kxa5 b4+ Ka4 Qc3 Qxd5 Ra7 Bb7 Rxb7 Qc4 Qxf6 Kxa3 Qxa6+ Kxb4 c3+ Kxc3 Qa1+ Kd2 Qb2+ Kd1 Bf1 Rd2 Rd7 Rxd7 Bxc4 bxc4 Qxh8 Rd3 Qa8 c3 Qa4+ Ke1 f4 f5 Kc1 Rd2 Qa7"
BODEN = "e4 e5 Nf3 d6 c3 f5 Bc4 Nf6 d4 fxe4 dxe5 exf3 exf6 Qxf6 gxf3 Nc6 f4 Bd7 Be3 O-O-O Nd2 Re8 Qf3 Bf5"
SCRIPTS.update({
"v_stafford": ("noirs", """Ce piège a rendu Eric Rosen célèbre sur Internet. Son nom : oh no, my queen.
[m e4] e4, [m e5] e5, cavalier [m Nf3] f3, cavalier [m Nf6 livre] f6. Les Blancs prennent [m Nxe5] e5, et toi, cavalier [m Nc6 bizarre] c6 ! C'est le gambit Stafford : tu donnes un pion.
Cavalier prend [m Nxc6] c6, d prend [m dxc6] c6. Tes pièces sortent toutes seules. [m d3] d3, fou [m Bc5] c5.
Et là, les Blancs attaquent ta dame : fou [m Bg5 gaffe] g5. Tout le monde pense que ta dame est perdue.
[q 3 Trouve_le_coup_des_Noirs] Mais tu joues cavalier prend [m Nxe4 meilleur] e4 ! Tu laisses ta dame. Fou prend [m Bxd8] d8 : oh no, my queen.
Fou prend [m Bxf2+] f2, échec. Le roi doit aller [m Ke2] en e2, et fou [m Bg4# mat] g4. Échec et mat.
Le bon coup pour les Blancs, c'était [p e4 e5 Nf3 Nf6 Nxe5 Nc6 Nxc6 dxc6 d3 Bc5] fou [m Be2 meilleur] e2. Le Stafford gagne vite, mais il perd contre la bonne défense.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_englund": ("noirs", """Le gambit Englund. Une ouverture douteuse… qui cache un piège mortel.
[m d4] d4, [m e5 bizarre] e5 ! Tu donnes un pion. d prend [m dxe5] e5, cavalier [m Nc6] c6, cavalier [m Nf3] f3, dame [m Qe7] e7.
Fou [m Bf4] f4 pour défendre le pion. Et là, dame [m Qb4+ bon] b4, échec ! Elle vise aussi b2. Fou [m Bd2] d2, dame prend [m Qxb2] b2.
La tour a1 est attaquée. Le réflexe des Blancs : fou [m Bc3 gaffe] c3, pour chasser ta dame. Erreur fatale.
[q 3 Trouve_le_coup_des_Noirs] Fou [m Bb4 meilleur] b4 ! Tu cloues le fou contre le roi. Dame [m Qd2] d2 pour le protéger, fou prend [m Bxc3] c3, dame prend [m Qxc3] c3.
Et dame [m Qc1# mat] c1. Échec et mat.
Le bon coup, c'était [p d4 e5 dxe5 Nc6 Nf3 Qe7 Bf4 Qb4+ Bd2 Qxb2] cavalier [m Nc3 meilleur] c3.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_lasker": ("noirs", """Le piège de Lasker. Il finit par un coup que tu ne verras presque jamais : une promotion en cavalier.
Contre le gambit dame, [m d4] d4, [m d5] d5, [m c4] c4, tu joues [m e5 bizarre] e5 : le contre-gambit Albin.
d prend [m dxe5] e5, [m d4] d4. Ce pion gêne énormément les Blancs. Ils jouent [m e3 erreur] e3 pour s'en débarrasser.
Fou [m Bb4+] b4, échec, fou [m Bd2] d2, d prend [m dxe3] e3. Et les Blancs prennent ton fou : [m Bxb4 gaffe] fou prend b4. Grave erreur.
e prend [m exf2+ bon] f2, échec. Le roi va [m Ke2] en e2. Et maintenant : f prend [m fxg1=N+ meilleur] g1, et le pion devient… un cavalier ! Échec !
Une dame en g1 ne donnait pas échec. Le cavalier, si. Roi [m Ke1] e1, dame [m Qh4+] h4, échec, et l'attaque noire est gagnante.
Le bon coup, c'était [p d4 d5 c4 e5 dxe5 d4 e3 Bb4+ Bd2 dxe3] f prend [m fxe3 meilleur] e3.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_noe": ("noirs", """Le piège de l'arche de Noé. Il est très ancien, et il attrape encore des joueurs tous les jours.
Partie espagnole : [m e4] e4, [m e5] e5, cavalier [m Nf3] f3, cavalier [m Nc6] c6, fou [m Bb5] b5, [m a6] a6, fou [m Ba4] a4, [m d6] d6.
[m d4] d4, [m b5] b5, fou [m Bb3] b3. Et là, cavalier prend [m Nxd4 bizarre] d4 ! Cavalier [m Nxd4] reprend, e prend [m exd4] d4.
Les Blancs reprennent avec la dame : [m Qxd4 gaffe] dame prend d4. Erreur. [q 3 Trouve_le_coup_des_Noirs] Pion [m c5 bon] c5 ! La dame doit partir, [m Qd5] en d5, pour attaquer la tour a8.
Fou [m Be6] e6, dame [m Qc6+] c6, échec, fou [m Bd7] d7, dame [m Qd5] d5. Et pion [m c4 meilleur] c4.
Le fou b3 est enfermé : tes pions b5 et c4 le bloquent, et ses propres pions a2 et c2 aussi. Il est perdu.
Le bon coup, c'était [p e4 e5 Nf3 Nc6 Bb5 a6 Ba4 d6 d4 b5 Bb3 Nxd4 Nxd4 exd4] [m c3 meilleur] c3 : on donne un pion, pas une pièce.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_mortimer": ("noirs", """Le piège Mortimer. Tu laisses un pion en prise… exprès.
Partie espagnole, défense berlinoise : [m e4] e4, [m e5] e5, cavalier [m Nf3] f3, cavalier [m Nc6] c6, fou [m Bb5] b5, cavalier [m Nf6] f6.
Les Blancs jouent tranquille, [m d3] d3. Et toi, cavalier [m Ne7 bizarre] e7 ! Un coup bizarre. Le pion e5 n'est plus défendu.
Les Blancs le prennent : cavalier prend [m Nxe5 gaffe] e5. Et là, [m c6 meilleur] c6 ! Le fou b5 est attaqué.
Si le fou recule [m Bc4] en c4, dame [m Qa5+ bon] a5, échec, [f a5e5] et ta dame attaque aussi le cavalier e5. Les Blancs perdent une pièce.
Le bon coup, c'était de ne pas toucher au pion : [p e4 e5 Nf3 Nc6 Bb5 Nf6 d3 Ne7] petit roque, [m O-O meilleur] et la partie est égale.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_tarrasch": ("blancs", """Le piège Tarrasch, dans l'espagnole ouverte. Une position très jouée en club.
[p e4 e5 Nf3 Nc6 Bb5 a6 Ba4 Nf6 O-O Nxe4 d4 b5 Bb3 d5 dxe5 Be6 c3 Be7 Re1 O-O] Les Blancs jouent cavalier [m Nd4 bon] d4. Il attaque le fou e6 et le cavalier c6.
Les Noirs protègent tout avec dame [m Qd7 gaffe] d7. Erreur. Cavalier prend [m Nxe6] e6, f prend [m fxe6] e6.
[q 3 Trouve_le_coup_des_Blancs] Et maintenant : tour prend [m Rxe4 meilleur] e4 ! Le pion d5 est le seul qui bloque la colonne d. [f d1d7]
Si d prend [m dxe4] e4, la colonne s'ouvre, et dame prend [m Qxd7] d7. La dame noire tombe.
Le bon coup pour les Noirs, c'était [p e4 e5 Nf3 Nc6 Bb5 a6 Ba4 Nf6 O-O Nxe4 d4 b5 Bb3 d5 dxe5 Be6 c3 Be7 Re1 O-O Nd4] cavalier prend [m Nxe5 meilleur] e5.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_siberien": ("noirs", """S'il prend ce cavalier, c'est mat en h2. Voici le piège sibérien, contre le gambit Smith-Morra.
[m e4] e4, [m c5] c5, [m d4] d4, c prend [m cxd4] d4, [m c3] le pion c3 : les Blancs offrent un pion. d prend [m dxc3] c3, cavalier prend [m Nxc3] c3.
[p e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 e6 Bc4 Qc7 O-O Nf6 Qe2] Quelques coups plus tard, les Blancs ont roqué, leur dame est en e2.
Tu joues cavalier [m Ng4 bizarre] g4. Il vise h2, [f c7h2] avec ta dame. Les Blancs le chassent : [m h3] h3.
[q 3 Trouve_le_coup_des_Noirs] Et toi, au lieu de reculer : cavalier [m Nd4 bon] d4 ! Tu attaques la dame. Les Blancs prennent : [m Nxd4 gaffe] cavalier prend d4.
Et dame [m Qh2# mat] h2. Échec et mat ! Le cavalier g4 protège ta dame.
Et s'ils avaient pris le cavalier g4, tu prenais leur dame en e2, avec échec.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_kieninger": ("noirs", """Le piège Kieninger, dans le gambit de Budapest.
[m d4] d4, cavalier [m Nf6] f6, [m c4] c4, [m e5 bizarre] e5 ! d prend [m dxe5] e5, cavalier [m Ng4] g4 : tu vas récupérer le pion.
Fou [m Bf4] f4, cavalier [m Nc6] c6, cavalier [m Nf3] f3, fou [m Bb4+] b4, échec, cavalier [m Nbd2] d2, dame [m Qe7] e7.
Les Blancs chassent ton fou : [m a3] a3. [q 3 Trouve_le_coup_des_Noirs] Et tu reprends le pion, cavalier prend [m Ngxe5 bon] e5, en laissant ton fou !
Les Blancs le prennent : [m axb4 gaffe] a prend b4. Et cavalier [m Nd3# mat] d3. Échec et mat !
Le pion e2 pourrait prendre… mais il est cloué par ta dame. [f e7e1]
Le bon coup, c'était [p d4 Nf6 c4 e5 dxe5 Ng4 Bf4 Nc6 Nf3 Bb4+ Nbd2 Qe7 a3 Ngxe5] cavalier prend [m Nxe5 meilleur] e5.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_foiefrit": ("blancs", """L'attaque du foie frit. Une des attaques les plus connues sur Internet.
[m e4] e4, [m e5] e5, cavalier [m Nf3] f3, cavalier [m Nc6] c6, fou [m Bc4] c4, cavalier [m Nf6] f6.
Cavalier [m Ng5 bizarre] g5 ! Tu vises f7 [f g5f7 c4f7] avec deux pièces. Les Noirs bloquent : [m d5] d5, e prend [m exd5] d5.
Et beaucoup reprennent avec le cavalier : [m Nxd5 erreur] cavalier prend d5. [q 3 Trouve_le_coup_des_Blancs] C'est là que tu sacrifies.
Cavalier prend [m Nxf7 bon] f7 ! Le roi [m Kxf7] prend, dame [m Qf3+] f3, échec. Le roi monte [m Ke6] en e6 pour protéger son cavalier.
Cavalier [m Nc3] c3 : tu attaques le cavalier cloué, et le roi noir est au milieu de l'échiquier. Ça, c'est le foie frit.
Pour les Noirs, le bon coup était [p e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5] cavalier [m Na5 meilleur] a5.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_tennison": ("blancs", """Le gambit Tennison. Peu de gens le connaissent, et c'est pour ça qu'il marche.
Cavalier [m Nf3] f3, [m d5] d5, [m e4 bizarre] e4 ! Tu donnes un pion. d prend [m dxe4] e4, cavalier [m Ng5] g5 : tu vas le récupérer.
Cavalier [m Nf6] f6, [m d3] d3, e prend [m exd3] d3, fou prend [m Bxd3] d3.
Les Noirs veulent chasser ton cavalier : [m h6 gaffe] h6. Erreur. [q 3 Trouve_le_coup_des_Blancs] Cavalier prend [m Nxf7 bon] f7 ! Le roi [m Kxf7] prend… et fou [m Bg6+ meilleur] g6, échec !
Si le roi prend [m Kxg6] le fou, dame prend [m Qxd8] d8. La colonne d s'est ouverte, et la dame noire tombe.
Le bon coup pour les Noirs, c'était [p Nf3 d5 e4 dxe4 Ng5 Nf6 d3 exd3 Bxd3] cavalier [m Nc6 meilleur] c6.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_halosar": ("blancs", """Le piège Halosar, dans le gambit Blackmar-Diemer.
[m d4] d4, [m d5] d5, [m e4 bizarre] e4 ! d prend [m dxe4] e4, cavalier [m Nc3] c3, cavalier [m Nf6] f6, [m f3] f3, e prend [m exf3] f3, dame prend [m Qxf3] f3.
Les Noirs prennent un deuxième pion : dame prend [m Qxd4] d4. Fou [m Be3] e3, dame [m Qb4] b4, et grand roque [m O-O-O] : ta tour arrive sur la colonne d.
Les Noirs attaquent ta dame : fou [m Bg4 gaffe] g4. [q 3 Trouve_le_coup_des_Blancs] Et toi, tu la laisses ! Cavalier [m Nb5 meilleur] b5 ! [f b5c7]
Si le fou prend [m Bxf3] ta dame, cavalier prend [m Nxc7# mat] c7. Échec et mat ! La tour d1 tient la case d8.
Le bon coup pour les Noirs, c'était [p d4 d5 e4 dxe4 Nc3 Nf6 f3 exf3 Qxf3 Qxd4 Be3 Qb4 O-O-O] [m c6 meilleur] c6, qui contrôle b5.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_philidor": ("blancs", """Un piège de la défense Philidor. Philidor, c'était un Français, le meilleur joueur du dix-huitième siècle.
[m e4] e4, [m e5] e5, cavalier [m Nf3] f3, [m d6] d6, [m d4] d4, cavalier [m Nd7] d7, fou [m Bc4] c4.
Les Noirs sortent leur fou : [m Be7 gaffe] e7. Erreur ! d prend [m dxe5] e5, d prend [m dxe5] e5. Dame [m Qd5 meilleur] d5 !
[f d5f7 c4f7] Elle menace dame prend f7, échec et mat. Les Noirs défendent avec cavalier [m Nh6] h6.
Et fou prend [m Bxh6 bon] h6 ! Si g prend h6, dame prend f7, et c'est mat. Les Noirs perdent une pièce.
Le bon coup, c'était [p e4 e5 Nf3 d6 d4 Nd7 Bc4] [m c6 meilleur] c6.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_francaise": ("noirs", """Tu joues la défense française ? Alors ce piège est pour toi.
[m e4] e4, [m e6 livre] e6, [m d4] d4, [m d5] d5, [m e5] e5 : la variante d'avance. [m c5] c5, [m c3] c3, cavalier [m Nc6] c6, cavalier [m Nf3] f3, dame [m Qb6] b6.
Tout le monde attaque d4. Fou [m Bd3] d3, c prend [m cxd4] d4, c prend [m cxd4] d4. Le pion d4 a l'air faible.
Cavalier prend [m Nxd4 gaffe] d4 ? Cavalier [m Nxd4] reprend, dame prend [m Qxd4] d4… et fou [m Bb5+ meilleur] b5, échec !
[f d1d4] La dame d1 voit ta dame. Quoi que tu joues, elle la prend.
Le bon coup, c'était [p e4 e6 d4 d5 e5 c5 c3 Nc6 Nf3 Qb6 Bd3 cxd4 cxd4] fou [m Bd7 meilleur] d7.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_legal": ("blancs", """Le mat de Légal. Légal, c'était un joueur français du dix-huitième siècle, au café de la Régence, à Paris.
[m e4] e4, [m e5] e5, cavalier [m Nf3] f3, [m d6] d6, fou [m Bc4] c4, fou [m Bg4] g4 : il cloue ton cavalier sur ta dame.
Cavalier [m Nc3] c3, [m g6 erreur] g6. Et là, tu fais l'impensable : cavalier prend [m Nxe5 meilleur] e5 ! Tu laisses ta dame.
Les Noirs la prennent : fou prend [m Bxd1 gaffe] d1. Fou prend [m Bxf7+] f7, échec, le roi doit aller [m Ke7] en e7,
et cavalier [m Nd5# mat] d5. Échec et mat avec trois petites pièces.
Pour les Noirs, il fallait reprendre le cavalier, d prend e5 : ils perdaient un pion, pas la partie.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_qga": ("blancs", """Gambit dame accepté. Les Noirs prennent le pion c4… et veulent le garder. Grosse erreur.
[m d4] d4, [m d5] d5, [m c4] c4, d prend [m dxc4] c4, [m e3] e3. Les Noirs défendent leur pion avec [m b5 gaffe] b5.
[m a4] a4 ! Tu attaques la chaîne. [m c6] c6 pour tenir, a prend [m axb5] b5, c prend [m cxb5] b5.
Et maintenant : dame [m Qf3 meilleur] f3 ! [f f3a8] La grande diagonale est ouverte, la dame attaque la tour a8.
Les Noirs ne peuvent pas tout sauver : ils perdent du matériel.
Le bon coup, c'était [p d4 d5 c4 dxc4 e3] cavalier [m Nf6 meilleur] f6, sans s'accrocher au pion.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_bongcloud": ("blancs", """Le champion du monde a ouvert une partie avec le pire coup possible.
Magnus Carlsen contre Hikaru Nakamura, mars 2021, en ligne. [m e4] e4, [m e5] e5. Et Magnus joue… roi [m Ke2 bizarre] e2.
C'est le Bongcloud, une ouverture-blague. Et Nakamura répond pareil : roi [m Ke7 bizarre] e7 !
Roi [m Ke1] e1, roi [m Ke8] e8. Roi [m Ke2] e2, roi [m Ke7] e7. Et ils répètent les coups : nulle.
Pourquoi ? Les deux étaient déjà qualifiés, la partie ne comptait plus. Alors ils se sont amusés.
En vrai, ce roi en e2 bloque ton fou et ta dame, et il perd le droit de roquer. C'est juste mauvais.
Mais quand tu es champion du monde, tu as le droit. Toi, tu joues quoi au premier coup ? Dis-le en commentaire.
Et analyse tes parties gratuitement sur BlunderCheck."""),

"v_fischer": ("noirs", f"""New York, 1956. Bobby Fischer a treize ans. En face, Donald Byrne, un des meilleurs joueurs américains. On l'appelle la partie du siècle.
[p {FISCH}] Au dix-septième coup, la dame noire est attaquée [f c5b6] par le fou c5. Tout le monde attend que Fischer la sauve.
Et il joue fou [m Be6 meilleur] e6 ! Il laisse sa dame. Byrne la prend : fou prend [m Bxb6] b6.
Et Fischer lance un moulin : fou prend [m Bxc4+ bon] c4, échec. Roi [m Kg1] g1, cavalier [m Ne2+] e2, échec, roi [m Kf1] f1,
cavalier prend [m Nxd4+] d4, échec, roi [m Kg1] g1, cavalier [m Ne2+] e2, roi [m Kf1] f1, cavalier [m Nc3+] c3, roi [m Kg1] g1, et a prend [m axb6] b6.
Pour sa dame, Fischer récupère deux fous, un pion, et bientôt une tour.
[p {FISCH_FIN}] Vingt coups plus tard, tour [m Rc2# mat] c2. Échec et mat, par un gamin de treize ans.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_kasparov": ("blancs", f"""Wijk aan Zee, 1999. Kasparov contre Topalov. Pour beaucoup, c'est la plus belle partie de Kasparov.
[p {KASP}] Position tendue. Et Kasparov joue tour prend [m Rxd4 meilleur] d4 ! Il donne une tour.
Topalov [m cxd4] prend. Tour [m Re7+ bon] e7, échec ! Roi [m Kb6] b6, dame prend [m Qxd4+] d4, échec, le roi prend [m Kxa5] le cavalier,
[m b4+] b4, échec, roi [m Ka4] a4. Le roi noir part en promenade… dans le camp blanc. Dame [m Qc3] c3, et la chasse continue.
[p {KASP_FIN}] Le roi noir finit par descendre jusqu'en d1, et Topalov abandonne au quarante-quatrième coup.
Une tour donnée au vingt-quatrième coup, et vingt coups de chasse au roi. Toi, tu aurais osé ?
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_boden": ("noirs", f"""Le mat de Boden. Deux fous qui se croisent, et le roi est mort.
Londres, 1853, Schulder contre Boden. [p {BODEN}] Les Blancs font le grand roque : [m O-O-O erreur] grand roque.
Boden joue [m d5 bon] d5 ! Il ouvre la diagonale de son fou. Si fou prend [m Bxd5] d5 :
dame prend [m Qxc3+ meilleur] c3, échec ! Sacrifice de dame. b prend [m bxc3] c3, et fou [m Ba3# mat] a3. Échec et mat !
Les deux fous, [f f5b1 a3c1] en croix, ferment toutes les cases du roi. C'est le mat de Boden.
Retiens ce dessin : il peut tomber dès que tu fais le grand roque.
Analyse tes parties gratuitement sur BlunderCheck."""),

"v_etouffee": ("blancs", """Le mat à l'étouffée. Le plus beau mat des échecs, et il se joue avec un cavalier.
[p fen:r3r2k/pp4pp/8/6N1/2Q5/q7/P4PPP/6K1_w_-_-_0_1] Les Blancs jouent. Cavalier [m Nf7+ bon] f7, échec. Le roi doit aller [m Kg8] en g8.
Cavalier [m Nh6+] h6 : échec double, de la dame et du cavalier ! Le roi retourne [m Kh8] en h8. S'il va en f8, dame f7, c'est mat.
Et maintenant, le coup de génie : dame [m Qg8+ meilleur] g8, échec ! Tu sacrifies ta dame.
Le roi ne peut pas la prendre, le cavalier la protège. Alors la tour [m Rxg8] prend. Et cavalier [m Nf7# mat] f7. Échec et mat !
Le roi est enfermé par ses propres pièces. On l'appelle aussi le legs de Philidor, du nom d'un joueur français.
Analyse tes parties gratuitement sur BlunderCheck."""),
})

# ---------- format PERSO (21/10, 21 h 45) : personnages BlunderCheck, voix expressive, pas de musique ----------
# Repères en plus : [s genre case durée texte?] autocollant (bonbon, couronne, tag), [z case(s) facteur durée] zoom,
# [x son] bruitage, [h] fin du hook (le bandeau fixe s'arrête là). Personnages : la Gourmande (dame adverse),
# les bonbons (pions ou pièces offerts), le poney (cavalier), le pigeon (l'adversaire), toi.
LASKER_PONEY = "d4 d5 c4 e5 dxe5 d4 e3 Bb4+ Bd2 dxe3 Bxb4 exf2+ Ke2 fxg1=N+"
PERSO = {
"perso_lasker": {
    "cote": "noirs",
    "hook": "Arrête de faire une dame.|Ici, fais un poney.",
    # texte lu par ElevenLabs v3 (indications de jeu entre crochets, non prononcées ; cases en toutes lettres)
    "voix": """[mischievously] Arrête de faire une dame à chaque promotion. Ici, tu fais un poney.
[fast] On rembobine. Il joue dé quatre, dé cinq, cé quatre.
Toi, tu lui poses un bonbon : e cinq. Le pigeon le mange. [amused] Miam.
Tu avances dé quatre. Ça le gêne. Il joue e trois.
Fou bé quatre, échec. Fou dé deux. Tu prends e trois.
[whispers] Et là, il voit un gros bonbon : ton fou. [mocking] Il le mange. Erreur !
Tu prends effe deux, échec. Son roi monte en e deux.
Ton pion arrive au bout. Tout le monde fait une dame. Pas toi.
[excited] Tu fais un poney. Échec ! Une dame ? La Gourmande prenait la tienne, avec échec. Fini.
Le poney, lui, donne échec. Pas le temps.
Il prend le poney ? Fou gé quatre, échec. Son roi bouge… [laughs] et la Gourmande tombe.
Il ne le prend pas ? Roi e un, dame hache quatre, échec. Son roi se promène.
[smug] Le pigeon, c'était lui. Analyse tes parties sur BlunderCheck.""",
    "script": """[p d4 d5 c4 e5 dxe5 d4 e3 Bb4+ Bd2 dxe3 Bxb4 exf2+ Ke2] [f f2g1] Arrête de faire une dame à chaque promotion. [s tag e2 3.5 LE_PIGEON] Ici, tu fais un poney.
[h] [p] On rembobine. Il joue [m d4] d4, [m d5] d5, [m c4] c4.
Toi, tu lui poses un bonbon : [m e5 bizarre] e5. [s bonbon e5 2.5] Le pigeon le mange. [m dxe5] Miam.
Tu avances [m d4] d4. Ça le gêne. Il joue [m e3 erreur] e3.
Fou [m Bb4+] b4, échec. Fou [m Bd2] d2. Tu prends [m dxe3] e3.
Et là, il voit un gros bonbon : [s bonbon b4 2.5] ton fou. Il le mange. [m Bxb4 gaffe] Erreur !
Tu prends [m exf2+] f2, échec. Son roi monte [m Ke2] en e2.
Ton pion arrive au bout. [f f2g1] Tout le monde fait une dame. Pas toi.
Tu fais un poney. [m fxg1=N+ brillant] [z e2g1 1.45 2.6] Échec ! [s tag g1 2.5 LE_PONEY]
Une dame ? [s couronne d1 3.5] La Gourmande prenait la tienne, [f d1d8] avec échec. Fini.
Le poney, lui, donne échec. Pas le temps.
Il prend le poney ? [m Rxg1] Fou [m Bg4+ bon] g4, échec. [f g4d1] [s couronne d1 2.6] Son roi bouge, [m Kf2] et la Gourmande [m Bxd1] [z d1 1.6 2.0] [x impact] tombe.
Il ne le prend pas ? [p """ + LASKER_PONEY.replace(" ", " ") + """] Roi [m Ke1] e1, dame [m Qh4+ bon] h4, échec. [z e1 1.4 1.8] Son roi se promène.
Le pigeon, c'était lui. Analyse tes parties sur BlunderCheck.""",
},
"perso_legal": {
    # 22/10 (Simon) : style « bonbon / pigeon » enfantin mais percutant ; la voix ne dit aucune case (pas de souci de prononciation)
    "cote": "blancs",
    "hook": "Donne ta dame au pigeon.|Oui, ta dame.",
    "voix": """[mischievously] Donne ta dame au pigeon. Oui, ta dame entière.
[fast] On rembobine. Ton pion avance de deux cases. Il fait pareil. Ton poney sort. Lui avance un petit pion. Ton fou sort et vise son roi.
Son fou sort aussi, et il cloue ton poney sur ta dame. [mocking] Il est fier.
Ton deuxième poney sort. Lui joue un petit pion, sans réfléchir.
[whispers] Et là, tu lui tends le plus gros bonbon du monde. Ton poney mange son pion, et tu laisses ta dame.
[amused] Le pigeon la voit toute seule. Il la mange. Miam.
[excited] Ton fou fonce : échec ! Son roi n'a qu'une case.
Ton deuxième poney saute. [laughs] Échec et mat. Avec trois petites pièces.
[smug] Il a mangé ta dame. Toi, tu as mangé la partie. Analyse tes parties sur BlunderCheck.""",
    "script": """[p e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5] [f g4d1] Donne ta dame au pigeon. [s tag d1 3.0 CADEAU] Oui, ta dame entière.
[h] [p] On rembobine. Ton pion [m e4] avance de deux cases. Il fait [m e5] pareil. Ton poney [m Nf3] sort. Lui avance un [m d6] petit pion. Ton fou [m Bc4] sort [f c4f7] et vise son roi.
Son fou sort aussi, [m Bg4] et il cloue ton poney [f g4d1] sur ta dame. Il est fier.
Ton deuxième poney [m Nc3] sort. Lui joue un petit pion, [m g6 erreur] sans réfléchir.
Et là, tu lui tends le plus gros bonbon du monde. [s bonbon d1 3.0] Ton poney mange son pion, [m Nxe5 brillant] et tu laisses ta dame.
Le pigeon la voit toute seule. Il la mange. [m Bxd1 gaffe] Miam. [s tag d1 2.5 LE_PIGEON]
Ton fou fonce : [m Bxf7+] échec ! Son roi n'a qu'une case. [m Ke7]
Ton deuxième poney saute. [m Nd5# mat] [z e7d5 1.45 2.6] [x impact] Échec et mat. Avec trois petites pièces.
Il a mangé ta dame. Toi, tu as mangé la partie. Analyse tes parties sur BlunderCheck.""",
},
}

# ---------- hooks affichés dès l'image 1 (règle 2) pour les scripts coach ; le bandeau tient jusqu'à la fin de la 1re phrase ----------
HOOKS = {
    "v_stafford": "Il prend ta dame…|et il se fait mater.",
    "v_englund": "Ce gambit douteux|fait mat en 8 coups.",
    "v_noe": "Ton fou peut être|enfermé vivant.",
    "v_halosar": "Il laisse sa dame…|et fait mat.",
    "v_foiefrit": "Tu connais|l'attaque du foie frit ?",
    "v_kieninger": "Prends ce fou|et c'est mat en d3.",
    "v_tennison": "Sa dame tombe|en 8 coups.",
    "v_tarrasch": "Le piège qui gagne la dame|dans l'espagnole.",
    "v_siberien": "Il prend ce cavalier ?|Mat en h2.",
    "v_mortimer": "Laisse ce pion en prise.|Exprès.",
}

# ---------- image 1 = la position finale (règle 3), montrée sous le hook avant de rembobiner ----------
TEASERS = {
    "v_siberien": "e4 c5 d4 cxd4 c3 dxc3 Nxc3 Nc6 Nf3 e6 Bc4 Qc7 O-O Nf6 Qe2 Ng4 h3 Nd4 Nxd4 Qh2#",
    "v_stafford": "e4 e5 Nf3 Nf6 Nxe5 Nc6 Nxc6 dxc6 d3 Bc5 Bg5 Nxe4 Bxd8 Bxf2+ Ke2 Bg4#",
    "v_englund": "d4 e5 dxe5 Nc6 Nf3 Qe7 Bf4 Qb4+ Bd2 Qxb2 Bc3 Bb4 Qd2 Bxc3 Qxc3 Qc1#",
    "v_noe": "e4 e5 Nf3 Nc6 Bb5 a6 Ba4 d6 d4 b5 Bb3 Nxd4 Nxd4 exd4 Qxd4 c5 Qd5 Be6 Qc6+ Bd7 Qd5 c4",
    "v_halosar": "d4 d5 e4 dxe4 Nc3 Nf6 f3 exf3 Qxf3 Qxd4 Be3 Qb4 O-O-O Bg4 Nb5 Bxf3 Nxc7#",
    "v_foiefrit": "e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 d5 exd5 Nxd5 Nxf7 Kxf7 Qf3+ Ke6 Nc3",
    "v_kieninger": "d4 Nf6 c4 e5 dxe5 Ng4 Bf4 Nc6 Nf3 Bb4+ Nbd2 Qe7 a3 Ngxe5 axb4 Nd3#",
    "v_tennison": "Nf3 d5 e4 dxe4 Ng5 Nf6 d3 exd3 Bxd3 h6 Nxf7 Kxf7 Bg6+ Kxg6 Qxd8",
    "v_tarrasch": "e4 e5 Nf3 Nc6 Bb5 a6 Ba4 Nf6 O-O Nxe4 d4 b5 Bb3 d5 dxe5 Be6 c3 Be7 Re1 O-O Nd4 Qd7 Nxe6 fxe6 Rxe4 dxe4 Qxd7",
}
# ---------- question affichée sur les dernières secondes (pousse aux commentaires) ----------
QUESTIONS = {}
QUESTION_DEFAUT = "Tu l'aurais vu ?|Réponds en commentaire."

# ---------- file du 22-23/10 (scénariste) : test FIN (pigeon_jour #1 A, #2 B), quiz_legal #2, ANALYSE n° 1 ----------
# Coups vérifiés python-chess + Stockfish 19 par le producteur (23/10, 1 h). Aucune case dite.
PIGEON1 = "e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4 h3 h5 hxg4 hxg4 Ne1 Qh4 f3 g3 d4 Qh2#"
PIGEON2 = "e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5 Nxf7 Qxg2 Rf1 Qxe4+ Be2 Nf3#"
KRAMNIK_34 = "d4 d5 c4 dxc4 e4 b5 a4 c6 Nc3 b4 Na2 Nf6 e5 Nd5 Bxc4 e6 Nf3 a5 Bg5 Qb6 Nc1 Ba6 Qe2 h6 Be3 Bxc4 Qxc4 Nd7 Nb3 Be7 Rc1 O-O O-O Rfc8 Qe2 c5 Nfd2 Qc6 Qh5 Qxa4 Nxc5 Nxc5 dxc5 Nxe3 fxe3 Bxc5 Qxf7+ Kh8 Qf3 Rf8 Qe4 Qd7 Nb3 Bb6 Rfd1 Qf7 Rf1 Qa7 Rxf8+ Rxf8 Nd4 a4 Nxe6 Bxe3+ Kh1 Bxc1 Nxf8"
PERSO.update({
"pigeon_jour_1": {
    "cote": "noirs",
    "hook": "S'il mange ton poney,|il est mat.",
    "voix": """[mischievously] S'il mange ton poney, il est mat.
[fast] Tu as les Noirs. Ton poney saute tout près de son roi. Le pigeon le chasse avec un pion.
Toi, tu ne bouges pas. [whispers] Tu avances un pion juste à côté.
[amused] Il mange ton poney. Le plus gros bonbon du monde. Tu reprends.
[excited] Et là, une autoroute s'ouvre vers son roi. Ta dame fonce. Ton pion pousse encore.
Ta dame plonge à côté de son roi. [laughs] Mat.
[smug] Il a mangé ton poney. Toi, tu as mangé la partie.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
    "script": """[p e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4 h3 h5 hxg4 hxg4 Ne1 Qh4 f3 g3 d4 Qh2#] [s tag h2 3.0 MAT] S'il mange ton poney, il est mat.
[h] [p e4 e5 Nf3 Nc6 Bb5 Nf6 O-O] Tu as les Noirs. Ton poney saute [m Ng4 bizarre] tout près de son roi. Le pigeon le chasse [m h3] avec un pion.
Toi, tu ne bouges pas. [s bonbon g4 3.0] Tu avances [m h5 brillant] un pion juste à côté.
Il mange [m hxg4 gaffe] ton poney. [s tag g4 2.5 LE_PIGEON] Le plus gros bonbon du monde. Tu [m hxg4] reprends.
Et là, [m Ne1] une autoroute s'ouvre [f h8h2] vers son roi. Ta dame [m Qh4] fonce. Ton pion [m f3] pousse [m g3] encore.
Ta dame [m d4] plonge [m Qh2# mat] [z h2 1.45 2.6] [x impact] à côté de son roi. Mat.
Il a mangé ton poney. Toi, tu as mangé la partie.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
},
"pigeon_jour_2": {
    "cote": "noirs",
    "hook": "S'il mange ce bonbon,|il est mat.",
    "voix": """[mischievously] S'il mange ce bonbon, il est mat.
[fast] Tu as les Noirs. Tu laisses un pion tout seul au milieu. Un bonbon.
[amused] Le poney du pigeon le mange. Puis il en mange un deuxième et attaque ta dame et ta tour.
[mocking] Il se croit malin. Ta dame s'en fiche. Elle mange un pion. Elle en mange un deuxième. Échec.
Il cache son roi derrière son fou. [excited] Et là, ton poney saute. [laughs] Mat.
[smug] Il a mangé tes bonbons. Toi, tu as mangé la partie.
Tes pièges à toi, le prof les trouve. Analyse ta partie : lien en bio.""",
    "script": """[p e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5 Nxf7 Qxg2 Rf1 Qxe4+ Be2 Nf3#] [s tag f3 3.0 MAT] S'il mange ce bonbon, il est mat.
[h] [p e4 e5 Nf3 Nc6 Bc4] Tu as les Noirs. Tu laisses [m Nd4 bizarre] un pion tout seul au milieu. [s bonbon e5 2.5] Un bonbon.
Le poney du pigeon [m Nxe5 gaffe] le mange. [s tag e5 2.0 LE_PIGEON] [m Qg5] Puis il en mange [m Nxf7] un deuxième et attaque [f f7g5 f7h8] ta dame et ta tour.
Il se croit malin. Ta dame s'en fiche. Elle mange [m Qxg2] un pion. [m Rf1] Elle en mange [m Qxe4+] un deuxième. Échec.
Il cache son roi [m Be2] derrière son fou. Et là, ton poney [m Nf3# mat] [z f3e1 1.45 2.6] [x impact] saute. Mat.
Il a mangé tes bonbons. Toi, tu as mangé la partie.
Tes pièges à toi, le prof les trouve. Analyse ta partie : lien en bio.""",
},
"quiz_legal_2": {
    "cote": "blancs",
    "hook": "Ton pion devient poney|et fait mat : légal ?",
    "voix": """[mischievously] Ton pion devient poney et fait mat. Légal ou pas ?
Regarde. Son roi s'est caché dans un coin, entouré de ses bonbons, de son fou et de la Gourmande.
Ton pion arrive au bout. Tout le monde prend une dame. Pas toi. [whispers] Tu choisis… un poney.
[excited] Le poney saute : échec. Le roi ne peut aller nulle part, ses propres pièces le bloquent. [laughs] Mat.
Légal ou pas ? Réponds en un mot. … [excited] Légal ! Tu peux changer ton pion en n'importe quelle pièce, même en poney.
Et avec une dame, ici, ce n'était même pas échec. [smug] Tu aurais pris la dame ? Oui ou non ?""",
    "script": """[p fen:6bq/5Ppk/6pp/8/8/8/8/2K5_w_-_-_0_1] [s tag f7 3.0 TON_PION] Ton pion devient poney et fait mat. Légal ou pas ?
[h] Regarde. Son roi s'est caché [z h7 1.4 2.2] dans un coin, entouré de ses bonbons, [s bonbon g6 2.5] de son fou et de la Gourmande. [s couronne h8 2.5]
Ton pion arrive [f f7f8] au bout. Tout le monde prend une dame. Pas toi. Tu choisis… un poney.
[m f8=N# mat] [z h7f8 1.45 2.6] [x impact] Le poney saute : échec. Le roi ne peut aller nulle part, ses propres pièces le bloquent. Mat.
Légal ou pas ? Réponds en un mot. … [q 2 Légal_ou_pas_?] Légal ! Tu peux changer ton pion en n'importe quelle pièce, même en poney.
Et avec une dame, ici, ce n'était même pas échec. Tu aurais pris la dame ? Oui ou non ?""",
},
"analyse_celebre_1": {
    # Deep Fritz – Kramnik, Bonn, 27/11/2006, partie 2 : 34…Qe3?? 35.Qh7# (PGN : chessprogramming.org ; Stockfish : 0.00 avant, mat en 1 après)
    "cote": "blancs",
    "hook": "Tu vois le mat en un|qu'il n'a pas vu ?",
    "voix": """[curious] Tu vois le mat en un qu'il n'a pas vu ?
2006. Un champion du monde contre un ordinateur.
Sa dame part à l'attaque, loin de son roi.
[whispers] Et derrière son dos, la dame de l'ordinateur se glisse à côté de son roi. [excited] Mat. En un coup.
Passe la partie dans BlunderCheck : la gaffe sort en rouge, double point d'interrogation.
[amused] Même les champions font le pigeon. Tu l'avais vu ? Oui ou non ?""",
    "script": """[p d4 d5 c4 dxc4 e4 b5 a4 c6 Nc3 b4 Na2 Nf6 e5 Nd5 Bxc4 e6 Nf3 a5 Bg5 Qb6 Nc1 Ba6 Qe2 h6 Be3 Bxc4 Qxc4 Nd7 Nb3 Be7 Rc1 O-O O-O Rfc8 Qe2 c5 Nfd2 Qc6 Qh5 Qxa4 Nxc5 Nxc5 dxc5 Nxe3 fxe3 Bxc5 Qxf7+ Kh8 Qf3 Rf8 Qe4 Qd7 Nb3 Bb6 Rfd1 Qf7 Rf1 Qa7 Rxf8+ Rxf8 Nd4 a4 Nxe6 Bxe3+ Kh1 Bxc1 Nxf8] [s tag h8 3.0 ROI_NOIR] Tu vois le mat en un qu'il n'a pas vu ?
[h] 2006. Un champion du monde contre un ordinateur.
Sa dame [m Qe3 gaffe] part à l'attaque, loin de son roi.
Et derrière son dos, [f e4h7] la dame de l'ordinateur se glisse [m Qh7# mat] [z h7 1.5 2.6] [x impact] à côté de son roi. Mat. En un coup.
Passe la partie dans BlunderCheck : la gaffe sort en rouge, double point d'interrogation.
Même les champions font le pigeon. Tu l'avais vu ? Oui ou non ?""",
    "musique": 0.0,
},
})
QUESTIONS.update({
    "pigeon_jour_1": "A = oui · B = jamais.|Commente !",
    "pigeon_jour_2": "Analyse ta partie :|lien en bio",
    "quiz_legal_2": "Tu aurais pris la dame ?|Oui ou non ?",
    "analyse_celebre_1": "Analyse ta partie :|lien dans la bio",
})

# ---------- file du 23-24/10 (scénariste) : T1-fin (pigeon_jour #3 A, #4 B), T6-durée (quiz_legal #3 long/court, sans voix), pigeon_en #1-#2 ----------
# Coups vérifiés python-chess 1.11.2 + Stockfish 19 (WASM) par le producteur (24/10, 1 h) : 5 mats confirmés. Aucune case dite.
LEGAL_PIEGE = "e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5 Bxd1"          # + Bxf7+ Ke7 Nd5#
KIENINGER = "d4 Nf6 c4 e5 dxe5 Ng4 Bf4 Nc6 Nf3 Bb4+ Nbd2 Qe7 a3 Ngxe5 axb4"   # + Nd3#
EP_AVANT = "fen:1Q6/1N1pk3/8/4PQ2/8/8/8/K7_b_-_-_0_1"           # les Noirs jouent d5, puis exd6# (en passant)
EP_APRES = "fen:1Q6/1N2k3/8/3pPQ2/8/8/8/K7_w_-_d6_0_2"
PERSO.update({
"pigeon_jour_3": {
    "cote": "blancs",
    "hook": "S'il mange ta dame,|il est mat.",
    "voix": """[mischievously] S'il mange ta dame, il est mat.
Tu as les Blancs. Ton poney avale un pion. Le pigeon voit ta dame sans défense. Le plus gros bonbon du monde. Il la mange.
Ton fou croque un pion, échec. Son roi avance. Ton poney saute. Mat.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
    "script": """[p e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6 Nxe5 Bxd1] [s tag d1 3.0 LE_PIGEON] S'il mange ta dame, il est mat.
[h] [p e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6] Tu as les Blancs. Ton poney [m Nxe5 brillant] avale un pion. Le pigeon voit [f g4d1] ta dame sans défense. [s bonbon d1 2.5] Le plus gros bonbon du monde. Il la [m Bxd1 gaffe] mange.
Ton fou [m Bxf7+] croque un pion, échec. Son roi [m Ke7] avance. Ton poney [m Nd5# mat] [z d5e7 1.45 2.6] [x impact] saute. Mat.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
},
"pigeon_jour_4": {
    "cote": "noirs",
    "hook": "S'il mange ton fou,|il est mat.",
    "voix": """[mischievously] S'il mange ton fou, il est mat.
Tu as les Noirs. Tu offres un pion. Il le mange. Ton poney vise ce pion. Ton fou donne échec.
Son pion attaque ton fou. Laisse-le faire. Ton poney reprend. Il mange ton fou. Mat du poney.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
    "script": """[p d4 Nf6 c4 e5 dxe5 Ng4 Bf4 Nc6 Nf3 Bb4+ Nbd2 Qe7 a3 Ngxe5 axb4] [s tag b4 3.0 LE_PIGEON] S'il mange ton fou, il est mat.
[h] [p d4 Nf6 c4] Tu as les Noirs. Tu offres [m e5 bizarre] un pion. Il le [m dxe5] mange. Ton poney [m Ng4] vise [m Bf4] ce [m Nc6] pion. [m Nf3] Ton fou donne [m Bb4+] échec.
[m Nbd2] Son [m Qe7] pion [m a3] attaque ton fou. Laisse-le faire. [s bonbon b4 2.5] Ton poney [m Ngxe5 brillant] reprend. Il [m axb4 gaffe] mange ton fou. [s tag b4 2.0 LE_PIGEON] Mat [m Nd3# mat] [z d3e1 1.45 2.6] [x impact] du poney.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
},
"quiz_legal_3_long": {   # SANS VOIX (commande "muet") : sous-titres en phrases + musique
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Ton pion mange le vide|et fait mat. Légal ?",
    "voix": """Ton pion mange le vide et fait mat. Légal ?
Le pigeon pousse son pion de deux cases. Tes deux dames et ton poney attendent.
Ton pion mange… un pion qui n'est plus là. Légal ou pas ?
Une dame peut mater ? Oui. Mais ce n'est pas la question. Ton poney ? Il ne fait rien. La question, c'est ton pion.
Mat. LÉGAL ! Juste après un saut de deux cases, ton pion peut le manger au passage. Son nom : la prise en passant.
Et si tu joues autre chose d'abord ? Ton roi bouge. Le pion est toujours là. Trop tard. Une seule chance.
Tu le savais ? Oui ou non ?""",
    "script": """[p """ + EP_APRES.replace(" ", "_") + """] [f e5d6] [s tag d5 3.0 LE_PIGEON] Ton pion mange le vide et fait mat. Légal ?
[h] [p """ + EP_AVANT + """] Le pigeon pousse [m d5 bizarre] son pion de deux cases. [s tag d5 2.5 LE_PIGEON] Tes deux dames et ton poney attendent. [z e5 1.3 2.5]
Ton pion mange… un pion qui n'est plus là. Légal ou pas ? [q 3 Légal_ou_pas_?]
Une dame peut [f b8d8] mater ? Oui. Mais ce n'est pas la question. Ton poney ? [f b7d8] Il ne fait rien. La question, c'est [f e5d6] ton pion.
[m exd6# mat] [z d6e7 1.45 2.6] [x impact] Mat. LÉGAL ! Juste après un saut de deux cases, ton pion peut le manger au passage. Son nom : la prise en passant.
[p """ + EP_APRES + """] Et si tu joues autre chose d'abord ? Ton roi [m Ka2] bouge. Le pion est toujours là. [s tag d5 2.5 TROP_TARD] Trop tard. Une seule chance.
Tu le savais ? Oui ou non ?""",
},
"quiz_legal_3_court": {  # SANS VOIX : même position, sans rembobinage, sans fausses pistes, sans rebondissement final
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Ton pion mange le vide|et fait mat. Légal ?",
    "voix": """Ton pion mange le vide et fait mat. Légal ?
Le pigeon vient de pousser son pion de deux cases.
Ton pion mange au passage. Légal ou pas ?
Mat. Légal !
Tu le savais ? Oui ou non ?""",
    "script": """[p """ + EP_APRES + """] [f e5d6] [s tag d5 3.0 LE_PIGEON] Ton pion mange le vide et fait mat. Légal ?
[h] Le pigeon vient de pousser son pion de deux cases. [z d5 1.3 2.0]
Ton pion mange [f e5d6] au passage. Légal ou pas ? [q 3 Légal_ou_pas_?]
[m exd6# mat] [z d6e7 1.45 2.6] [x impact] Mat. Légal !
Tu le savais ? Oui ou non ?""",
},
"pigeon_en_1": {
    "cote": "noirs",
    "hook": "If he eats your candy,|he's mated.",
    "voix": """[mischievously] If he eats your candy, he's mated.
You're Black. You leave a pawn alone. His pony eats it, then another, hitting your queen and your rook.
Your queen eats two pawns, check. He hides behind his bishop. Your pony jumps. [laughs] Mate.
Would you fall for it? Yes or no?""",
    "script": """[p e4 e5 Nf3 Nc6 Bc4 Nd4 Nxe5 Qg5 Nxf7 Qxg2 Rf1 Qxe4+ Be2 Nf3#] [s tag f3 3.0 MATE] If he eats your candy, he's mated.
[h] [p e4 e5 Nf3 Nc6 Bc4] You're Black. You leave [m Nd4 bizarre] a pawn alone. [s bonbon e5 2.5] His pony [m Nxe5 gaffe] eats it, [s tag e5 2.0 PIGEON] [m Qg5] then [m Nxf7] another, hitting [f f7g5 f7h8] your queen and your rook.
Your queen [m Qxg2] eats two [m Rf1] pawns, [m Qxe4+] check. He hides [m Be2] behind his bishop. Your pony [m Nf3# mat] [z f3e1 1.45 2.6] [x impact] jumps. Mate.
Would you fall for it? Yes or no?""",
},
"pigeon_en_2": {
    "cote": "noirs",
    "hook": "If he eats your pony,|he's mated.",
    "voix": """[mischievously] If he eats your pony, he's mated.
You're Black. You park your pony next to his king. His pigeon pawn chases it. You push a pawn.
He eats your pony: the biggest candy ever. You take back. A highway opens. Your queen dives. [laughs] Mate.
Would you fall for it? Yes or no?""",
    "script": """[p e4 e5 Nf3 Nc6 Bb5 Nf6 O-O Ng4 h3 h5 hxg4 hxg4 Ne1 Qh4 f3 g3 d4 Qh2#] [s tag h2 3.0 MATE] If he eats your pony, he's mated.
[h] [p e4 e5 Nf3 Nc6 Bb5 Nf6 O-O] You're Black. You park [m Ng4 bizarre] your pony next to his king. His pigeon pawn [m h3] chases it. You push [m h5 brillant] a pawn.
He eats [m hxg4 gaffe] your pony: [s tag g4 2.5 PIGEON] the biggest candy ever. You take [m hxg4] back. A highway [m Ne1] opens. [f h8h2] Your queen [m Qh4] dives. [m f3] [m g3] [m d4] [m Qh2# mat] [z h2 1.45 2.6] [x impact] Mate.
Would you fall for it? Yes or no?""",
},
})
QUESTIONS.update({
    "pigeon_jour_3": "A = oui · B = jamais.|Commente !",
    "pigeon_jour_4": "Suis le compte|pour la suite",
    "quiz_legal_3_long": "Tu le savais ?|Oui ou non ?",
    "quiz_legal_3_court": "Tu le savais ?|Oui ou non ?",
    "pigeon_en_1": "Would you fall for it?|Yes or no?",
    "pigeon_en_2": "Would you fall for it?|Yes or no?",
})

# ---------- file du 24-25/10 (scénariste) : T1-fin (pigeon_jour #5 A Caro-Kann, #6 B Hollandais), T6-durée paire 2 (Opéra long/court, sans voix), T7-langue (pigeon_en #3-#4) ----------
# Producteur (25/10, 1 h) : coups vérifiés python-chess + Stockfish 19 (WASM) : 3 mats confirmés (Nd6#, Qh5#, Rd8#) ; gaffes Ngf6 et gxh4 = mat en 1.
# 1re phrase réécrite pour s'adresser à « tu » (règle du producteur) ; « veut la bloquer » retiré (inexact : Ngf6 ne bloque pas la dame).
CARO_PIEGE = "e4 c6 d4 d5 Nc3 dxe4 Nxe4 Nd7 Qe2 Ngf6"          # + Nd6#
DUTCH_PIEGE = "d4 f5 Bg5 h6 Bh4 g5 e3"                          # + gxh4 Qh5#
OPERA_FIN = OPERA + " Nxb5 cxb5 Bxb5+ Nbd7 O-O-O Rd8 Rxd7 Rxd7 Rd1 Qe6 Bxd7+ Nxd7 Qb8+ Nxb8 Rd8#"
PERSO.update({
"pigeon_jour_5": {
    "cote": "blancs",
    "hook": "S'il sort ce poney,|tu le mates.",
    "voix": """[mischievously] S'il sort ce poney, tu le mates.
Tu as les Blancs. Il mange un pion, tu le reprends. Ta dame vise son roi. Le pigeon sort son autre poney. Erreur.
Ton poney saute devant son roi. [laughs] Mat étouffé.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
    "script": """[p """ + CARO_PIEGE + """] [s tag f6 3.0 LE_PIGEON] S'il sort ce poney, tu le mates.
[h] [p e4 c6 d4 d5 Nc3] Tu as les Blancs. Il mange [m dxe4] un pion, tu le [m Nxe4] reprends. [m Nd7] Ta dame [m Qe2] [f e2e8] vise son roi. Le pigeon sort son autre [m Ngf6 gaffe] poney. [s tag f6 2.0 LE_PIGEON] Erreur.
Ton poney [m Nd6# mat] [z d6e8 1.45 2.6] [x impact] saute devant son roi. Mat étouffé.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
},
"pigeon_jour_6": {
    "cote": "blancs",
    "hook": "S'il mange ton fou,|tu le mates en 5 coups.",
    "voix": """[mischievously] S'il mange ton fou, tu le mates en cinq coups.
Tu as les Blancs. Ton fou attaque. Le pigeon le chasse avec deux pions. Tu libères le chemin de ta dame. Il mange ton fou, le bonbon. Ta dame bondit. [laughs] Mat.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
    "script": """[p """ + DUTCH_PIEGE + """] [s tag h4 3.0 LE_BONBON] S'il mange ton fou, tu le mates en cinq coups.
[h] [p d4 f5] Tu as les Blancs. Ton fou [m Bg5] attaque. Le pigeon le chasse [m h6] avec [m Bh4] deux [m g5] pions. Tu libères [m e3 brillant] le chemin [f d1h5] de ta dame. Il mange ton fou, [m gxh4 gaffe] [s tag h4 2.0 LE_PIGEON] le bonbon. Ta dame [m Qh5# mat] [z h5e8 1.45 2.6] [x impact] bondit. Mat.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
},
"analyse_celebre_2_long": {   # SANS VOIX (commande "muet") : sous-titres en phrases + musique ; vraie partie de 1858, aucun nom de joueur
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Tu joues pendant l'opéra ?|Mat en 17 coups.",
    "voix": """Tu joues pendant l'opéra ? Mat en 17 coups.
Paris, 1858. Tu as les Blancs. Le pigeon a deux conseillers.
Tes pièces sortent vite. Ta dame gagne du temps.
Ta dame attaque deux choses d'un coup.
Il se défend. Puis il rate un détail : il pousse un pion.
Tu donnes ton poney. Le bonbon. Il le mange.
Ton fou donne échec. Son poney se met en travers.
Tu roques loin. Et tu donnes une tour.
Il la mange. Sa dame se range.
Ton fou donne échec. Il le mange.
Puis… ta dame. Le plus gros bonbon du monde.
Il la mange. Trois… deux… un…
Ta tour. Mat.
Tu l'avais vu ? Oui ou non ?""",
    "script": """[p """ + OPERA_FIN + """] [s tag d8 3.0 MAT] Tu joues pendant l'opéra ? Mat en 17 coups.
[h] [p] Paris, 1858. Tu as les Blancs. Le pigeon a deux conseillers.
Tes [m e4] pièces [m e5] sortent [m Nf3] vite. [m d6] Ta [m d4] dame [m Bg4] gagne [m dxe5] du [m Bxf3] temps.
[m Qxf3] Ta [m dxe5] dame [m Bc4] attaque [m Nf6] deux [m Qb3] [f b3b7 b3f7] choses d'un coup.
Il se [m Qe7] défend. Puis [m Nc3] il rate [m c6] un [m Bg5] détail : il pousse [m b5 erreur] un pion.
Tu donnes [m Nxb5 brillant] ton poney. [s bonbon b5 2.5] Le bonbon. Il le [m cxb5] mange.
Ton fou donne [m Bxb5+] échec. Son poney se met [m Nbd7] en travers.
Tu roques [m O-O-O] loin. [m Rd8] Et tu donnes [m Rxd7 brillant] une tour.
Il la [m Rxd7] mange. [m Rd1] Sa dame [m Qe6] se range.
Ton fou donne [m Bxd7+] échec. Il le [m Nxd7] mange.
Puis… [m Qb8+ brillant] ta dame. [s bonbon b8 2.5] Le plus gros bonbon du monde.
Il la [m Nxb8 gaffe] mange. Trois… deux… un…
Ta tour. [m Rd8# mat] [z d8e8 1.45 2.6] [x impact] Mat.
Tu l'avais vu ? Oui ou non ?""",
},
"analyse_celebre_2_court": {  # SANS VOIX : même partie, sans explication ni rebondissement intermédiaire
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Tu joues pendant l'opéra ?|Mat en 17 coups.",
    "voix": """Tu joues pendant l'opéra ? Mat en 17 coups.
Tu as les Blancs. Tu donnes un poney.
Puis une tour. Il mange tout.
Puis ta dame. Le plus gros bonbon.
Mat.
Tu l'avais vu ? Oui ou non ?""",
    "script": """[p """ + OPERA_FIN + """] [s tag d8 3.0 MAT] Tu joues pendant l'opéra ? Mat en 17 coups.
[h] [p """ + OPERA + """] Tu as les Blancs. Tu donnes [m Nxb5 brillant] un [m cxb5] poney.
[m Bxb5+] Puis [m Nbd7] une [m O-O-O] tour. [m Rd8] Il [m Rxd7 brillant] mange [m Rxd7] tout. [m Rd1] [m Qe6]
[m Bxd7+] Puis [m Nxd7] ta [m Qb8+ brillant] dame. Le plus [m Nxb8 gaffe] gros bonbon.
[m Rd8# mat] [z d8e8 1.45 2.6] [x impact] Mat.
Tu l'avais vu ? Oui ou non ?""",
},
"pigeon_en_3": {
    "cote": "blancs",
    "hook": "If he plays this pony,|you mate him.",
    "voix": """[mischievously] If he plays this pony, you mate him.
You're White. He eats a pawn, you take it back. Your queen eyes his king. The pigeon brings out his other pony. Big mistake.
Your pony jumps in front of his king. [laughs] Smothered mate.
Would you fall for it? Comment A: yes, or B: never.""",
    "script": """[p """ + CARO_PIEGE + """] [s tag f6 3.0 PIGEON] If he plays this pony, you mate him.
[h] [p e4 c6 d4 d5 Nc3] You're White. He eats [m dxe4] a pawn, you take it [m Nxe4] back. [m Nd7] Your queen [m Qe2] [f e2e8] eyes his king. The pigeon brings out his other [m Ngf6 gaffe] pony. [s tag f6 2.0 PIGEON] Big mistake.
Your pony [m Nd6# mat] [z d6e8 1.45 2.6] [x impact] jumps in front of his king. Smothered mate.
Would you fall for it? Comment A: yes, or B: never.""",
},
"pigeon_en_4": {
    "cote": "blancs",
    "hook": "If he eats your bishop,|you mate him in five.",
    "voix": """[mischievously] If he eats your bishop, you mate him in five.
You're White. Your bishop attacks. The pigeon chases it with two pawns. You open the road for your queen. He eats your bishop, the candy. Your queen leaps across the board. [laughs] Mate.
Would you fall for it? Follow for the next trap.""",
    "script": """[p """ + DUTCH_PIEGE + """] [s tag h4 3.0 CANDY] If he eats your bishop, you mate him in five.
[h] [p d4 f5] You're White. Your bishop [m Bg5] attacks. The pigeon chases it [m h6] with [m Bh4] two [m g5] pawns. You open [m e3 brillant] the road [f d1h5] for your queen. He eats your bishop, [m gxh4 gaffe] [s tag h4 2.0 PIGEON] the candy. Your queen [m Qh5# mat] [z h5e8 1.45 2.6] [x impact] leaps across the board. Mate.
Would you fall for it? Follow for the next trap.""",
},
})
QUESTIONS.update({
    "pigeon_jour_5": "A = oui · B = jamais.|Commente !",
    "pigeon_jour_6": "Suis le compte|pour la suite",
    "analyse_celebre_2_long": "Tu l'avais vu ?|Oui ou non ?",
    "analyse_celebre_2_court": "Tu l'avais vu ?|Oui ou non ?",
    "pigeon_en_3": "A = yes · B = never.|Comment!",
    "pigeon_en_4": "Follow for|the next trap",
})

# ---------- file du 25-26/10 (scénariste) : T1-fin (pigeon_jour #7 A Philidor, #8 B Boden), T6-durée paire 3 (quiz « tour clouée » long/court, sans voix), T7-langue (pigeon_en #5-#6) ----------
# Producteur (26/10, 1 h) : coups vérifiés python-chess + Stockfish 19 (WASM) : 4...Be7 = +2,6 ; 7...gxh6 = mat en 1 (8.Qxf7#) ; 14.Bxd5 = mat en 2 (Qxc3+ bxc3 Ba3#) ; quiz : Rxe8# (6 coups de tour légaux).
# Hook #8 « mat en trois » remplacé par « il est mat » (après 13...d5 le mat n'est pas forcé : seul 14.Bxd5 le permet) ; même phrase en EN.
PHILIDOR_PIEGE = "e4 e5 Nf3 d6 d4 Nd7 Bc4 Be7 dxe5 dxe5 Qd5"       # + Nh6 Bxh6 gxh6 Qxf7#
CLOUEE = "fen:4r1k1/5ppp/8/8/8/8/4R3/4K3_w_-_-_0_1"                 # + Rxe8#
PERSO.update({
"pigeon_jour_7": {
    "cote": "blancs",
    "hook": "S'il sort ce fou,|ta dame menace le mat.",
    "voix": """[mischievously] S'il sort ce fou, ta dame menace le mat.
Tu as les Blancs. Le pigeon sort son fou. Tu échanges les pions, ta dame fonce au centre. Elle vise le point faible de son roi. Il défend avec un poney. Tu le manges. S'il reprend, [laughs] c'est mat.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
    "script": """[p """ + PHILIDOR_PIEGE + """] [f d5f7 c4f7] [s tag f7 3.0 MENACE] S'il sort ce fou, ta dame menace le mat.
[h] [p e4 e5 Nf3 d6 d4 Nd7 Bc4] Tu as les Blancs. Le pigeon sort [m Be7 gaffe] son fou. [s tag e7 2.0 LE_PIGEON] Tu échanges [m dxe5] les [m dxe5] pions, ta dame [m Qd5 brillant] fonce au centre. Elle vise [f d5f7 c4f7] le point faible de son roi. Il défend avec [m Nh6] un poney. Tu le [m Bxh6] manges. S'il [m gxh6 gaffe] reprend, c'est [m Qxf7# mat] [z f7e8 1.45 2.6] [x impact] mat.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
},
"pigeon_jour_8": {
    "cote": "noirs",
    "hook": "Donne ta dame au pigeon :|il est mat.",
    "voix": """[mischievously] Donne ta dame au pigeon : il est mat.
Tu as les Noirs. Le pigeon fait le grand roque. Tu avances un pion, il le mange. Tu offres ta dame, le plus gros bonbon du monde. Il la mange. Tes deux fous se croisent. [laughs] Mat.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
    "script": """[p """ + BODEN + """ O-O-O d5 Bxd5 Qxc3+] [s bonbon c3 3.0] Donne ta dame au pigeon : il est mat.
[h] [p """ + BODEN + """] Tu as les Noirs. Le pigeon fait [m O-O-O] le grand roque. Tu avances [m d5 brillant] un pion, il le [m Bxd5 gaffe] mange. [s tag d5 2.0 LE_PIGEON] Tu offres [m Qxc3+ brillant] ta dame, [s bonbon c3 2.5] le plus gros bonbon du monde. Il la [m bxc3 gaffe] mange. Tes deux fous [f f5b1 f8a3] se croisent. [m Ba3# mat] [z a3c1 1.45 2.6] [x impact] Mat.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
},
"quiz_legal_4_long": {   # SANS VOIX (commande "muet") : sous-titres en phrases + musique
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Ta tour est clouée,|mais elle fait mat. Légal ?",
    "voix": """Ta tour est clouée, mais elle fait mat. Légal ?
Tu as les Blancs. Le pigeon cloue ta tour sur ton roi.
Une tour clouée ne peut pas sauter de côté.
Vers la gauche ? Illégal. Vers la droite ? Illégal.
Mais sur la colonne, elle a le droit.
Six coups légaux. Un seul est le bon.
Un de ces coups mange la tour du pigeon. Légal ou pas ?
Son roi est enfermé par ses propres pions.
Tour prend tour. Mat. LÉGAL !
Tu le savais ? Oui ou non ?""",
    "script": """[p """ + CLOUEE + """] [f e2e8] [s tag e8 3.0 LE_PIGEON] Ta tour est clouée, mais elle fait mat. Légal ?
[h] Tu as les Blancs. Le pigeon [f e8e1] cloue ta tour sur ton roi. [s tag e8 2.5 LE_PIGEON]
Une tour clouée ne peut pas sauter de côté. [z e2 1.3 2.0]
Vers la gauche ? [f e2a2] [s tag a2 2.0 ILLEGAL] Illégal. Vers la droite ? [f e2h2] [s tag h2 2.0 ILLEGAL] Illégal.
Mais sur la colonne, [f e2e7] elle a le droit.
Six coups légaux. [s tag e5 2.5 6_COUPS] Un seul est le bon.
Un de ces coups [f e2e8] mange la tour du pigeon. Légal ou pas ? [q 3 Légal_ou_pas_?]
Son roi est enfermé [z g7 1.3 2.0] par ses propres pions.
Tour prend tour. [m Rxe8# mat] [z e8g8 1.45 2.6] [x impact] Mat. LÉGAL !
Tu le savais ? Oui ou non ?""",
},
"quiz_legal_4_court": {  # SANS VOIX : même position, sans essais illégaux ni compteur
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Ta tour est clouée,|mais elle fait mat. Légal ?",
    "voix": """Ta tour est clouée, mais elle fait mat. Légal ?
Ton roi est derrière ta tour. Le pigeon la cloue.
Elle ne peut pas sortir de la colonne… mais elle peut la suivre. Légal ou pas ?
Tour prend tour. Mat. Légal !
Tu le savais ? Oui ou non ?""",
    "script": """[p """ + CLOUEE + """] [f e2e8] [s tag e8 3.0 LE_PIGEON] Ta tour est clouée, mais elle fait mat. Légal ?
[h] Ton roi est derrière ta tour. Le pigeon [f e8e1] la cloue. [z e2 1.3 2.0]
Elle ne peut pas sortir de la colonne… mais elle peut [f e2e8] la suivre. Légal ou pas ? [q 3 Légal_ou_pas_?]
Tour prend tour. [m Rxe8# mat] [z e8g8 1.45 2.6] [x impact] Mat. Légal !
Tu le savais ? Oui ou non ?""",
},
"pigeon_en_5": {
    "cote": "blancs",
    "hook": "If he plays this bishop,|your queen threatens mate.",
    "voix": """[mischievously] If he plays this bishop, your queen threatens mate.
You're White. You trade pawns and your queen jumps to the center, eyeing his weak spot. He defends with a pony. You take it. If he takes back, [laughs] it's mate.
Would you fall for it? Comment A: yes, or B: never.""",
    "script": """[p """ + PHILIDOR_PIEGE + """] [f d5f7 c4f7] [s tag f7 3.0 THREAT] If he plays this bishop, your queen threatens mate.
[h] [p e4 e5 Nf3 d6 d4 Nd7 Bc4] You're [m Be7 gaffe] White. [s tag e7 2.0 PIGEON] You trade [m dxe5] pawns [m dxe5] and your queen [m Qd5 brillant] jumps to the center, eyeing [f d5f7 c4f7] his weak spot. He defends with [m Nh6] a pony. You [m Bxh6] take it. If he [m gxh6 gaffe] takes back, it's [m Qxf7# mat] [z f7e8 1.45 2.6] [x impact] mate.
Would you fall for it? Comment A: yes, or B: never.""",
},
"pigeon_en_6": {
    "cote": "noirs",
    "hook": "Give your queen to the pigeon:|he's mated.",
    "voix": """[mischievously] Give your queen to the pigeon: he's mated.
You're Black. The pigeon castles long. You push a pawn, he eats it. You offer your queen, the biggest candy in the world. He eats it. Your two bishops cross. [laughs] Mate.
Would you fall for it? Follow for the next trap.""",
    "script": """[p """ + BODEN + """ O-O-O d5 Bxd5 Qxc3+] [s bonbon c3 3.0] Give your queen to the pigeon: he's mated.
[h] [p """ + BODEN + """] You're Black. The pigeon castles [m O-O-O] long. You push [m d5 brillant] a pawn, he [m Bxd5 gaffe] eats it. [s tag d5 2.0 PIGEON] You offer [m Qxc3+ brillant] your queen, [s bonbon c3 2.5] the biggest candy in the world. He [m bxc3 gaffe] eats it. Your two bishops [f f5b1 f8a3] cross. [m Ba3# mat] [z a3c1 1.45 2.6] [x impact] Mate.
Would you fall for it? Follow for the next trap.""",
},
})
QUESTIONS.update({
    "pigeon_jour_7": "A = oui · B = jamais.|Commente !",
    "pigeon_jour_8": "Suis le compte|pour la suite",
    "quiz_legal_4_long": "Tu le savais ?|Oui ou non ?",
    "quiz_legal_4_court": "Tu le savais ?|Oui ou non ?",
    "pigeon_en_5": "A = yes · B = never.|Comment!",
    "pigeon_en_6": "Follow for|the next trap",
})

# ---------- file du 26-27/10 (scénariste) : 2 FR + 4 EN. T1-fin (Owen = B, Traxler = A, seed 2710262233), T7-5/T7-6, T6-4 EN (ANALYSE « Game of the Century », sans voix) ----------
# Producteur (27/10, 1 h) : python-chess + Stockfish 19 (WASM) : Owen 3...f5 = +3,5, 6...Nf6 = mat en 2, 7...Nxh5 8.Bg6# ;
# Traxler 7.Kg1 = 0,0 puis 8.Nxh8 = mat en 1 (Qf2#) ; partie de 1956 : 41 coups légaux, 41...Rc2# mat, 17...Be6 = -2,9, 18.Bxb6 = -7,1.
OWEN_PIEGE = "e4 b6 d4 Bb7 Bd3 f5 exf5 Bxg2 Qh5+ g6 fxg6 Nf6 gxh7 Nxh5"        # + Bg6#
TRAXLER_PIEGE = "e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 Bc5 Nxf7 Bxf2+ Kxf2 Nxe4+ Kg1 Qh4"  # + Nxh8 Qf2#
GOTC = ("Nf3 Nf6 c4 g6 Nc3 Bg7 d4 O-O Bf4 d5 Qb3 dxc4 Qxc4 c6 e4 Nbd7 Rd1 Nb6 Qc5 Bg4 Bg5 Na4 Qa3 Nxc3 bxc3 Nxe4 "
        "Bxe7 Qb6 Bc4 Nxc3 Bc5 Rfe8+ Kf1 Be6 Bxb6 Bxc4+ Kg1 Ne2+ Kf1 Nxd4+ Kg1 Ne2+ Kf1 Nc3+ Kg1 axb6 Qb4 Ra4 Qxb6 Nxd1 "
        "h3 Rxa2 Kh2 Nxf2 Re1 Rxe1 Qd8+ Bf8 Nxe1 Bd5 Nf3 Ne4 Qb8 b5 h4 h5 Ne5 Kg7 Kg1 Bc5+ Kf1 Ng3+ Ke1 Bb4+ Kd1 Bb3+ "
        "Kc1 Ne2+ Kb1 Nc3+ Kc1 Rc2#")
_G = GOTC.split()
GOTC_12 = " ".join(_G[:23])   # jusqu'à 12.Qa3
GOTC_17 = " ".join(_G[:34])   # jusqu'à 17...Be6 (image 1)
GOTC_35 = " ".join(_G[:69])   # jusqu'à 35.Kg1
GOTC_41 = " ".join(_G[:81])   # jusqu'à 41.Kc1
PERSO.update({
"pigeon_en_7": {
    "cote": "blancs",
    "hook": "Lose your queen,|then mate with a bishop.",
    "voix": """[mischievously] Lose your queen, then mate with a bishop.
You're White. The pigeon eats a candy on your side. Your queen jumps out with check. You push pawns, he must block. He eats your queen with a pony. Your bishop slides in. [laughs] Mate.
Would you fall for it? Follow for the next trap.""",
    "script": """[p """ + OWEN_PIEGE + """] [f d3g6] [s tag g6 3.0 MATE] Lose your queen, then mate with a bishop.
[h] [p e4 b6 d4 Bb7 Bd3 f5] You're [m exf5] White. The pigeon eats [m Bxg2] a candy [s bonbon g2 2.0] on your side. Your queen [m Qh5+ brillant] jumps out with check. [m g6] You push [m fxg6] pawns, he must [m Nf6 gaffe] block. [m gxh7 brillant] He eats your queen [m Nxh5] [s tag h5 2.0 PIGEON] with a pony. Your bishop [m Bg6# mat] [z g6e8 1.45 2.6] [x impact] slides in. Mate.
Would you fall for it? Follow for the next trap.""",
},
"pigeon_jour_9": {
    "cote": "blancs",
    "hook": "Perds ta dame,|mate avec ton fou.",
    "voix": """[mischievously] Perds ta dame, mate avec ton fou.
Tu as les Blancs. Le pigeon mange un bonbon chez toi. Ta dame sort avec échec. Tu pousses tes pions, il doit parer. Il mange ta dame avec un poney. Ton fou glisse. [laughs] Mat.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
    "script": """[p """ + OWEN_PIEGE + """] [f d3g6] [s tag g6 3.0 MAT] Perds ta dame, mate avec ton fou.
[h] [p e4 b6 d4 Bb7 Bd3 f5] Tu as [m exf5] les Blancs. Le pigeon mange [m Bxg2] un bonbon [s bonbon g2 2.0] chez toi. Ta dame [m Qh5+ brillant] sort avec échec. [m g6] Tu pousses [m fxg6] tes pions, il doit [m Nf6 gaffe] parer. [m gxh7 brillant] Il mange ta dame [m Nxh5] [s tag h5 2.0 LE_PIGEON] avec un poney. Ton fou [m Bg6# mat] [z g6e8 1.45 2.6] [x impact] glisse. Mat.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
},
"pigeon_en_8": {
    "cote": "noirs",
    "hook": "He eats your rook,|and you mate him.",
    "voix": """[mischievously] He eats your rook, and you mate him.
You're Black. The pigeon grabs a candy. You give him your bishop, he eats it. Your pony strikes with check. Your queen leaps out. He eats your rook. [laughs] Mate.
Would you fall for it? Comment A: yes, or B: never.""",
    "script": """[p """ + TRAXLER_PIEGE + """] [f h4f2] [s tag f2 3.0 MATE] He eats your rook, and you mate him.
[h] [p e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 Bc5] You're Black. The pigeon grabs [m Nxf7] a candy. [s bonbon f7 2.0] You give him [m Bxf2+ brillant] your bishop, he [m Kxf2] eats it. Your pony [m Nxe4+] strikes with check. [m Kg1] Your queen [m Qh4 brillant] leaps out. He eats [m Nxh8 gaffe] [s tag h8 2.0 PIGEON] your rook. [m Qf2# mat] [z f2g1 1.45 2.6] [x impact] Mate.
Would you fall for it? Comment A: yes, or B: never.""",
},
"pigeon_jour_10": {
    "cote": "noirs",
    "hook": "Il mange ta tour,|et tu lui mets mat.",
    "voix": """[mischievously] Il mange ta tour, et tu lui mets mat.
Tu as les Noirs. Le pigeon prend un bonbon. Tu lui offres ton fou, il le mange. Ton poney attaque avec échec. Ta dame sort. Il mange ta tour. [laughs] Mat.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
    "script": """[p """ + TRAXLER_PIEGE + """] [f h4f2] [s tag f2 3.0 MAT] Il mange ta tour, et tu lui mets mat.
[h] [p e4 e5 Nf3 Nc6 Bc4 Nf6 Ng5 Bc5] Tu as les Noirs. Le pigeon prend [m Nxf7] un bonbon. [s bonbon f7 2.0] Tu lui offres [m Bxf2+ brillant] ton fou, il le [m Kxf2] mange. Ton poney [m Nxe4+] attaque avec échec. [m Kg1] Ta dame [m Qh4 brillant] sort. Il mange [m Nxh8 gaffe] [s tag h8 2.0 LE_PIGEON] ta tour. [m Qf2# mat] [z f2g1 1.45 2.6] [x impact] Mat.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
},
"analyse_celebre_3_court": {  # SANS VOIX (commande "muet") ; vraie partie de 1956, aucun nom de joueur ; T6-4 variante B
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "A 13-year-old gives|his queen away. And wins.",
    "voix": """A 13-year-old gives his queen away. And wins.
White takes his queen. He lets it go.
Check! And check. And check. His pony will not stop.
Queen gone? Black now has more material.
16 moves later… MATE.
Would you have seen it? Yes or no?""",
    "script": """[p """ + GOTC_17 + """] [s tag b6 3.0 QUEEN] A 13-year-old gives his queen away. And wins.
[h] [p """ + GOTC_17 + """] White takes [m Bxb6] his queen. [s tag b6 2.0 GONE] He lets it go.
[m Bxc4+ brillant] Check! [m Kg1] And [m Ne2+] check. [m Kf1] And [m Nxd4+] check. [m Kg1] His [m Ne2+] pony [m Kf1] will [m Nc3+] not [m Kg1] stop.
Queen gone? [m axb6] Black [m Qb4] now [m Ra4] has [m Qxb6] more [m Nxd1 brillant] material.
[p """ + GOTC_41 + """] 16 moves later… [m Rc2# mat] [z c2c1 1.45 2.6] [x impact] MATE.
Would you have seen it? Yes or no?""",
},
"analyse_celebre_3_long": {   # SANS VOIX (commande "muet") ; même partie ; T6-4 variante A (61-75 s)
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "A 13-year-old gives|his queen away. And wins.",
    "voix": """A 13-year-old gives his queen away. And wins.
White has just won a pawn. He is a grown-up. Black is 13.
Black's queen is hanging. He ignores it.
White's bishop takes the queen. Then… check.
Again: check. Again: check. Again: check. And check.
His pony hits the rook. The queen is gone, but Black has more material.
White still has the queen. But no way out.
His king runs. And runs. Left. Left. Left. Trapped.
MATE.
Would you have seen it? Yes or no?""",
    "script": """[p """ + GOTC_17 + """] [s tag b6 3.0 QUEEN] A 13-year-old gives his queen away. And wins.
[h] [p """ + GOTC_12 + """] [m Nxc3] White [m bxc3] has [m Nxe4] just [m Bxe7] won a pawn. He [m Qb6] is [m Bc4] a [m Nxc3] grown-up. [m Bc5] Black [m Rfe8+] is [m Kf1] 13. [m Be6]
Black's queen [z b6 1.3 2.0] [s tag b6 2.5 HANGING] is hanging. He ignores it.
White's bishop [m Bxb6] takes the queen. Then… [m Bxc4+ brillant] check.
[m Kg1] Again: [m Ne2+] check. [m Kf1] Again: [m Nxd4+] check. [m Kg1] Again: [m Ne2+] check. [m Kf1] And [m Nc3+] check. [m Kg1]
[m axb6] His pony [m Qb4] hits [m Ra4] the [m Qxb6] rook. [m Nxd1 brillant] The queen is gone, but Black has more material.
[m h3] White [m Rxa2] still [m Kh2] has [m Nxf2] the [m Re1] queen. [m Rxe1] But [m Qd8+] no [m Bf8] way [m Nxe1] out.
[p """ + GOTC_35 + """] His [m Bc5+] king [m Kf1] runs. [m Ng3+] And [m Ke1] runs. [m Bb4+] Left. [m Kd1] [m Bb3+] Left. [m Kc1] [m Ne2+] Left. [m Kb1] [m Nc3+] Trapped. [m Kc1]
[m Rc2# mat] [z c2c1 1.45 2.6] [x impact] MATE.
Would you have seen it? Yes or no?""",
},
})
QUESTIONS.update({
    "pigeon_en_7": "Follow for|the next trap",
    "pigeon_jour_9": "Suis le compte|pour la suite",
    "pigeon_en_8": "A = yes · B = never.|Comment!",
    "pigeon_jour_10": "A = oui · B = jamais.|Commente !",
    "analyse_celebre_3_court": "Would you have|seen it? Yes or no?",
    "analyse_celebre_3_long": "Would you have|seen it? Yes or no?",
})

# ---------- file du 27-28/10 (scénariste) : 2 FR + 4 EN. T1-fin (Vienne = A, Italienne = B, seed 2810262233), T7-7/T7-8, T6-5 EN (quiz « prise en passant clouée », avec voix) ----------
# Producteur (28/10, 1 h) : python-chess + Stockfish 19 (WASM, prof. 16) : Vienne 4...Nxc3?? = mat en 1 (5.Qxf7#), 4...Nd6 était le coup ;
# Italienne 3...Qf6 = +1,1 pour les Blancs, 4.Nxe5?? = mat en 1 (4...Qxf2#) ; quiz : b5xc6 e.p. pseudo-légal mais illégal (tour h5 sur la 5e rangée), coups légaux Kb6 Ka6 Ka4 b6.
# Aucune musique (décision de Simon du 27/10) : "sans_musique": true dans toutes les commandes. Image 1 = position finale (boucle ouverte) + étiquette REWIND.
VIENNE_PIEGE = "e4 e5 Nc3 Nf6 Bc4 Nxe4 Qh5 Nxc3"          # + Qxf7#
ITALIENNE_PIEGE = "e4 e5 Nf3 Bc5 Bc4 Qf6 Nxe5"            # + Qxf2#
EPC_AVANT = "fen:7k/2p5/8/KP5r/8/8/8/8_b_-_-_0_1"          # le pigeon joue c5
EPC_QUIZ = "fen:7k/8/8/KPp4r/8/8/8/8_w_-_c6_0_2"           # bxc6 e.p. ? illégal
EPC_SI = "fen:7k/8/2P5/K6r/8/8/8/8_b_-_-_0_2"              # si on prenait : la tour voit le roi
PERSO.update({
"pigeon_en_9": {
    "cote": "blancs",
    "hook": "He eats your pony.|Then you checkmate him.",
    "voix": """[mischievously] He eats your pony. Then you checkmate him.
You're White. The pigeon grabs a candy. Your queen sneaks out. Greedy pigeon eats your pony too. Your queen takes the last candy. [laughs] Mate.
Would you fall for it? Comment A: yes, or B: never.""",
    "script": """[p """ + VIENNE_PIEGE + """ Qxf7#] [s tag f7 1.0 REWIND] He eats your pony. Then you checkmate him.
[h] [p e4 e5 Nc3 Nf6 Bc4] You're White. The pigeon grabs [m Nxe4 gaffe] a candy. [s bonbon e4 2.0] Your queen [m Qh5 brillant] sneaks out. Greedy pigeon [m Nxc3 gaffe] eats your pony [s tag c3 2.0 PIGEON] too. Your queen takes [m Qxf7# mat] [z f7e8 1.45 2.6] [x impact] the last candy. Mate.
Would you fall for it? Comment A: yes, or B: never.""",
},
"pigeon_jour_11": {
    "cote": "blancs",
    "hook": "Il mange ton poney.|Puis tu lui mets mat.",
    "voix": """[mischievously] Il mange ton poney. Puis tu lui mets mat.
Tu as les Blancs. Le pigeon prend un bonbon. Ta dame sort en douce. Gourmand, il mange aussi ton poney. Ta dame prend le dernier bonbon. [laughs] Mat.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
    "script": """[p """ + VIENNE_PIEGE + """ Qxf7#] [s tag f7 1.0 REWIND] Il mange ton poney. Puis tu lui mets mat.
[h] [p e4 e5 Nc3 Nf6 Bc4] Tu as les Blancs. Le pigeon prend [m Nxe4 gaffe] un bonbon. [s bonbon e4 2.0] Ta dame [m Qh5 brillant] sort en douce. Gourmand, il mange [m Nxc3 gaffe] aussi ton poney. [s tag c3 2.0 LE_PIGEON] Ta dame prend [m Qxf7# mat] [z f7e8 1.45 2.6] [x impact] le dernier bonbon. Mat.
Tu serais tombé dedans ? Commente A : oui, ou B : jamais.""",
},
"pigeon_en_10": {
    "cote": "noirs",
    "hook": "He eats a free pawn.|You mate him.",
    "voix": """[mischievously] He eats a free pawn. You mate him.
You're Black. Your bishop eyes his weak spot. Your queen steps out. The pigeon sees a free pawn and grabs it with his pony. Greedy. Your queen eats the candy in front of his king. [laughs] Mate.
Would you fall for it? Follow for the next trap.""",
    "script": """[p """ + ITALIENNE_PIEGE + """ Qxf2#] [s tag f2 1.0 REWIND] He eats a free pawn. You mate him.
[h] [p e4 e5 Nf3] You're Black. Your bishop [m Bc5 brillant] eyes [f c5f2] his weak spot. [m Bc4] Your queen [m Qf6 brillant] steps out. The pigeon sees a free pawn and grabs it [m Nxe5 gaffe] with his pony. [s tag e5 2.0 PIGEON] Greedy. Your queen eats [m Qxf2# mat] [z f2e1 1.45 2.6] [x impact] the candy in front of his king. Mate.
Would you fall for it? Follow for the next trap.""",
},
"pigeon_jour_12": {
    "cote": "noirs",
    "hook": "Il mange un pion gratuit.|Tu lui mets mat.",
    "voix": """[mischievously] Il mange un pion gratuit. Tu lui mets mat.
Tu as les Noirs. Ton fou vise sa faille. Ta dame sort. Le pigeon voit un pion gratuit et le prend avec son poney. Gourmand. Ta dame mange le bonbon devant son roi. [laughs] Mat.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
    "script": """[p """ + ITALIENNE_PIEGE + """ Qxf2#] [s tag f2 1.0 REWIND] Il mange un pion gratuit. Tu lui mets mat.
[h] [p e4 e5 Nf3] Tu as les Noirs. Ton fou [m Bc5 brillant] vise [f c5f2] sa faille. [m Bc4] Ta dame [m Qf6 brillant] sort. Le pigeon voit un pion gratuit et le prend [m Nxe5 gaffe] avec son poney. [s tag e5 2.0 LE_PIGEON] Gourmand. Ta dame mange [m Qxf2# mat] [z f2e1 1.45 2.6] [x impact] le bonbon devant son roi. Mat.
Tu serais tombé dedans ? Suis le compte pour la suite.""",
},
"quiz_legal_5_court": {   # AVEC VOIX ; T6-5 variante B (30-45 s), pause chrono 2 s
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "This capture is illegal.|Can you see why?",
    "voix": """This capture is illegal. Can you see why?
The pigeon jumps his pawn right next to yours. You can take it in passing. Tempting! Legal or illegal? Decide before the timer ends.
Illegal! Both pawns vanish and his rook hits your king.
Would you have taken it? Yes or no?""",
    "script": """[p """ + EPC_QUIZ + """] [f b5c6] [s tag c6 3.0 WHY] This capture is illegal. Can you see why?
[h] [p """ + EPC_AVANT + """] The pigeon jumps [m c5] his pawn right next to yours. [s tag c5 2.0 PIGEON] You can take it [f b5c6] in passing. Tempting! Legal or illegal? Decide before the timer ends. [q 2 Legal_or_illegal?]
Illegal! [p """ + EPC_SI + """] Both pawns vanish and his rook [f h5a5] [z a5 1.3 2.0] [x impact] hits your king.
Would you have taken it? Yes or no?""",
},
"quiz_legal_5_long": {    # AVEC VOIX LONGUE (≈ 700 car., élargissement de Simon du 27/10) ; T6-5 variante A (61-75 s), pause chrono 2 s
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "This capture is illegal.|Can you see why?",
    "voix": """This capture is illegal. Can you see why?
You're White. Your king hides on the edge, right behind your pawn. Far away on the same row, the pigeon's rook is waiting.
Suddenly the pigeon jumps his pawn two steps, right next to yours. A special capture appears, just for this one turn. Tempting! You can take the candy in passing.
But wait. Look along the row. Your king. Your pawn. His pawn. His rook. Legal or illegal? Decide before the timer ends.
Illegal! If you take, both pawns vanish. The road opens. The rook hits your king. You can never leave your king in check.
So you walk your king away, or push your pawn ahead. The candy stays on the plate. Next time, look at the whole row.
Would you have taken it? Yes or no?""",
    "script": """[p """ + EPC_QUIZ + """] [f b5c6] [s tag c6 3.0 WHY] This capture is illegal. Can you see why?
[h] [p """ + EPC_AVANT + """] You're White. Your king [z a5 1.3 2.0] hides on the edge, right behind your pawn. Far away on the same row, the pigeon's rook [s tag h5 2.5 PIGEON] is waiting.
Suddenly the pigeon jumps [m c5] his pawn two steps, right next to yours. A special capture [f b5c6] appears, just for this one turn. Tempting! You can take the candy [s bonbon c5 2.5] in passing.
But wait. Look along the row. Your king. [z a5 1.3 1.5] Your pawn. [z b5 1.3 1.5] His pawn. [z c5 1.3 1.5] His rook. [z h5 1.3 1.5] Legal or illegal? Decide before the timer ends. [q 2 Legal_or_illegal?]
Illegal! If you take, [p """ + EPC_SI + """] both pawns vanish. The road opens. [f h5a5] The rook hits your king. [x impact] [s tag a5 2.5 CHECK] You can never leave your king in check.
[p """ + EPC_QUIZ + """] So you walk your king away, [f a5a4 a5b6] or push your pawn ahead. [f b5b6] The candy stays on the plate. Next time, look at the whole row. [f a5h5]
Would you have taken it? Yes or no?""",
},
})
QUESTIONS.update({
    "pigeon_en_9": "A = yes · B = never.|Comment!",
    "pigeon_jour_11": "A = oui · B = jamais.|Commente !",
    "pigeon_en_10": "Follow for|the next trap",
    "pigeon_jour_12": "Suis le compte|pour la suite",
    "quiz_legal_5_court": "Would you have|taken it? Yes or no?",
    "quiz_legal_5_long": "Would you have|taken it? Yes or no?",
})

# ---------- file du 28-29/10 (scénariste) : 4 EN + 2 FR. T11-série (Kieninger = A « Chess Trap #1 », Légal = B isolée), T13-fin-quiz (#6 FR = B, #7 FR = A), seed 2910262233 ----------
# Producteur (29/10, 1 h) : python-chess + Stockfish 17 natif (1,5 s) : Légal 5.Nxe5 = meilleur coup (+1,9), 5...Bxd1?? = mat en 2 ; Kieninger 8.axb4?? = mat en 1 (8.Nxe5 = +0,4) ;
# quiz #6 : O-O légal, roi pas en échec ; quiz #7 : Kxd3 illégal (fou f5 cloué mais protège), seule prise Rxf5+ (+6,6). Aucune musique. Décompte silencieux de 2 s ([q 2]) à la place de « three, two, one » dit.
LEGAL_AVANT = "e4 e5 Nf3 d6 Bc4 Bg4 Nc3 g6"
KIENINGER_AVANT = "d4 Nf6 c4 e5 dxe5 Ng4 Bf4 Nc6 Nf3 Bb4+ Nbd2 Qe7 a3 Ngxe5"
ROQUE_ECHEC = "e4 d5 exd5 Qxd5 Nc3"
FOU_CLOUE = "fen:5k2/6pp/8/5b2/8/3pK3/6PP/5R2_w_-_-_0_1"
PERSO.update({
"pigeon_en_11": {   # Légal, T11-série B (isolée : ni numéro ni teaser)
    "cote": "blancs",
    "hook": "Give your queen.|Win.",
    "voix": """[mischievously] He eats your queen. Smile. Your bishop checks. His king steps aside. Your pony jumps in. [laughs] Mate.""",
    "script": """[p """ + LEGAL_AVANT + """] He [m Nxe5 brillant] eats [m Bxd1 gaffe] your queen. [s tag d1 1.5 PIGEON] [h] Smile. Your bishop [m Bxf7+ brillant] checks. His king [m Ke7] steps aside. Your pony [m Nd5# mat] [z d5e7 1.45 2.6] [x impact] jumps in. Mate.""",
},
"pigeon_en_12": {   # Kieninger, T11-série A (« Chess Trap #1 » + teaser final)
    "cote": "noirs",
    "hook": "Chess Trap #1|He eats your bishop. You mate.",
    "voix": """[mischievously] He eats your bishop. You mate. You give a pawn. Your bishop checks. Your queen steps out. He takes the bishop. Your pony jumps. [laughs] Mate.""",
    "script": """[p """ + KIENINGER_AVANT + """] He eats [m axb4 gaffe] your bishop. You [m Nd3# mat] [x impact] mate. [h] [p d4 Nf6 c4] You give [m e5 brillant] a pawn. [m dxe5] Your [p d4 Nf6 c4 e5 dxe5 Ng4 Bf4 Nc6 Nf3] bishop [m Bb4+ brillant] checks. [m Nbd2] Your queen [m Qe7] steps [m a3] out. [m Ngxe5] He takes [m axb4 gaffe] the bishop. [s tag b4 2.0 PIGEON] Your pony [m Nd3# mat] [z d3e1 1.45 2.6] [x impact] jumps. Mate.""",
},
"quiz_legal_6_en": {   # roque après un échec, EN, sans test, renvoi vers le site
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Your king was in check.|Can you castle?",
    "voix": """Your king was in check. Can you castle? The queen checked your king. You blocked it. Now she is gone. Legal or illegal?
Legal! Only a check right now stops you. Find your own mistakes, free: blundercheck dot app.""",
    "script": """[p """ + ROQUE_ECHEC + """] Your king [m Qe5+ gaffe] [f e5e1] was in check. Can you castle? [h] The queen checked [f e5e1] your king. You [m Be2] blocked [m Nf6] it. [m Nf3] Now she [m Qa5] is gone. Legal or illegal? [q 2 Legal_or_illegal?]
Legal! [m O-O brillant] [x impact] Only a check right now stops you. Find your own mistakes, free: blundercheck dot app.""",
},
"quiz_legal_6_fr": {   # roque après un échec, FR, T13-fin-quiz B (fin nette)
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Ton roi a pris un échec.|Tu peux roquer ?",
    "voix": """Ton roi a pris un échec. Tu peux roquer ? La dame noire t'a mis en échec. Tu as bloqué. Maintenant elle est partie. Légal ou pas ?
Légal ! Seul un échec en ce moment t'en empêche.""",
    "script": """[p """ + ROQUE_ECHEC + """] Ton roi [m Qe5+ gaffe] [f e5e1] a pris un échec. Tu peux roquer ? [h] La dame noire [f e5e1] t'a mis en échec. Tu [m Be2] as bloqué. [m Nf6] Maintenant [m Nf3] elle [m Qa5] est partie. Légal ou pas ? [q 2 Légal_ou_pas_?]
Légal ! [m O-O brillant] [x impact] Seul un échec en ce moment t'en empêche.""",
},
"quiz_legal_7_fr": {   # fou cloué, FR, T13-fin-quiz A (question finale)
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Ton roi peut manger|ce pion ?",
    "voix": """Ton roi peut manger ce pion ? Un fou noir le protège. Mais ta tour le cloue. Légal ou pas ?
Illégal ! Un fou cloué protège toujours. Prends-le avec ta tour. Tu le savais ? Oui ou non ?""",
    "script": """[p """ + FOU_CLOUE + """] [f e3d3] Ton roi peut manger ce pion ? [h] Un fou noir [f f5d3] le protège. Mais ta tour [f f1f8] le cloue. Légal ou pas ? [q 2 Légal_ou_pas_?]
Illégal ! [s tag d3 2.0 NON] [x impact] Un fou cloué protège toujours. Prends-le [m Rxf5+ brillant] avec ta tour. Tu le savais ? Oui ou non ?""",
},
"quiz_legal_7_en": {   # fou cloué, EN (E2' : remplace prof_corrige), renvoi vers le site
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Can your king|take this pawn?",
    "voix": """Can your king take this pawn? A black bishop guards it. But your rook pins it. Legal or illegal?
Illegal! A pinned bishop still guards. Take it with your rook. Analyze your own games, free: blundercheck dot app.""",
    "script": """[p """ + FOU_CLOUE + """] [f e3d3] Can your king take this pawn? [h] A black bishop [f f5d3] guards it. But your rook [f f1f8] pins it. Legal or illegal? [q 2 Legal_or_illegal?]
Illegal! [s tag d3 2.0 NO] [x impact] A pinned bishop still guards. Take it [m Rxf5+ brillant] with your rook. Analyze your own games, free: blundercheck dot app.""",
},
})
QUESTIONS.update({
    "pigeon_en_11": None,                                  # B : fin en boucle, sans texte
    "pigeon_en_12": "Trap #2 tomorrow|Follow",             # A : teaser de série
    "quiz_legal_6_en": "Analyze your own game, free|blundercheck.app/try",
    "quiz_legal_6_fr": None,                               # T13 B : fin nette
    "quiz_legal_7_fr": "Tu le savais ?|Oui ou non ?",      # T13 A
    "quiz_legal_7_en": "Analyze your own games, free|blundercheck.app/try",
})

# ---------- file du 29-30/10 (scénariste 22 h 33) : 3 EN + 2 FR. T11-série (Sicilienne = A « Chess Trap #2 », Scandinave = B), T13-fin-quiz B (pat) ----------
# Producteur (30/10, 1 h) : python-chess + Stockfish 17.1 (WASM, 0,7 s) : Sicilienne 10.Bxf6?? = mat (10.Qd2 +3,2) ; Scandinave 7...Nxd1?? = mat en 1 (7...Qd6/Qd4 gagnent) ;
# Alekhine 9...h6?? = mat en 2 (9...Qe8) ; quiz pat : Qg6 = pat, Qg8# = mat. Aucune musique. Anti-doublon : NOUVEAU pour les 4 positions.
SICI_AVANT = "e4 c5 Nf3 e6 d4 cxd4 Nxd4 Nf6 Nc3 Qc7 Bg5 Nc6 Ndb5 Qb6 Bf4 e5 Bg5 Bc5"
SCAN_AVANT = "e4 d5 exd5 Nf6 Bb5+ Bd7 Bc4 Bg4 Nf3 Nxd5 Nc3"
ALEK_AVANT = "e4 Nf6 e5 Nd5 d4 d6 Nf3 Bf5 Bc4 Nb6 Bxf7+ Kxf7 Ng5+ Kg8 e6 Bg6 Qf3"
MAT_PAT = "fen:7k/5K2/8/6Q1/8/8/8/8_w_-_-_0_1"
PERSO.update({
"pigeon_en_13": {   # Sicilienne, T11-série A (« Chess Trap #2 », badge permanent)
    "cote": "noirs", "serie": "Chess Trap #2",
    "hook": "He took the knight.|Big mistake.",
    "voix": """[mischievously] White takes your knight and smiles. He thinks he is winning. Now give him a bishop for free. It takes a pawn, with check. The king must run away. Then your queen jumps in. Checkmate! One small gift, and his king is lost. Trap #3 tomorrow. Follow!""",
    "script": """[p """ + SICI_AVANT + """] White [m Bxf6 gaffe] takes your knight and smiles. [h] He thinks [s tag f6 2.0 PIGEON] he is winning. Now give him a bishop [z c5f2 1.3 2.0] for free. It takes [m Bxf2+ brillant] a pawn, with check. The king must [m Kd2] run away. Then your queen [m Qe3# mat] [z e3d2 1.45 2.6] [x impact] jumps in. Checkmate! One small gift, and his king is lost. Trap #3 tomorrow. Follow!""",
},
"pigeon_en_14": {   # Scandinave, T11-série B (sans badge ni numéro) ; 30/10 : 19,1 s → pause 2 s « Find the mate! » (voix réutilisée, 0 crédit)
    "cote": "blancs",
    "hook": "Ignore the knight.|Jump forward.",
    "voix": """[mischievously] He took your knight. Do not take it back! Stay calm and jump your other knight forward. Now your queen is hanging, but his king is not safe. He eats the giant candy. Your bishop takes the pawn. Checkmate! Follow: one new trap every day.""",
    "script": """[p """ + SCAN_AVANT + """] He [m Nxc3] took your knight. [h] Do not take [f b2c3] it back! Stay calm and jump your other knight [m Ne5 brillant] [z e5 1.3 2.0] forward. Now your queen [f c3d1] is hanging, but his king is not safe. He eats [m Nxd1 gaffe] [s tag d1 2.0 PIGEON] the giant candy. [q 2 Find_the_mate!] Your bishop takes [m Bxf7# mat] [z f7e8 1.45 2.6] [x impact] the pawn. Checkmate! Follow: one new trap every day.""",
},
"pigeon_en_15": {   # Alekhine, sans test
    "cote": "blancs",
    "hook": "Sacrifice the queen.|Pawn mates.",
    "voix": """[mischievously] Your knight is under attack. Ignore it! Give him your queen, with check. He thinks he is safe. He has to take it. Now push your pawn. The pawn gives checkmate! It sounds crazy, but it works. A tiny pawn beats the king. Follow: one new trap every day.""",
    "script": """[p """ + ALEK_AVANT + """] Your knight [m h6 gaffe] [f h6g5] is under attack. [h] Ignore it! Give him your queen, [m Qf7+ brillant] [z f7 1.3 2.0] with check. He thinks he is safe. He has [m Bxf7] to take it. Now push your pawn. The pawn [m exf7# mat] [z f7g8 1.45 2.6] [x impact] gives checkmate! It sounds crazy, but it works. A tiny pawn beats the king. Follow: one new trap every day.""",
},
"pigeon_jour_13": {   # Scandinave FR (jumeau de pigeon_en_14), sans test
    "cote": "blancs",
    "hook": "Ne reprends pas|le cavalier !",
    "voix": """[mischievously] Il a pris ton cavalier. Ne reprends pas ! Reste calme. Saute avec l'autre cavalier. Ta dame est attaquée, mais son roi est en danger. Le pigeon croque le gros bonbon. Ton fou prend le pion : échec et mat ! Abonne-toi : un piège par jour.""",
    "script": """[p """ + SCAN_AVANT + """] Il a [m Nxc3] pris ton cavalier. [h] Ne reprends [f b2c3] pas ! Reste calme. Saute avec l'autre [m Ne5 brillant] [z e5 1.3 2.0] cavalier. Ta dame [f c3d1] est attaquée, mais son roi est en danger. Le pigeon croque [m Nxd1 gaffe] [s tag d1 2.0 LE_PIGEON] le gros bonbon. Ton fou prend [m Bxf7# mat] [z f7e8 1.45 2.6] [x impact] le pion : échec et mat ! Abonne-toi : un piège par jour.""",
},
"quiz_legal_8_fr": {   # mat ou pat, FR, T13-fin-quiz B (fin nette, appel seul)
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Mat ou pat ?",
    "voix": """Ton roi et ta dame contre le roi seul. Tu joues la dame ici. C'est mat ? Non ! Le roi noir ne peut plus bouger, mais il n'est pas attaqué : c'est pat, nulle ! Ça arrive à tout le monde. Le vrai mat, c'était la dame au bord. Abonne-toi : un piège par jour.""",
    "script": """[p """ + MAT_PAT + """] [f g5g6] Ton roi et ta dame contre le roi seul. [h] Tu joues [m Qg6] la dame ici. C'est mat ? [q 2 Mat_ou_pat_?] Non ! [s tag h8 2.0 PAT] [x impact] Le roi noir ne peut plus bouger, mais il n'est pas attaqué : c'est pat, nulle ! Ça arrive à tout le monde. Le vrai mat, [p """ + MAT_PAT + """] c'était la dame [m Qg8# mat] [z g8h8 1.45 2.6] au bord. Abonne-toi : un piège par jour.""",
},
})
QUESTIONS.update({
    "pigeon_en_13": "Trap #3 tomorrow|Follow!",
    "pigeon_en_14": "Follow: one new|trap every day",
    "pigeon_en_15": "Follow: one new|trap every day",
    "pigeon_jour_13": "Abonne-toi :|un piège par jour",
    "quiz_legal_8_fr": "Abonne-toi :|un piège par jour",
})

# ---------- file du 30-31/10 (scénariste 22 h 33) : 3 EN + 2 FR (+ version longue T6 TikTok EN). Niveau 1300-2000 ----------
# Producteur (31/10, 1 h) : python-chess + Stockfish 19 (WASM, 0,5 s) : Zukertort 9...Nxd4?? = mat en 2 (9...f6 tient) ;
# Caro-Kann 12...Be7?? = mat en 2 (12...Qe7) ; double échec : Qxf3 illégal, seuls Kf1/Ke2/Kf2. Anti-doublon : NOUVEAU (3 positions). Aucune musique.
ZUK_AVANT = "Nf3 g6 d4 Bg7 c4 d6 Nc3 e5 e4 exd4 Bg5 Ne7 Nd5 Nbc6 Nxd4 Bxd4"
CARO_AVANT = "e4 c6 Nc3 d5 Nf3 dxe4 Nxe4 Nf6 Ng3 h5 h4 Bg4 Be2 Nbd7 Ng5 Bxe2 Qxe2 e6"
CARO_FIN = CARO_AVANT + " Nf5 g6 Nxe6 fxe6 Qxe6+"
DOUBLE_ECHEC = "fen:4k3/8/8/8/1b6/8/3n4/3QK3_b_-_-_0_1"
PERSO.update({
"gourmande_en_1": {   # Halloween, la Gourmande déguisée, Zukertort (réserve n° 5, 1770), sans test
    "cote": "blancs",
    "hook": "She eats your queen.|Then mate.",
    "voix": """[mischievously] Happy Halloween! The Greedy One is in costume, but she still loves candy. Your queen takes the bishop: free candy for her! Her knight gobbles your queen. Now your knight jumps with check. Her king has only one square. Your bishop slides in: checkmate! Her dark bishop was gone, so her king had no defender. Follow: one new trap every day.""",
    "script": """[p """ + ZUK_AVANT + """ Qxd4] Happy [m Nxd4 gaffe] Halloween! [h] The Greedy One is in costume, [p """ + ZUK_AVANT + """] but she still loves candy. Your queen [m Qxd4 brillant] takes the bishop: free candy for her! Her knight [m Nxd4 gaffe] [s tag d4 2.0 PIGEON] gobbles your queen. Now your knight [m Nf6+ brillant] [z f6 1.3 2.0] jumps with check. Her king [m Kf8] has only one square. Your bishop [m Bh6# mat] [z h6f8 1.45 2.6] [x impact] slides in: checkmate! Her dark bishop was gone, so her king had no defender. Follow: one new trap every day.""",
},
"gourmande_fr_1": {   # jumeau FR de gourmande_en_1, sans test
    "cote": "blancs",
    "hook": "Elle mange ta dame.|Puis mat.",
    "voix": """[mischievously] Joyeux Halloween ! La Gourmande est déguisée, mais elle adore toujours les bonbons. Ta dame prend le fou : bonbon gratuit pour elle ! Son cavalier avale ta dame. Ton cavalier saute avec échec. Son roi n'a qu'une seule case. Ton fou arrive : échec et mat ! Son fou des cases noires était parti, son roi n'avait plus de défenseur. Abonne-toi : un piège par jour.""",
    "script": """[p """ + ZUK_AVANT + """ Qxd4] Joyeux [m Nxd4 gaffe] Halloween ! [h] La Gourmande est déguisée, [p """ + ZUK_AVANT + """] mais elle adore toujours les bonbons. Ta dame [m Qxd4 brillant] prend le fou : bonbon gratuit pour elle ! Son cavalier [m Nxd4 gaffe] [s tag d4 2.0 LE_PIGEON] avale ta dame. Ton cavalier [m Nf6+ brillant] [z f6 1.3 2.0] saute avec échec. Son roi [m Kf8] n'a qu'une seule case. Ton fou [m Bh6# mat] [z h6f8 1.45 2.6] [x impact] arrive : échec et mat ! Son fou des cases noires était parti, son roi n'avait plus de défenseur. Abonne-toi : un piège par jour.""",
},
"pigeon_en_16": {   # Caro-Kann Two Knights (réserve n° 9, 1592), T11-série B (sans badge ni numéro) ; remplace Scotch
    "cote": "blancs",
    "hook": "Knight sacrifice.|Then mate.",
    "voix": """[mischievously] He blocks the check with his bishop. Big mistake! Rewind. Your knight jumps forward. Your other knight crashes in and offers itself. The pigeon takes it. Your queen takes back, with check. He blocks with the bishop. Now your first knight jumps with check. His king steps aside. Your queen delivers the mate. Remember: a sacrifice opens the road to the king. Follow: one new trap every day.""",
    "script": """[p """ + CARO_FIN + """] He blocks [m Be7 gaffe] the check with his bishop. Big mistake! [h] Rewind. [p """ + CARO_AVANT + """] Your knight [m Nf5] jumps forward. [m g6] Your other knight [m Nxe6 brillant] crashes in and offers itself. The pigeon [m fxe6] [s tag e6 2.0 PIGEON] takes it. Your queen [m Qxe6+ brillant] takes back, with check. He blocks [m Be7 gaffe] with the bishop. Now your first knight [m Nd6+ brillant] [z d6 1.3 2.0] jumps with check. His king [m Kf8] steps aside. Your queen [m Qf7# mat] [z f7f8 1.45 2.6] [x impact] delivers the mate. Remember: a sacrifice opens the road to the king. Follow: one new trap every day.""",
},
"quiz_legal_9_en": {   # double échec, EN, T6-durée B (court)
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Check twice.|Take the knight?",
    "voix": """Your king is in check from a knight and a bishop at the same time. Your queen can take the knight. Is it legal? Think! The answer is no. Even without the knight, the bishop still gives check. In a double check, only the king can move. Follow: one new rule every day.""",
    "script": """[p """ + DOUBLE_ECHEC + """] [m Nf3+ gaffe] Your king is in check [f f3e1] from a knight and a bishop at the same time. [h] Your queen [f d1f3] can take the knight. Is it legal? Think! [q 2 Legal_or_illegal?] The answer is no. [s tag f3 2.0 NO] [x impact] Even without the knight, the bishop [f b4e1] still gives check. In a double check, only the king [m Kf2 brillant] can move. Follow: one new rule every day.""",
},
"quiz_legal_9_fr": {   # double échec, FR, T13-fin-quiz A (question finale)
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Double échec :|tu prends ?",
    "voix": """Ton roi est en échec par un cavalier et un fou en même temps. Ta dame peut prendre le cavalier. C'est légal ? Réfléchis ! Réponse : non. Même sans le cavalier, le fou donne toujours échec. En double échec, seul le roi peut bouger. Tu le savais ? Abonne-toi : une règle par jour.""",
    "script": """[p """ + DOUBLE_ECHEC + """] [m Nf3+ gaffe] Ton roi est en échec [f f3e1] par un cavalier et un fou en même temps. [h] Ta dame [f d1f3] peut prendre le cavalier. C'est légal ? Réfléchis ! [q 2 Légal_ou_pas_?] Réponse : non. [s tag f3 2.0 NON] [x impact] Même sans le cavalier, le fou [f b4e1] donne toujours échec. En double échec, seul le roi [m Kf2 brillant] peut bouger. Tu le savais ? Abonne-toi : une règle par jour.""",
},
})
PERSO["quiz_legal_9_en_long"] = dict(PERSO["quiz_legal_9_en"],   # T6-durée A (TikTok EN seulement) : même voix (0 crédit), pause 6 s
    script=PERSO["quiz_legal_9_en"]["script"].replace("[q 2 Legal_or_illegal?]", "[q 6 Legal_or_illegal?_Think!]"))
QUESTIONS.update({
    "gourmande_en_1": "Follow: one new|trap every day",
    "gourmande_fr_1": "Abonne-toi :|un piège par jour",
    "pigeon_en_16": "Follow: one new|trap every day",
    "quiz_legal_9_en": "Follow: one new|rule every day",
    "quiz_legal_9_en_long": "Follow: one new|rule every day",
    "quiz_legal_9_fr": "Tu le savais ?|Abonne-toi",
})

# ---------- file du 31/10-1/11 (scénariste 22 h 33) : 4 EN + 2 FR. T11-série (e.p. = A « Chess Trap #3 », dragon accéléré = B), T13-fin-quiz B ----------
# Producteur (1/11, 1 h) : python-chess + Stockfish 17.1 (WASM lite, 0,5 s) : dragon accéléré 9...d5?? +3,6 (9...Nxe4 -1,3), 10.Bc5 meilleur ;
# Défense russe 5...c5?? +3,1 (5...d5 0), 6.Qa4+ meilleur, 7.Qxe4+ ; e.p. : 1...c5+ 2.bxc6+ légal et échec ; grand roque légal (case voisine de la tour attaquée, route du roi libre).
# Textes : dragon « Take the knight… » corrigé (c'est la dame noire qui prend le cavalier) ; russe « ouvre la diagonale » corrigé (la diagonale était déjà ouverte). Anti-doublon : NOUVEAU (4 positions). Aucune musique.
EP_ECHEC = "fen:8/1rpkb3/8/1P6/1N1K4/8/8/8_b_-_-_0_1"
DRAGON_AVANT = "e4 c5 Nc3 Nc6 Nf3 g6 d4 cxd4 Nxd4 Bg7 Be3 Nf6 Bc4 Qb6 Nb3 Qb4 Bd3"
GRAND_ROQUE = "fen:r3k2r/ppp2ppp/2n2nb1/8/8/2N2N2/PP3PPP/R3K2R_w_KQkq_-_0_1"
RUSSE_AVANT = "e4 e5 Nf3 Nf6 Nxe5 d6 Nf3"
PERSO.update({
"quiz_legal_10_en": {   # prise en passant qui pare un échec, T11-série A (« Chess Trap #3 », badge permanent)
    "cote": "blancs", "sous_titres": "phrase", "serie": "Chess Trap #3",
    "hook": "Check!|Can you take en passant?",
    "voix": """A pawn jumps two squares and checks your king. Can you capture it en passant? Yes! Your pawn lands with check and forks the king and the rook. The king runs, you win the rook. En passant can answer a check. Trap #4 tomorrow. Follow!""",
    "script": """[p """ + EP_ECHEC + """] A pawn [m c5+ gaffe] [f c5d4] jumps two squares and checks your king. [h] Can you capture it en passant? [q 2 En_passant?] Yes! Your pawn [m bxc6+ brillant] [z c6 1.3 2.0] [x impact] lands with check and forks the king and the rook. [f c6b7] The king [m Kd6] runs, you win [m cxb7 brillant] [z b7 1.45 2.6] the rook. En passant can answer a check. Trap #4 tomorrow. Follow!""",
},
"quiz_legal_10_fr": {   # jumeau FR, T13-fin-quiz B (fin nette, appel seul)
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Échec !|Prise en passant ?",
    "voix": """Son pion avance de deux cases et te met en échec. Peux-tu le prendre en passant ? Oui ! Ton pion arrive avec échec et vise la tour. Le roi fuit, tu gagnes la tour. La prise en passant peut parer un échec. Abonne-toi : un piège par jour pour monter ton Elo.""",
    "script": """[p """ + EP_ECHEC + """] Son pion [m c5+ gaffe] [f c5d4] avance de deux cases et te met en échec. [h] Peux-tu le prendre en passant ? [q 2 En_passant_?] Oui ! Ton pion [m bxc6+ brillant] [z c6 1.3 2.0] [x impact] arrive avec échec et vise la tour. [f c6b7] Le roi [m Kd6] fuit, tu gagnes [m cxb7 brillant] [z b7 1.45 2.6] la tour. La prise en passant peut parer un échec. Abonne-toi : un piège par jour pour monter ton Elo.""",
},
"pigeon_en_17": {   # 1/11 : 18,0 s → pause 3 s « Find the trap! » (voix réutilisée, 0 crédit) ; Sicilienne dragon accéléré (réserve n° 1, 1693), dame piégée, T11-série B (sans badge ni numéro)
    "cote": "blancs",
    "hook": "His queen|has no escape.",
    "voix": """[mischievously] His queen wandered far from home. One bishop move hits it, and every escape square loses. Her best try takes a knight. You take back and win the queen. Always check where your queen can run. Follow: one new trap every day.""",
    "script": """[p """ + DRAGON_AVANT + """] His queen [m d5 gaffe] wandered far from home. [h] [q 3 Find_the_trap!] One bishop move [m Bc5 brillant] [z c5b4 1.3 2.0] hits it, [s tag b4 2.0 TRAPPED] and every escape square loses. Her best try [m Qxc3+] takes a knight. You take back [m bxc3 brillant] [z c3 1.45 2.6] [x impact] and win the queen. Always check where your queen can run. Follow: one new trap every day.""",
},
"quiz_legal_11_en": {   # grand roque, case voisine de la tour attaquée, sans test
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Castle long.|Legal?",
    "voix": """His bishop hits the square next to your rook. Can you castle long? Yes! Only the king's path must be safe. The king crosses two squares, and neither is attacked. The rook can cross an attacked square. Follow: one new puzzle every day.""",
    "script": """[p """ + GRAND_ROQUE + """] [f g6b1] His bishop hits the square next to your rook. [h] Can you castle long? [q 2 Legal_or_illegal?] Yes! [m O-O-O brillant] [z c1 1.3 2.0] [x impact] Only the king's path must be safe. The king crosses two squares, and neither is attacked. The rook can cross an attacked square. Follow: one new puzzle every day.""",
},
"pigeon_jour_14": {   # Défense russe (réserve n° 3, 1307), fourchette de dame, sans test
    "cote": "blancs",
    "hook": "Un échec,|deux cibles.",
    "voix": """[mischievously] Il croque ton pion avec son poney. Tu joues un petit coup tranquille. Il pousse un pion, mais la diagonale de son roi est grande ouverte. Ta dame sort : échec, et son poney est visé aussi. Tu gagnes le poney. Abonne-toi : un piège par jour pour monter ton Elo.""",
    "script": """[p """ + RUSSE_AVANT + """] Il croque [m Nxe4] ton pion avec son poney. [h] Tu joues [m c3] un petit coup tranquille. Il pousse [m c5 gaffe] un pion, mais la diagonale de son roi est grande ouverte. Ta dame [m Qa4+ brillant] [z a4 1.3 2.0] sort : échec, [m Nc6] et son poney [f a4e4] est visé aussi. Tu gagnes [m Qxe4+ brillant] [z e4 1.45 2.6] [x impact] le poney. Abonne-toi : un piège par jour pour monter ton Elo.""",
},
})
QUESTIONS.update({
    "quiz_legal_10_en": "Trap #4 tomorrow|Follow!",
    "quiz_legal_10_fr": "Abonne-toi :|un piège par jour",
    "pigeon_en_17": "Follow: one new|trap every day",
    "quiz_legal_11_en": "Follow: one new|puzzle every day",
    "pigeon_jour_14": "Abonne-toi :|un piège par jour",
})

# ---- 2/11 (Producteur, nuit du 1 au 2/11) : file du Scénariste, cases jamais dites (règle de l'univers) ----
NEUF_DAMES = "fen:R6R/3Q4/1Q4Q1/4Q3/2Q4Q/Q4Q2/pp1Q4/kBNN1KB1_w_-_-_0_1"
CARRE = "fen:8/8/5k2/8/1P6/8/8/7K_b_-_-_0_1"
SCHLIEMANN_AVANT = "fen:r1b1qrk1/ppp3pp/2pb1n2/4N1B1/3Pp3/2N5/PPP2PPP/R2Q1RK1_w_-_-_5_10"
CLOUAGE_AVANT = "fen:rnbqk2r/ppp2pbp/5np1/4p1B1/4P3/2N5/PPPQ1PPP/R3KBNR_w_KQkq_-_0_7"
PERSO.update({
"nb_coups_1": {   # 9 dames, 218 coups légaux (python-chess), position composée ; T14 A, T15-putaclic
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "9 queens.|How many moves?",
    "voix": """Nine queens on one board. How many legal moves for White? Fifty? A hundred? It's two hundred and eighteen! A composed position, not a real game. Follow: a new puzzle daily.""",
    "script": """[p """ + NEUF_DAMES + """] [f e5e8 e5h2 e5b8 e5a1] Nine queens on one board. [h] How many legal moves [f c4c8 c4f1 c4a2 c4g8] for White? Fifty? A hundred? [q 3 Count_them!] It's [s tag e5 4.0 218_MOVES] [x impact] two hundred and eighteen! A composed position, not a real game. Follow: a new puzzle daily.""",
},
"nb_coups_1_fr": {   # jumeau FR de nb_coups_1 ; T13 A (« Tu le savais ? »)
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "9 dames.|Combien de coups ?",
    "voix": """Neuf dames sur l'échiquier. Combien de coups légaux pour les Blancs ? Cinquante ? Cent ? Deux cent dix-huit ! Position inventée, pas une vraie partie. Tu le savais ? Abonne-toi : une énigme par jour.""",
    "script": """[p """ + NEUF_DAMES + """] [f e5e8 e5h2 e5b8 e5a1] Neuf dames sur l'échiquier. [h] Combien de coups légaux [f c4c8 c4f1 c4a2 c4g8] pour les Blancs ? Cinquante ? Cent ? [q 3 Compte-les !] [s tag e5 4.0 218_COUPS] [x impact] Deux cent dix-huit ! Position inventée, pas une vraie partie. Tu le savais ? Abonne-toi : une énigme par jour.""",
},
"finale_carre_1": {   # règle du carré ; Stockfish : 1…Re5/Re6/Rf5 nul, 1…Rg5 perd ; T14 B (Follow avant la révélation)
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Too far|to catch it?",
    "voix": """Can the king catch this pawn? Draw a square to the last row. The king is inside! Follow: one endgame trick a day. The king steps closer. The pawn runs, and the king follows. It runs again, the king follows again. One step from queening, and the king eats it.""",
    "script": """[p """ + CARRE + """] [f b4b8] Can the king catch this pawn? [h] Draw a square [f b4b8 b8f8 f8f4 f4b4] to the last row. The king is inside! [q 2 Inside?] Follow: one endgame trick a day. [m Ke5 brillant] The king steps closer. [m b5] The pawn runs, and the king [m Kd6] follows. It runs again, the king [p fen:8/8/5k2/8/1P6/8/8/7K_b_-_-_0_1 Ke5 b5 Kd6 b6 Kc6] follows again. [m b7] One step from queening, and the king [m Kxb7 brillant] [z b7 1.35 2.0] [x impact] eats it.""",
},
"finale_carre_1_fr": {   # jumeau FR de finale_carre_1
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Trop loin|pour le rattraper ?",
    "voix": """Le roi rattrape-t-il ce pion ? Dessine un carré jusqu'au bout. Le roi est dedans ! Le roi s'approche. Le pion court, le roi le suit. Il court encore, le roi suit encore. À un pas de la dame, le roi le croque. Abonne-toi : une astuce par jour.""",
    "script": """[p """ + CARRE + """] [f b4b8] Le roi rattrape-t-il ce pion ? [h] Dessine un carré [f b4b8 b8f8 f8f4 f4b4] jusqu'au bout. Le roi est dedans ! [q 2 Dedans ?] [m Ke5 brillant] Le roi s'approche. Le pion [m b5] court, le roi le suit. [p fen:8/8/5k2/8/1P6/8/8/7K_b_-_-_0_1 Ke5 b5 Kd6 b6 Kc6] Il court encore, le roi suit encore. À un [m b7] pas de la dame, le roi le [m Kxb7 brillant] [z b7 1.35 2.0] [x impact] croque. Abonne-toi : une astuce par jour.""",
},
"pigeon_en_18": {   # 2/11 18 h (demande de Simon) : vidéo complétée jusqu'à 13.Dxg4 Fxg4 ; texte de Simon (« only way » → « best try » : 13.Fh4/Ff4 parent aussi le mat, Stockfish)
    "cote": "noirs", "sous_titres": "phrase", "serie": "Chess Trap #4",
    "hook": "Your bishop is attacked.|Ignore it!",
    "voix": """White attacks your bishop. Ignore it! Bishop takes h2, check. King takes, knight g4, check. King back to g1. Now the queen goes to h5, threatening mate on h2. His best try: queen takes knight, bishop takes queen. White just lost his queen for a knight. Analyze your own game, free. Trap #5 tomorrow. Follow!""",
    "script": """[p fen:r1b1qrk1/ppp3pp/2pb1n2/6B1/2NPp3/2N5/PPP2PPP/R2Q1RK1_b_-_-_6_10] [f c4d6] White attacks your bishop. [h] Ignore it! [m Bxh2+ brillant] Bishop takes h2, check. [m Kxh2] King takes, knight g4, [m Ng4+] [z g4 1.3 2.0] check. King back to [m Kg1] g1. Now the queen goes to [m Qh5 brillant] h5, [f h5h2] threatening mate on h2. [q 1 Mate_threat!] His best try: [m Qxg4] queen takes knight, bishop takes [m Bxg4 brillant] [s tag g4 3.0 Queen_for_a_knight] [x impact] queen. White just lost his queen for a knight. Analyze your own game, free. Trap #5 tomorrow. Follow!""",
},
"tactique_clouage_1": {   # clouage : 7.Dxd8+ Rxd8 8.Cd5 h6 9.Fxf6+ Fxf6 10.Cxf6 (Stockfish +4,5) ; T14 B
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Trade queens.|Win a piece.",
    "voix": """Trade queens to win a piece? The king takes back. Now your knight jumps in. His knight is pinned, and attacked twice. He waits. Your bishop takes, check. His bishop takes back. Follow: a new trick daily. Knight takes: you win a piece!""",
    "script": """[p """ + CLOUAGE_AVANT + """] Trade [m Qxd8+] queens to win a piece? [h] The king [m Kxd8] takes back. Now your knight [m Nd5 brillant] [z d5 1.3 2.0] jumps in. His knight [f g5f6 d5f6] is pinned, and attacked twice. [m h6] He waits. Your bishop [m Bxf6+] takes, check. His bishop [m Bxf6] takes back. Follow: a new trick daily. Knight [m Nxf6 brillant] [z f6 1.4 2.4] [x impact] takes: you win a piece!""",
},
})
QUESTIONS.update({
    "nb_coups_1": "Follow: a new|puzzle daily",
    "nb_coups_1_fr": "Abonne-toi :|une énigme par jour",
    "finale_carre_1": "Follow: one endgame|trick a day",
    "finale_carre_1_fr": "Abonne-toi :|une astuce par jour",
    "pigeon_en_18": "Trap #5 tomorrow|Follow!",
    "tactique_clouage_1": "Follow: a new|trick daily",
})

# 3/11 (Producteur) : file du Scénariste du 2/11 ; coups vérifiés python-chess + Stockfish 16 (profondeur 20), aucune case dite
SAAVEDRA = "fen:8/8/1KP5/3r4/8/8/8/k7_w_-_-_0_1"
SAAVEDRA_CLE = "fen:8/2P5/8/8/3r4/8/2K5/k7_w_-_-_9_6"
TOUCHE = "fen:6k1/5ppp/2n5/8/8/8/5PPP/4R1K1_w_-_-_0_1"
PERSO.update({
"legende_miniature_1": {   # 1.d4 Nf6 2.Nd2 e5 3.dxe5 Ng4 4.h3?? Ne3 (−5,7) 5.fxe3 Qh4+ 6.g3 Qxg3# ; légende Gibaud–Lazard jamais prouvée (Winter) ; T14 B, T15
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "Shortest game ever?|A myth!",
    "voix": """White pushes this pawn to chase the knight. Oops! The knight jumps in and forks the queen and the bishop. The shortest game ever? Legend says White resigned right here. Follow: one new trick a day. Take the knight, and the queen swings out with check. The king's only shield is a pawn. And then the queen simply takes it. Checkmate! Nobody ever proved this game was played. But the trap is real!""",
    "script": """[p d4 Nf6 Nd2 e5 dxe5 Ng4] White pushes [m h3 gaffe] this pawn to chase the knight. [h] Oops! The knight [m Ne3 brillant] [z e3 1.3 2.0] jumps in and forks [f e3d1 e3f1] the queen and the bishop. The shortest game ever? Legend says White resigned right here. [q 1 Legend?] Follow: one new trick a day. [m fxe3] Take the knight, and the queen swings out with [m Qh4+] check. The king's only shield is a [m g3] pawn. And then the queen simply [m Qxg3# mat] [z g3 1.35 2.0] [x impact] takes it. Checkmate! Nobody ever proved this game was played. But the trap is real!""",
},
"legende_miniature_1_fr": {   # jumeau FR de legende_miniature_1
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "Plus courte partie ?|Un mythe !",
    "voix": """Les Blancs poussent ce pion pour chasser le cavalier. Aïe ! Le cavalier saute et attaque la dame et le fou en même temps. La partie la plus courte du monde ? La légende dit que les Blancs ont abandonné ici. S'ils prennent le cavalier, la dame sort avec échec. Le seul bouclier du roi, c'est un pion. Et la dame le croque tout simplement. Échec et mat ! Personne n'a jamais prouvé que cette partie a existé. Mais le piège est réel ! Abonne-toi : un piège par jour pour monter ton Elo.""",
    "script": """[p d4 Nf6 Nd2 e5 dxe5 Ng4] Les Blancs poussent [m h3 gaffe] ce pion pour chasser le cavalier. [h] Aïe ! Le cavalier [m Ne3 brillant] [z e3 1.3 2.0] saute et attaque [f e3d1 e3f1] la dame et le fou en même temps. La partie la plus courte du monde ? La légende dit que les Blancs ont abandonné ici. [q 1 Légende ?] [m fxe3] S'ils prennent le cavalier, la dame sort avec [m Qh4+] échec. Le seul bouclier du roi, c'est un [m g3] pion. Et la dame le croque [m Qxg3# mat] [z g3 1.35 2.0] [x impact] tout simplement. Échec et mat ! Personne n'a jamais prouvé que cette partie a existé. Mais le piège est réel ! Abonne-toi : un piège par jour pour monter ton Elo.""",
},
"touch_move_1": {   # règle FIDE art. 4.3 (pièce touchée) et 4.2 (j'adoube) ; Re8# mat en 1 ; coups du roi : Rf1, Rh1 (python-chess) ; position composée ; T14 A
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "You touched your king.|Can you still mate?",
    "voix": """Over the board, you touch your king on purpose. Then you spot mate in one with the rook. Can you still play it? No! Touched piece, moved piece. Your king has legal moves, so the king must move. If you had said "I adjust" before touching it, you would be free. Then the rook goes up: checkmate! Follow: one new rule a day.""",
    "script": """[p """ + TOUCHE + """] Over the board, you [s tag g1 2.5 TOUCHED] touch your king on purpose. [h] Then you spot [f e1e8] mate in one with the rook. Can you still play it? [q 2 Mate?] No! Touched piece, moved piece. Your king has legal moves, [f g1f1 g1h1] so the king must move. If you had said "I adjust" before touching it, you would be free. Then the rook goes up: [m Re8# mat] [z e8 1.3 2.0] [x impact] checkmate! Follow: one new rule a day.""",
},
"touch_move_1_fr": {   # jumeau FR de touch_move_1 ; T13 B (sans « Tu le savais ? »)
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Roi touché.|Mat quand même ?",
    "voix": """Sur un vrai échiquier, tu touches ton roi exprès. Puis tu vois un mat en un avec la tour. Peux-tu encore le jouer ? Non ! Pièce touchée, pièce jouée. Ton roi a des coups légaux, donc le roi doit bouger. Si tu avais dit « j'adoube » avant de le toucher, tu serais libre. Alors la tour monte : échec et mat ! Abonne-toi : une règle par jour.""",
    "script": """[p """ + TOUCHE + """] Sur un vrai échiquier, tu [s tag g1 2.5 TOUCHÉ] touches ton roi exprès. [h] Puis tu vois [f e1e8] un mat en un avec la tour. Peux-tu encore le jouer ? [q 2 Mat ?] Non ! Pièce touchée, pièce jouée. Ton roi a des coups légaux, [f g1f1 g1h1] donc le roi doit bouger. Si tu avais dit « j'adoube » avant de le toucher, tu serais libre. Alors la tour monte : [m Re8# mat] [z e8 1.3 2.0] [x impact] échec et mat ! Abonne-toi : une règle par jour.""",
},
"pigeon_en_19": {   # Russe : 5.c3 c5?? 6.Qa4+ Nc6 7.Qxe4+ (+4,0) ; coup juste 5…d5 (+0,1) ; réserve n° 3 (FR 1/11, jumeau EN) ; T11 A « Chess Trap #5 » ; vers /try
    "cote": "noirs", "sous_titres": "phrase", "serie": "Chess Trap #5",
    "hook": "White played a quiet move.|What's the threat?",
    "voix": """White just played a quiet pawn move. What does it threaten? The queen can jump out with check, and hit your knight at the same time. Push your other pawn? The queen checks from the side. You block with a knight. But look: now she simply grabs your other knight. A fork! Instead, push the center pawn: now the knight is guarded, and the trick fails. Analyze your own game, free. Trap #6 tomorrow. Follow!""",
    "script": """[p e4 e5 Nf3 Nf6 Nxe5 d6 Nf3 Nxe4] White just [m c3] played a quiet pawn move. What does it threaten? [h] The queen can [f d1a4 a4e8 a4e4] jump out with check, and hit your knight at the same time. [q 1 Threat?] [m c5 gaffe] Push your other pawn? The queen [m Qa4+] checks from the side. You block with a [m Nc6] knight. But look: now she simply [m Qxe4+ brillant] [z e4 1.3 2.0] [x impact] grabs your other knight. A fork! [p e4 e5 Nf3 Nf6 Nxe5 d6 Nf3 Nxe4 c3] Instead, push the [m d5 meilleur] center pawn: now the knight is [f d5e4] guarded, and the trick fails. Analyze your own game, free. Trap #6 tomorrow. Follow!""",
},
"finale_saavedra_1": {   # Saavedra : 1.c7 Rd6+ 2.Kb5 … 5.Kc2 Rd4 6.c8=R! (6.c8=Q Rc4+ 7.Qxc4 pat) 6…Ra4 7.Kb3 Rb4+ 8.Kxb4 (mat en 5, Stockfish) ; T14 B
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Don't make|a queen!",
    "voix": """White to play and win. The pawn runs forward. The rook checks from the side. The king walks up, and the checks keep coming, until the king hides next to his pawn. Now, make a queen? The rook checks right beside her. The queen must take, and Black has no move: stalemate! Follow: a new trick daily. So make a rook instead! The black rook must run, or it's mate in the corner. Now the king attacks it. Black gives one last check, and the king takes the rook. White wins!""",
    "script": """[p """ + SAAVEDRA + """] White to play and win. [h] [m c7] The pawn runs forward. The rook [m Rd6+] checks from the side. The king [m Kb5] walks up, and the checks keep coming, until the king [p """ + SAAVEDRA_CLE + """] hides next to his pawn. Now, [m c8=Q gaffe] make a queen? The rook [m Rc4+] checks right beside her. The queen must [m Qxc4] take, and Black has no move: [s tag a1 2.5 STALEMATE] [x impact] stalemate! Follow: a new trick daily. [p """ + SAAVEDRA_CLE + """] So make a [m c8=R brillant] [z c8 1.3 2.0] rook instead! The black rook must [m Ra4] run, or it's [f c8c1] mate in the corner. Now the king [m Kb3 brillant] attacks it. Black gives one last [m Rb4+] check, and the king takes the [m Kxb4] [x impact] rook. White wins!""",
},
})
QUESTIONS.update({
    "legende_miniature_1": "Follow: one new|trick a day",
    "legende_miniature_1_fr": "Abonne-toi :|un piège par jour",
    "touch_move_1": "Follow: one new|rule a day",
    "touch_move_1_fr": "Abonne-toi :|une règle par jour",
    "pigeon_en_19": "Trap #6 tomorrow|Follow!",
    "finale_saavedra_1": "Follow: a new|trick daily",
})

# 3/11 (exemple demandé par Simon, à itérer) : Smith-Morra, réserve n° 14 ; 6…a6?? 7.Cc7+ Dxc7 8.Fxc7 (+5,0), coup juste 6…e5 (−1,5) ; Stockfish 16 prof. 20
PERSO.update({
"exemple_morra_1": {
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "One pawn move.|Queen gone.",
    "voix": """One natural pawn move, and Black loses the queen. Let's watch. White opens with the king's pawn, Black answers on the side. White gives a pawn right away. Black takes it. Then White offers a second pawn. Black grabs that one too. The knight takes back and jumps into the game. Black builds a solid wall. The bishop comes out. The black knight comes out. And now, the white knight jumps forward. It looks lonely, so Black kicks it with a pawn. Huge mistake! The knight jumps in with check, and it also attacks the rook. A royal fork! The queen has to take the knight. And the bishop takes the queen. White wins the queen for a knight! The problem was the hole next to the black king, guarded only by the queen. Better: push the center pawn and chase the bishop first. Watch the holes next to your king. Follow: one new trap every day.""",
    "script": """[p fen:rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR_w_KQkq_-_0_1] One natural pawn move, and Black loses the queen. [h] Let's watch. White opens with the [m e4] king's pawn, Black answers [m c5] on the side. White gives a [m d4] pawn right away. Black [m cxd4] takes it. Then White offers a [m c3] second pawn. Black grabs [m dxc3] that one too. The knight takes [m Nxc3] back and jumps into the game. Black builds a [m e6] solid wall. The bishop [m Bf4] comes out. The black knight [m Nc6] comes out. And now, the white knight [m Nb5 bizarre] jumps forward. It looks lonely, so Black kicks it [m a6 gaffe] with a pawn. Huge mistake! [q 1 Why?] The knight jumps [m Nc7+ brillant] [z c7 1.3 2.2] in with check, and it also attacks [f c7e8 c7a8] the rook. A royal fork! The queen has to [m Qxc7] take the knight. And the bishop [m Bxc7 brillant] [x impact] takes the queen. [s tag c7 3.0 QUEEN_WON] White wins the queen for a knight! [p e4 c5 d4 cxd4 c3 dxc3 Nxc3 e6 Bf4 Nc6 Nb5] The problem was the hole [f b5c7 b5d6] next to the black king, guarded only by the queen. Better: push the [m e5 meilleur] center pawn and chase [f e5f4] the bishop first. Watch the holes next to your king. Follow: one new trap every day.""",
},
})
QUESTIONS.update({"exemple_morra_1": "Follow: one new|trap every day"})

# 3/11 exemple v2 (Simon : « le plus important c'est le hook du début ») : démarre sur la tension, défi direct ; ouverture non rejouée (Studio : > 70 % partis en 3 s quand on la rejoue)
MORRA_CLE = "fen:r1bqkbnr/pp1p1ppp/2n1p3/1N6/4PB2/8/PP3PPP/R2QKBNR_b_KQkq_-_3_6"
PERSO.update({
"exemple_morra_2": {   # 3/11 v3 (Simon : « dans toutes les vidéos, avant de donner la réponse, on demande de s'abonner »)
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "Kick this knight?|Your queen dies.",
    "voix": """Would you kick this knight? Most players do. Pawn up, the knight looks trapped. Is it safe? Follow for one new trap every day, and watch. It jumps in with check, and it hits the rook too. A royal fork! Your queen has to take it. And the bishop takes your queen. Queen gone, for one knight! The hole next to your king was guarded only by the queen. Better: push the center pawn and hit the bishop first. Would you have seen it?""",
    "script": """[p """ + MORRA_CLE + """] [f b5c7 b5d6] Would you kick this knight? [h] Most players do. Pawn [m a6 gaffe] [z a6 1.35 1.8] up, the knight looks trapped. Is it safe? [q 1 Safe?] Follow for one new trap every day, and watch. It jumps [m Nc7+ brillant] [z c7 1.5 2.4] in with check, and it hits [f c7e8 c7a8] the rook too. A royal fork! Your queen has to [m Qxc7] take it. And the bishop takes [m Bxc7 brillant] [z c7 1.5 2.6] [x impact] your queen. [s tag c7 3.0 QUEEN_GONE] Queen gone, for one knight! [p """ + MORRA_CLE + """] The hole [f b5c7] next to your king was guarded only by the queen. Better: push the [m e5 meilleur] center pawn and hit [f e5f4] the bishop first. Would you have seen it?""",
},
})
QUESTIONS.update({"exemple_morra_2": "Would you|have seen it?"})

# 4/11 (Producteur) : file du Scénariste du 3/11 ; coups vérifiés python-chess + Stockfish 16 (prof. 22) ; « Follow / Abonne-toi » juste avant la révélation (Simon, 3/11)
RETI = "fen:7K/8/k1P5/7p/8/8/8/8_w_-_-_0_1"
SCOTCH_PIEGE = "fen:r1bqk2r/pp2bppp/3p1n2/3Bp1B1/4P3/5N2/PPP2PPP/R2QK2R_w_KQkq_-_1_10"
EVERGREEN = "fen:1r2k1r1/pbppnp1p/1bn2P2/7q/Q7/B1PB1N2/P4PPP/3RR1K1_b_-_-_2_19"
PERSO.update({
"reti_etude_1": {   # Réti 1921 : 1.Kg7 h4 2.Kf6 Kb6 3.Ke5 Kxc6 4.Kf4 h3 5.Kg3 = (0,00 partout) ; 1.c7? / 1.Kh7? perdent (−34) ; 3…h3 4.Kd6 =
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "King too far.|Two pawns.",
    "voix": """White's king is far away. Black's pawn runs to queen, and your pawn is about to fall. Can White still draw? Follow for one new endgame trick every day, and watch. The king steps toward the runner. The pawn runs away. Another step, again diagonally. Black's king goes after your pawn. One more diagonal step! Now the king is near both pawns: if the pawn runs, yours queens too. So Black takes your pawn. But the king is back in the race. The pawn pushes again, and the king catches it. Draw! A diagonal king chases two targets at once.""",
    "script": """[p """ + RETI + """] White's king is far away. [h] Black's pawn [f h5h1] runs to queen, and your pawn [f a6c6] is about to fall. Can White still draw? [q 1 Draw?] Follow for one new endgame trick every day, and watch. The king [m Kg7 brillant] steps toward the runner. The pawn [m h4] runs away. Another step, [m Kf6] again diagonally. Black's king [m Kb6] goes after your pawn. One more [m Ke5 brillant] [z e5 1.3 2.0] diagonal step! Now the king is near [f e5d6 e5f4] both pawns: if the pawn runs, yours queens too. So Black [m Kxc6] takes your pawn. But the king is [m Kf4] back in the race. The pawn [m h3] pushes again, and the king [m Kg3] [x impact] catches it. [s tag g3 2.5 DRAW] Draw! A diagonal king chases two targets at once.""",
},
"reti_etude_1_fr": {   # jumeau FR de reti_etude_1 ; T13 B
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Roi trop loin.|Deux pions.",
    "voix": """Le roi blanc est très loin. Le pion noir file à dame, et ton pion va tomber. Les Blancs peuvent-ils encore faire nulle ? Abonne-toi : une astuce de finale par jour. Le roi avance vers le coureur. Le pion s'enfuit. Encore un pas, en diagonale. Le roi noir attaque ton pion. Encore une diagonale ! Le roi est près des deux pions : si le pion noir avance, le tien fait dame aussi. Alors les Noirs prennent ton pion. Mais le roi revient dans la course. Le pion avance encore, et le roi l'attrape. Nulle ! Un roi en diagonale vise deux cibles à la fois.""",
    "script": """[p """ + RETI + """] Le roi blanc est très loin. [h] Le pion noir [f h5h1] file à dame, et ton pion [f a6c6] va tomber. Les Blancs peuvent-ils encore faire nulle ? [q 1 Nulle ?] Abonne-toi : une astuce de finale par jour. Le roi [m Kg7 brillant] avance vers le coureur. Le pion [m h4] s'enfuit. Encore un pas, [m Kf6] en diagonale. Le roi noir [m Kb6] attaque ton pion. Encore une [m Ke5 brillant] [z e5 1.3 2.0] diagonale ! Le roi est près [f e5d6 e5f4] des deux pions : si le pion noir avance, le tien fait dame aussi. Alors les Noirs [m Kxc6] prennent ton pion. Mais le roi [m Kf4] revient dans la course. Le pion [m h3] avance encore, et le roi [m Kg3] [x impact] l'attrape. [s tag g3 2.5 NULLE] Nulle ! Un roi en diagonale vise deux cibles à la fois.""",
},
"decouverte_cavalier_1": {   # réserve n° 11 (Écossaise, 4 parties Lichess, ~1401) : 10.O-O?? (−4,1) Nxd5 11.Qxd5 Bxg5 12.Nxg5 Qxg5 ; coup juste 10.Bxf6 (+0,7) ; T11 B ; vers /try
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "White castled.|Win a piece!",
    "voix": """White castles. Looks safe: every piece seems protected. But Black wins a piece by force. Can you find it? Follow for one new trap every day, and watch. The knight takes the bishop. The queen takes back. But look: that knight was hiding a bishop! Now bishop takes bishop. The white knight takes back, and then the black queen grabs the knight. Black is a whole piece up! White had to take the knight first. When a knight blocks a bishop, check what it hides. Analyze your own game, free.""",
    "script": """[p """ + SCOTCH_PIEGE + """] White [m O-O gaffe] castles. [h] Looks safe: every piece seems protected. But Black wins a piece by force. Can you find it? [q 1 Find_it?] Follow for one new trap every day, and watch. The knight [m Nxd5 brillant] takes the bishop. The queen [m Qxd5] takes back. But look: that knight was hiding [f e7g5] a bishop! Now bishop [m Bxg5] takes bishop. The white knight [m Nxg5] takes back, and then the black queen [m Qxg5 brillant] [z g5 1.3 2.0] [x impact] grabs the knight. [s tag g5 2.5 +1_PIECE] Black is a whole piece up! [p """ + SCOTCH_PIEGE + """] White had to take [m Bxf6 meilleur] the knight first. When a knight blocks [f e7g5] a bishop, check what it hides. Analyze your own game, free.""",
},
"decouverte_cavalier_1_fr": {   # jumeau FR de decouverte_cavalier_1
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "Les Blancs roquent.|Gagne une pièce !",
    "voix": """Les Blancs roquent. Tout a l'air protégé. Mais les Noirs gagnent une pièce de force. Tu la vois ? Abonne-toi : un piège par jour pour monter ton Elo. Le cavalier prend le fou. La dame reprend. Mais regarde : ce cavalier cachait un fou ! Fou prend fou. Le cavalier blanc reprend, et la dame noire croque le cavalier. Les Noirs ont une pièce de plus ! Il fallait d'abord prendre le cavalier. Quand un cavalier bloque ton fou, regarde ce qu'il cache.""",
    "script": """[p """ + SCOTCH_PIEGE + """] Les Blancs [m O-O gaffe] roquent. [h] Tout a l'air protégé. Mais les Noirs gagnent une pièce de force. Tu la vois ? [q 1 Trouve-la !] Abonne-toi : un piège par jour pour monter ton Elo. Le cavalier [m Nxd5 brillant] prend le fou. La dame [m Qxd5] reprend. Mais regarde : ce cavalier cachait [f e7g5] un fou ! Fou [m Bxg5] prend fou. Le cavalier blanc [m Nxg5] reprend, et la dame noire [m Qxg5 brillant] [z g5 1.3 2.0] [x impact] croque le cavalier. [s tag g5 2.5 +1_PIÈCE] Les Noirs ont une pièce de plus ! [p """ + SCOTCH_PIEGE + """] Il fallait d'abord [m Bxf6 meilleur] prendre le cavalier. Quand un cavalier bloque [f e7g5] ton fou, regarde ce qu'il cache.""",
},
"evergreen_1": {   # Anderssen–Dufresne, Berlin 1852 (partie complète rejouée, légale) : 19…Qxf3? (19…Bd4! tient) 20.Rxe7+ Nxe7 21.Qxd7+ Kxd7 22.Bf5+ (échec double) Ke8 23.Bd7+ Kf8 24.Bxe7# ; menace 20…Qxg2# vérifiée
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "A free knight?|Not quite!",
    "voix": """Black's queen grabs a knight, and threatens mate next move. White is lost? No! Adolf Anderssen, Berlin, 1852, finds a killer idea. Can you see it? Follow for one new trap every day, and watch. Rook takes the knight, check! The knight takes back. Now the queen takes, check! The king has to take her. And now, double check! The king steps back. The same bishop checks again. The king takes one more step. And now the bishop, protected by its partner, takes: checkmate! They call it the Evergreen Game. Would you have sacrificed the queen?""",
    "script": """[p """ + EVERGREEN + """] Black's queen [m Qxf3 gaffe] grabs a knight, [h] and threatens [f f3g2] mate next move. White is lost? No! Adolf Anderssen, Berlin, 1852, finds a killer idea. Can you see it? [q 1 Find_it?] Follow for one new trap every day, and watch. Rook [m Rxe7+ brillant] takes the knight, check! The knight [m Nxe7] takes back. Now the queen [m Qxd7+ brillant] [z d7 1.3 2.0] takes, check! The king has [m Kxd7] to take her. And now, [m Bf5+ brillant] [f f5d7 d1d7] double check! The king [m Ke8] steps back. The same bishop [m Bd7+] checks again. The king takes one more [m Kf8] step. And now the bishop, protected [f a3e7] by its partner, [m Bxe7# mat] [x impact] takes: checkmate! They call it the Evergreen Game. Would you have sacrificed the queen?""",
},
})
QUESTIONS.update({
    "reti_etude_1": "Would you have|found it?",
    "reti_etude_1_fr": "Tu l'aurais|trouvé ?",
    "decouverte_cavalier_1": "Analyze your own|game, free",
    "decouverte_cavalier_1_fr": "Tu l'aurais|vu ?",
    "evergreen_1": "Would you sacrifice|the queen?",
})

# 5/11 (Producteur) : file du Scénariste du 4/11 ; lignes vérifiées python-chess + Stockfish 16 ; « Follow / Abonne-toi » juste avant la révélation (Simon, 3/11)
PERSO.update({
"dame_pion_1": {   # 1.Qd5+ Kb1 2.Qb3+ Ka1 3.Kf6 c1=Q = (0,00 à chaque coup) ; 3.Qxc2 pat (python-chess) ; tous les coups blancs après 2…Ka1 = 0,00
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Queen vs pawn.|Can White win?",
    "voix": """White has a queen. Black has only a pawn, but it queens next move. Can White win? Follow: one new endgame trick every day. Check! The king runs. Check again! It hides in the corner. Now, take the pawn? Stalemate! Black has no legal move. So White brings the king closer instead. But now the pawn queens. Queen against queen: a draw! With a bishop's pawn, the corner saves Black when the enemy king is far.""",
    "script": """[p fen:8/8/6K1/4Q3/8/8/k1p5/8_w_-_-_0_1] [f c2c1] White has a queen. [h] Black has only a pawn, but it queens next move. Can White win? [q 1 Win?] Follow: one new endgame trick every [m Qd5+] day. Check! [m Kb1] The king runs. Check [m Qb3+] again! It hides in the [m Ka1] corner. Now, take the [m Qxc2 gaffe] [z a1 1.3 2.0] pawn? [s tag a1 2.5 STALEMATE] Stalemate! Black has no legal move. [p fen:8/8/6K1/8/8/1Q6/2p5/k7_w_-_-_4_3] So White brings [m Kf6] the king closer instead. But now the pawn [m c1=Q] [x impact] queens. Queen against queen: [s tag c1 2.5 DRAW] a draw! With a bishop's pawn, the corner saves Black when the enemy king is far.""",
},
"dame_pion_1_fr": {   # jumeau FR de dame_pion_1 ; T13 B
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Dame contre pion.|Gagné ?",
    "voix": """Les Blancs ont une dame. Les Noirs n'ont qu'un pion, mais il va faire dame. Les Blancs peuvent-ils gagner ? Abonne-toi : une astuce de finale par jour. Échec ! Le roi fuit. Encore échec ! Il se cache dans le coin. Alors, on prend le pion ? Pat ! Les Noirs n'ont plus aucun coup. Les Blancs rapprochent donc leur roi. Mais le pion fait dame. Dame contre dame : nulle ! Avec un pion de fou, le coin sauve les Noirs quand le roi adverse est loin.""",
    "script": """[p fen:8/8/6K1/4Q3/8/8/k1p5/8_w_-_-_0_1] [f c2c1] Les Blancs ont une dame. [h] Les Noirs n'ont qu'un pion, mais il va faire dame. Les Blancs peuvent-ils gagner ? [q 1 Gagné ?] Abonne-toi : une astuce de finale par [m Qd5+] jour. Échec ! [m Kb1] Le roi fuit. Encore [m Qb3+] échec ! Il se cache [m Ka1] dans le coin. Alors, on prend [m Qxc2 gaffe] [z a1 1.3 2.0] le pion ? [s tag a1 2.5 PAT] Pat ! Les Noirs n'ont plus aucun coup. [p fen:8/8/6K1/8/8/1Q6/2p5/k7_w_-_-_4_3] Les Blancs rapprochent [m Kf6] donc leur roi. Mais le pion [m c1=Q] [x impact] fait dame. Dame contre dame : [s tag c1 2.5 NULLE] nulle ! Avec un pion de fou, le coin sauve les Noirs quand le roi adverse est loin.""",
},
"nimzo_intermezzo_1": {   # réserve n° 17 (Nimzo-Léningrad, 3 parties Lichess) : 7.Fxf6? (−6,0 ; 7.Fd2 +0,35) Bxc3+ 8.bxc3 Qxc3+ 9.Qd2 Qxa1+ 10.Qd1 Qxd1+ 11.Kxd1 gxf6 (−6,0) ; 7…gxf6 = 0,00
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "Don't recapture.|Check first!",
    "voix": """White just took your knight. Take back, and it's equal. But look at that white knight: pinned to the king, and attacked twice. Can you win more? Follow: one new trap every day. The bishop takes, check! The pawn takes back. The queen takes, check, and she hits the rook too. White blocks with the queen. The queen grabs the rook, check! White blocks again. You trade the queens, and the king takes back. Only now, you take back the bishop. A full rook up! Check first, recapture later.""",
    "script": """[p fen:rnb1k2r/pp1p1ppp/4pB2/q7/1bPN4/2N5/PP2PPPP/R2QKB1R_b_KQkq_-_0_7] [f b4e1 a5c3] White just took your knight. [h] Take back, and it's equal. But look at that white knight: pinned to the king, and attacked twice. Can you win more? [q 1 Find_it!] Follow: one new trap every day. The bishop [m Bxc3+ brillant] takes, check! The pawn [m bxc3] takes back. The queen [m Qxc3+ brillant] [z c3 1.3 2.0] takes, check, and she hits [f c3a1 c3e1] the rook too. White blocks [m Qd2] with the queen. The queen [m Qxa1+] [x impact] grabs the rook, check! White [m Qd1] blocks again. You [m Qxd1+] trade the queens, and the king [m Kxd1] takes back. Only now, you take [m gxf6] back the bishop. [s tag f6 2.5 +1_ROOK] A full rook up! Check first, recapture later.""",
},
"nimzo_intermezzo_1_fr": {   # jumeau FR de nimzo_intermezzo_1
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "Ne reprends pas.|Échec d'abord !",
    "voix": """Les Blancs viennent de prendre ton cavalier. Si tu reprends, c'est égal. Mais regarde ce cavalier blanc : cloué sur son roi, et attaqué deux fois. Tu trouves mieux ? Abonne-toi : un piège par jour pour monter ton Elo. Le fou prend, échec ! Le pion reprend. La dame prend, échec, et elle vise aussi la tour. Les Blancs bloquent avec la dame. La dame croque la tour, échec ! Les Blancs bloquent encore. Tu échanges les dames, et le roi reprend. Et seulement maintenant, tu reprends le fou. Une tour de plus ! Échec d'abord, reprise ensuite.""",
    "script": """[p fen:rnb1k2r/pp1p1ppp/4pB2/q7/1bPN4/2N5/PP2PPPP/R2QKB1R_b_KQkq_-_0_7] [f b4e1 a5c3] Les Blancs viennent de prendre ton cavalier. [h] Si tu reprends, c'est égal. Mais regarde ce cavalier blanc : cloué sur son roi, et attaqué deux fois. Tu trouves mieux ? [q 1 Trouve-le !] Abonne-toi : un piège par jour pour monter ton Elo. Le fou [m Bxc3+ brillant] prend, échec ! Le pion [m bxc3] reprend. La dame [m Qxc3+ brillant] [z c3 1.3 2.0] prend, échec, et elle vise [f c3a1 c3e1] aussi la tour. Les Blancs bloquent [m Qd2] avec la dame. La dame [m Qxa1+] [x impact] croque la tour, échec ! Les Blancs [m Qd1] bloquent encore. Tu [m Qxd1+] échanges les dames, et le roi [m Kxd1] reprend. Et seulement maintenant, tu reprends [m gxf6] le fou. [s tag f6 2.5 +1_TOUR] Une tour de plus ! Échec d'abord, reprise ensuite.""",
},
"petrov_cavalier_mat3_1": {   # réserve n° 16 (Petrov, 3 parties Lichess, ~1841) : 7…Ng3+ 8.hxg3 (Kg1 illégal : Fc5) Qh6+ 9.Qh5 Qxh5# (#−3 vérifié) ; vers /try
    "cote": "noirs", "sous_titres": "phrase",
    "hook": "King in the corner.|Mate in 3!",
    "voix": """White just hid his king in the corner. It looks safe. But Black has mate in three. Can you find it? Follow: one new trap every day. The knight jumps in, check! The pawn must take: the bishop guards the other square. The queen slides over, check! White can only block with the queen. The queen takes: checkmate! The far bishop shuts the last door. Analyze your own game, free.""",
    "script": """[p fen:rnb1k2r/ppp2ppp/5q2/2bpN3/4nP2/3B4/PPPP2PP/RNBQ1R1K_b_kq_-_2_7] [s tag h1 2.0 SAFE?] White just hid his king in the corner. [h] It looks safe. But Black has mate in three. Can you find it? [q 1 Find_it?] Follow: one new trap every day. The knight [m Ng3+ brillant] [z g3 1.3 2.0] jumps in, check! The pawn [m hxg3] must take: the bishop [f c5g1] guards the other square. The queen [m Qh6+ brillant] slides over, check! White can only [m Qh5] block with the queen. The queen [m Qxh5# mat] [z h5 1.3 2.0] [x impact] takes: checkmate! The far bishop [f c5g1] shuts the last door. Analyze your own game, free.""",
},
"echange_pions_1": {   # position composée : 1.Rxc7+ Kxc7 2.gxh6 Kd8 3.h7 Ke7 4.h8=Q (#+14 après 1.Rxc7+) ; 1.Rxe6 / 1.Rd6 ≈ 0,00
    "cote": "blancs", "sous_titres": "phrase",
    "hook": "Rook attacked twice.|Don't run!",
    "voix": """Your rook is attacked twice. Grab a pawn? Run away? There is a much stronger idea. Can you find it? Follow: one new idea every day. Trade the rooks, check! The king takes back. Now the pawn takes, and look: the black king is far away. The king runs. The white pawn steps up. The king runs again. Too late: the pawn becomes a queen! Before you trade, count the distance.""",
    "script": """[p fen:8/1kr5/2R1pp1p/6P1/4PP2/8/4K3/8_w_-_-_0_1] [f b7c6 c7c6] Your rook is attacked twice. [h] Grab a pawn? Run away? There is a much stronger idea. Can you find it? [q 1 Find_it?] Follow: one new idea every day. Trade [m Rxc7+ brillant] the rooks, check! The king [m Kxc7] takes back. Now the pawn [m gxh6 brillant] [z h6 1.3 2.0] takes, and look: the black king [f h6h8] is far away. [m Kd8] The king runs. The white pawn [m h7] steps up. The king [m Ke7] runs again. Too late: the pawn [m h8=Q] [x impact] becomes a queen! [s tag h8 2.5 QUEEN] Before you trade, count the distance.""",
},
})
QUESTIONS.update({
    "dame_pion_1": "Would you have|taken the pawn?",
    "dame_pion_1_fr": "Tu aurais pris|le pion ?",
    "nimzo_intermezzo_1": "Would you have|recaptured?",
    "nimzo_intermezzo_1_fr": "Tu aurais|repris ?",
    "petrov_cavalier_mat3_1": "Analyze your own|game, free",
    "echange_pions_1": "Would you have|grabbed the pawn?",
})

# 6/11 (Producteur) : file du Scénariste du 5/11 ; lignes vérifiées python-chess + Stockfish 16 ; « Follow / Abonne-toi » juste avant la révélation (Simon, 3/11)
# E3 de la file (Dragon « dame sans case ») = DÉJÀ FAIT en EN (pigeon_en_17, 1/11) → remplacé par la réserve n° 4 (Scandinave, Qa4?? Nd6+! dégagement puis Bb5+)
import re as _re
def _lu(script):   # texte lu EN = script sans repères (cases dites telles quelles)
    return _re.sub(r"\s+", " ", _re.sub(r"\[[^\]]*\]", "", script)).strip()
DEEPBLUE = "fen:r1bqkb1r/pp1n1ppp/2p1pn2/6N1/3P4/3B1N2/PPP2PPP/R1BQK2R_b_KQkq_-_1_7"
LUCENA = "fen:1K1k4/1P6/8/8/8/8/r7/2R5_w_-_-_0_1"
SCANDI = "fen:r1b1kbnr/ppp1pppp/n7/qN5Q/8/B7/P1PP1PPP/R3KBNR_b_KQkq_-_5_7"
MARSHALL = "fen:r1bqk2r/1p2nppp/p1n1p3/2bpP3/8/2NB1N2/PPP2PPP/R1BQ1RK1_b_kq_-_3_8"
_S = {
"deepblue_g6_1": ("blancs", "Kasparov. Move seven.|h6?",   # Deep Blue – Kasparov, New York, 11/5/1997, partie 6 : 7…h6 8.Nxe6 … 19.c4 1-0 ; Stockfish +1,1 → +4,6 (jamais « mat »)
"""[p """ + DEEPBLUE + """] May 1997: Kasparov against the computer Deep Blue. He plays [m h6 gaffe] h6. [h] See the punishment? [q 1 Find_it?] Follow: one new chess story every day. The knight [m Nxe6 brillant] [z e6 1.3 2.0] takes! The queen [m Qe7] steps aside. White [m O-O] castles, and Black [m fxe6] takes the knight. But his king can't castle now. Bishop [m Bg6+ brillant] check! The king [m Kd8] runs. A bishop [m Bf4] comes out. Black [m b5] pushes, White [m a4] hits back. The bishop [m Bb7] develops. The rook [m Re1] joins. A knight [m Nd5] jumps in. The bishop [m Bg3] steps back. The king [m Kc8] runs again. White [m axb5] opens a file, Black [m cxb5] takes back. The queen [m Qd3] comes in. The bishop [m Bc6] guards. Now, [m Bf5 brillant] [z f5 1.3 2.0] bishop to f5! Black [m exf5] takes, the file opens, and the rook [m Rxe7] [x impact] takes the queen! The bishop [m Bxe7] takes back, the pawn [m c4] pushes, [s tag c8 2.5 1-0] and Kasparov resigned."""),
"finale_lucena_1": ("blancs", "Rook endgame.|Can White win?",   # Lucena : 1.Rd1+ Ke7 2.Rd4 Ra1 3.Kc7 Rc1+ 4.Kb6 Rb1+ 5.Kc6 Rc1+ 6.Kb5 Rb1+ 7.Rb4 Rxb4+ 8.Kxb4 Kd7 9.b8=Q (Stockfish +5 → mat ; une manière de gagner)
"""[p """ + LUCENA + """] [f a2a8] White's pawn is one step from queening, but its own king is in the way. [h] Can White win? [q 1 Win?] Follow: one new endgame trick every day. Rook [m Rd1+ brillant] check, the king [m Ke7] is pushed away. Now the key: the rook [m Rd4 brillant] [z d4 1.3 2.0] goes to the fourth rank. The bridge! Black [m Ra1] waits. The king [m Kc7] walks out. Check [m Rc1+] from behind, the king [m Kb6] steps down. Check [m Rb1+] again, the king [m Kc6] comes up. Check [m Rc1+] once more, the king [m Kb5] goes on. One more [m Rb1+] check, and the rook [m Rb4 brillant] [z b4 1.3 2.0] blocks! The rooks [m Rxb4+] are traded, the king [m Kxb4] takes back. Too late [m Kd7] for Black: the pawn [m b8=Q] [x impact] queens! [s tag b8 2.5 BRIDGE] Build the bridge."""),
"scandi_degagement_1": ("blancs", "King and queen|on one line...",   # réserve n° 4 (Scandinave, 3 parties Lichess, ~1646) : 7…Qa4?? (7…Qb6 −0,5) 8.Nd6+! exd6 9.Bb5+ Qxb5 10.Qxb5+ (+3,7 ; 9…Bd7 10.Bxa4 +3,8) ; vers /try
"""[p """ + SCANDI + """] Black's queen [m Qa4 gaffe] comes to attack your bishop. [h] But look: king and queen [f e8a4] on one diagonal, and only your knight is in the way. Can you see White's move? [q 1 Find_it?] Follow: one new trap every day. Knight [m Nd6+ brillant] [z d6 1.3 2.0] check! It clears the square, and Black [m exd6] takes. Now bishop [m Bb5+ brillant] check, hitting [f b5e8 b5a4] the king and the queen! The queen [m Qxb5] takes, and your queen [m Qxb5+] [x impact] takes back. [s tag b5 2.5 +QUEEN] A queen for a knight and a bishop! Analyze your own game, free."""),
"marshall_grec_1": ("blancs", "Castle?|Greek gift!",   # réserve n° 10 (Sicilienne gambit Marshall, 4 parties Lichess, ~1490) : 8…O-O? (8…Bd7 −0,15) 9.Bxh7+ … 17.Qxg7 (+4,2 → +5,5) ; 11…Re8 empêche le mat : on ne dit pas « mat imparable »
"""[p """ + MARSHALL + """] Black [m O-O gaffe] castles. Looks safe? [h] No knight on f6 guards h7. Find the famous idea! [q 1 Find_it?] Follow: one new trap every day. Bishop [m Bxh7+ brillant] [z h7 1.3 2.0] takes h7, check! The king [m Kxh7] takes it. The knight [m Ng5+ brillant] checks! The king [m Kg8] steps back. The queen [m Qh5] comes, threatening mate. The rook [m Re8] makes room. Queen [m Qh7+] check! The king [m Kf8] runs away. Check [m Qh8+] again! A knight [m Ng8] blocks. The other knight [m Nh7+] checks! The king [m Ke7] steps out. Now the bishop [m Bg5+ brillant] [z d8 1.3 2.0] checks, with the queen behind! The king [m Kd7] hides, the bishop [m Bxd8] [x impact] takes the queen, and the rook [m Rxd8] takes back. [s tag d8 2.5 +QUEEN] Pawn on e5, knight to g5: the sacrifice works."""),
"finale_lucena_1_fr": ("blancs", "Finale de tours.|Gagné ?",   # jumeau FR de finale_lucena_1 ; T13 B
"""[p """ + LUCENA + """] [f a2a8] Le pion blanc va faire dame, mais son propre roi bloque la route. [h] Les Blancs gagnent ? [q 1 Gagné ?] Abonne-toi : une astuce de finale par jour. La tour [m Rd1+ brillant] donne échec, le roi [m Ke7] est repoussé. Le coup clé : la tour [m Rd4 brillant] [z d4 1.3 2.0] va sur la quatrième rangée. C'est le pont ! Les Noirs [m Ra1] attendent. Le roi [m Kc7] sort. Échec [m Rc1+] par derrière, le roi [m Kb6] descend. Encore [m Rb1+] échec, le roi [m Kc6] remonte. Échec [m Rc1+] de nouveau, le roi [m Kb5] continue. Un dernier [m Rb1+] échec, et la tour [m Rb4 brillant] [z b4 1.3 2.0] s'interpose ! Les tours [m Rxb4+] s'échangent, le roi [m Kxb4] reprend. Trop tard [m Kd7] pour les Noirs : le pion [m b8=Q] [x impact] fait dame ! [s tag b8 2.5 LE_PONT] Construis le pont."""),
"scandi_degagement_1_fr": ("blancs", "Roi et dame|sur une ligne...",   # jumeau FR de scandi_degagement_1
"""[p """ + SCANDI + """] La dame noire [m Qa4 gaffe] vient attaquer ton fou. [h] Mais regarde : le roi et la dame [f e8a4] sont sur la même diagonale, et seul ton cavalier gêne. Tu vois le coup des Blancs ? [q 1 Trouve-le !] Abonne-toi : un piège par jour. Cavalier, [m Nd6+ brillant] [z d6 1.3 2.0] échec ! Il libère la case, et les Noirs [m exd6] le prennent. Puis le fou [m Bb5+ brillant] donne échec, et vise [f b5e8 b5a4] aussi la dame ! La dame [m Qxb5] prend, et ta dame [m Qxb5+] [x impact] reprend. [s tag b5 2.5 +DAME] Une dame pour un cavalier et un fou ! Roi et dame sur une ligne ? Cherche l'échec."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "deepblue_g6_1": "Would you take|the knight?",
    "finale_lucena_1": "Could you build|the bridge?",
    "scandi_degagement_1": "Analyze your own|game, free",
    "marshall_grec_1": "Would you sacrifice|the bishop?",
    "finale_lucena_1_fr": "Tu aurais construit|le pont ?",
    "scandi_degagement_1_fr": "Tu l'aurais|vu ?",
})

# 6/11 (Producteur) : coups recalés d'après sorties/minutage/ (écart minimal relevé), même texte lu = voix réutilisée (0 crédit)
PERSO_RECAL = {
    'deepblue_g6_1': "[p fen:r1bqkb1r/pp1n1ppp/2p1pn2/6N1/3P4/3B1N2/PPP2PPP/R1BQK2R_b_KQkq_-_1_7] May 1997: Kasparov against the computer Deep Blue. He plays [m h6 gaffe] h6. [h] See the punishment? [q 1 Find_it?] Follow: one new chess story every day. The knight [m Nxe6 brillant] [z e6 1.3 2.0] takes! The queen [m Qe7] steps aside. [m O-O] White castles, and Black [m fxe6] takes the knight. But his king can't castle now. Bishop [m Bg6+ brillant] check! The king [m Kd8] runs. A bishop [m Bf4] comes out. [m b5] Black pushes, White [m a4] hits back. The bishop [m Bb7] develops. The rook [m Re1] joins. A knight [m Nd5] jumps in. The bishop [m Bg3] steps back. The king [m Kc8] runs again. White [m axb5] opens a file, Black [m cxb5] takes back. The queen [m Qd3] comes in. The bishop [m Bc6] guards. Now, [m Bf5 brillant] [z f5 1.3 2.0] bishop to f5! Black [m exf5] takes, the file opens, and the rook [m Rxe7] [x impact] takes the queen! The bishop [m Bxe7] takes back, the pawn [m c4] pushes, [s tag c8 2.5 1-0] and Kasparov resigned.",   # écart min estimé 1.34 s
    'finale_lucena_1': "[p fen:1K1k4/1P6/8/8/8/8/r7/2R5_w_-_-_0_1] [f a2a8] White's pawn is one step from queening, but its own king is in the way. [h] Can White win? [q 1 Win?] Follow: one new endgame trick every day. [m Rd1+ brillant] Rook check, the king [m Ke7] is pushed away. Now the key: the rook [m Rd4 brillant] [z d4 1.3 2.0] goes to the fourth rank. The bridge! Black [m Ra1] waits. The king [m Kc7] walks out. Check [m Rc1+] from behind, the king [m Kb6] steps down. [m Rb1+] Check again, the king [m Kc6] comes up. Check [m Rc1+] once more, the king [m Kb5] goes on. One [m Rb1+] more check, and the rook [m Rb4 brillant] [z b4 1.3 2.0] blocks! The [m Rxb4+] rooks are traded, the king [m Kxb4] takes back. Too late [m Kd7] for Black: the pawn [m b8=Q] [x impact] queens! [s tag b8 2.5 BRIDGE] Build the bridge.",   # écart min estimé 1.30 s
    'scandi_degagement_1': "[p fen:r1b1kbnr/ppp1pppp/n7/qN5Q/8/B7/P1PP1PPP/R3KBNR_b_KQkq_-_5_7] Black's queen [m Qa4 gaffe] comes to attack your bishop. [h] But look: king and queen [f e8a4] on one diagonal, and only your knight is in the way. Can you see White's move? [q 1 Find_it?] Follow: one new trap every day. [m Nd6+ brillant] [z d6 1.3 2.0] Knight check! It clears the square, and [m exd6] Black takes. Now bishop check, [m Bb5+ brillant] hitting [f b5e8 b5a4] the king and the queen! The queen [m Qxb5] takes, and your queen takes back. [s tag b5 2.5 +QUEEN] [m Qxb5+] [x impact] A queen for a knight and a bishop! Analyze your own game, free.",   # écart min estimé 2.55 s
    'marshall_grec_1': '[p fen:r1bqk2r/1p2nppp/p1n1p3/2bpP3/8/2NB1N2/PPP2PPP/R1BQ1RK1_b_kq_-_3_8] Black [m O-O gaffe] castles. Looks safe? [h] No knight on f6 guards h7. Find the famous idea! [q 1 Find_it?] Follow: one new trap every day. Bishop [m Bxh7+ brillant] [z h7 1.3 2.0] takes h7, check! The king [m Kxh7] takes it. The knight [m Ng5+ brillant] checks! The king [m Kg8] steps back. The queen [m Qh5] comes, threatening mate. The rook [m Re8] makes room. Queen [m Qh7+] check! The king [m Kf8] runs away. Check [m Qh8+] again! A knight [m Ng8] blocks. The other knight [m Nh7+] checks! The king [m Ke7] steps out. Now the bishop [m Bg5+ brillant] [z d8 1.3 2.0] checks, with the queen behind! [m Kd7] The king hides, the bishop [m Bxd8] [x impact] takes the queen, and the rook [m Rxd8] takes back. [s tag d8 2.5 +QUEEN] Pawn on e5, knight to g5: the sacrifice works.',   # écart min estimé 1.48 s
    'scandi_degagement_1_fr': "[p fen:r1b1kbnr/ppp1pppp/n7/qN5Q/8/B7/P1PP1PPP/R3KBNR_b_KQkq_-_5_7] La dame noire [m Qa4 gaffe] vient attaquer ton fou. [h] Mais regarde : le roi et la dame [f e8a4] sont sur la même diagonale, et seul ton cavalier gêne. Tu vois le coup des Blancs ? [q 1 Trouve-le !] Abonne-toi : un piège par jour. Cavalier, [m Nd6+ brillant] [z d6 1.3 2.0] échec ! Il libère la case, et les [m exd6] Noirs le prennent. Puis le fou donne [m Bb5+ brillant] échec, et vise [f b5e8 b5a4] aussi la dame ! [m Qxb5] La dame prend, et ta dame reprend. [s tag b5 2.5 +DAME] [m Qxb5+] [x impact] Une dame pour un cavalier et un fou ! Roi et dame sur une ligne ? Cherche l'échec.",   # écart min estimé 2.98 s
}
for _k, _sc in PERSO_RECAL.items(): PERSO[_k]['script'] = _sc

# 7/11 (Producteur) : file du Scénariste du 6/11 ; lignes vérifiées python-chess + Stockfish 16 (prof. 20) ; « Follow / Abonne-toi » juste avant la révélation (Simon, 3/11)
PERCEE = "fen:7k/ppp5/8/PPP5/8/8/8/K7_w_-_-_0_1"
LASKER = "fen:r4rk1/1b2bppp/ppq1pn2/2ppB2N/5P2/1P1BP3/P1PPQ1PP/R4RK1_b_-_-_1_14"
STANLEY = "fen:r1b1k1nr/pppp1pQ1/8/2bNp2p/2BnP2q/7N/PPPP2PP/R1BK3R_w_kq_-_3_9"
MAUVAIS_FOU = "fen:7k/8/5K2/7P/8/3B4/8/8_w_-_-_0_1"
_S = {
"percee_3v3_1": ("blancs", "Three pawns each.|One push wins.",   # 1.b6! axb6 2.c6! bxc6 3.a6 b5 4.a7 b4 5.a8=Q ; Stockfish : 1.b6 +5,6/+7 ; 1.a6 −6,9 ; 1.c6 −6,3
"""[p """ + PERCEE + """] [f b5b6 a5a6 c5c6] Three pawns against three, and both kings are far away. [h] White to move: one push wins, the others lose. Can you find it? [q 1 Which_one?] Follow: one new endgame trick every day. Pawn to [m b6 brillant] [z b6 1.3 2.0] b6! If Black takes with the [m axb6] a-pawn, then the c-pawn jumps [m c6 brillant] to c6! Black has to [m bxc6] take again, but now nothing can stop the a-pawn. It runs [m a6] to a6. Black's pawn [m b5] runs too, one step slow. The [m a7] pawn reaches a7. One more [m b4] step for Black, and the a-pawn [m a8=Q] [x impact] [z a8 1.3 2.0] queens! [s tag a8 2.5 QUEEN] Give two pawns to free one."""),
"lasker_bauer_1": ("blancs", "Lasker, 1889.|Two bishops. Gone.",   # Lasker – Bauer, Amsterdam 1889 (Wikipédia) : 14…Nxh5 15.Bxh7+ … 23.Qxb7 (1–0 au 38e) ; Stockfish +1,7 → +4,5 → +5,1 ; jamais « mat » ni « coup fatal »
"""[p """ + LASKER + """] [f h5f6] Amsterdam, 1889. Lasker offers a knight on h5, [h] and Black [m Nxh5 gaffe] takes it. Can you see White's reply? [q 1 Find_it?] Follow: one new chess story every day. Bishop [m Bxh7+ brillant] [z h7 1.3 2.0] takes h7, check! The king [m Kxh7] takes it. The queen takes [m Qxh5+] the knight, check. The king [m Kg8] steps back, and the second bishop [m Bxg7 brillant] [z g7 1.3 2.0] takes g7! The king [m Kxg7] takes again, and the queen gives [m Qg4+] check. The king hides [m Kh7] in the corner. Now the rook [m Rf3] swings to f3. Black [m e5] pushes a pawn, and the rook [m Rh3+] slides to h3, check! Black blocks [m Qh6] with the queen, and the rook [m Rxh6+] [x impact] takes her with check. The king [m Kxh6] takes back. Then the queen [m Qd7] [f d7b7 d7e7] forks two bishops. Black [m Bf6] saves one, and the queen takes [m Qxb7] the other. [s tag b7 2.5 1-0] Lasker wins."""),
"vienne_stanley_1": ("blancs", "Free rook.|Take it?",   # réserve n° 19 (Vienne, Stanley, 2 parties Lichess ~1740) : 9.Qxh8?? (9.c3 +4,2) Qg4+ 10.Ke1 Nxc2+ 11.Kf1 Qd1# ; après Qg4+ deux réponses (Ke1, Be2), les deux perdent
"""[p """ + STANLEY + """] [f g7h8] White to move. A rook on h8 has no defender. [h] Should he take it? [q 1 Take_it?] Follow: one new trap every day. He [m Qxh8 gaffe] takes. Queen check [m Qg4+ brillant] [z g4 1.3 2.0] on g4! White has two replies, and both lose. The king [m Ke1] goes to e1. Now the knight [m Nxc2+ brillant] [f c2e1 c2a1] takes c2, check, and forks the rook. The king [m Kf1] runs to f1, and the queen [m Qd1# mat] [x impact] [z d1 1.3 2.0] goes to d1. Checkmate! [s tag d1 2.5 MATE] Analyze your own game, free."""),
"fou_mauvaise_couleur_1": ("blancs", "Bishop and pawn up.|Can White win?",   # fou de mauvaise couleur + pion de tour (théorie classique, « Wrong rook pawn ») : 1.h6 Kg8 2.Bf5 Kh8 3.Bg6 Kg8 4.h7+ Kh8 5.Kf7 pat ; Stockfish ≈ 0,0 partout
"""[p """ + MAUVAIS_FOU + """] White has an extra bishop and a pawn. Black has only a king. [h] Can White win? [q 1 Win?] Follow: one new endgame trick every day. No! The pawn [m h6] marches up. The black king [m Kg8] steps out of the corner. The bishop [m Bf5] comes closer, and the king [m Kh8] goes back. The bishop [m Bg6] tries again, so the king [m Kg8] steps out again. [m h7+] Pawn to h7, check! The king [m Kh8] hides in the corner. And now the white king steps [m Kf7] [z h8 1.3 2.0] closer: stalemate! [s tag h8 2.5 DRAW] The bishop can never control that dark corner square. Check your bishop's colour before you trade."""),
"lasker_bauer_1_fr": ("blancs", "Lasker, 1889.|Deux fous donnés.",   # jumeau FR de lasker_bauer_1
"""[p """ + LASKER + """] [f h5f6] Amsterdam, 1889. Lasker offre un cavalier en h5, [h] et les Noirs [m Nxh5 gaffe] le prennent. Tu vois la réponse des Blancs ? [q 1 Trouve-la !] Abonne-toi : une histoire d'échecs par jour. Le fou [m Bxh7+ brillant] [z h7 1.3 2.0] prend h7, échec ! Le roi [m Kxh7] le prend. La dame prend [m Qxh5+] le cavalier, échec. Le roi [m Kg8] recule, et le deuxième fou [m Bxg7 brillant] [z g7 1.3 2.0] prend g7 ! Le roi [m Kxg7] prend encore, et la dame donne [m Qg4+] échec. Le roi se [m Kh7] cache. Puis la tour [m Rf3] passe en f3. Les Noirs [m e5] poussent un pion, et la tour glisse [m Rh3+] en h3, échec ! Les Noirs bloquent [m Qh6] avec la dame, et la tour la [m Rxh6+] [x impact] prend, avec échec. Le roi [m Kxh6] reprend. Enfin la dame [m Qd7] [f d7b7 d7e7] fourche deux fous. Les Noirs [m Bf6] en sauvent un, et la dame prend [m Qxb7] l'autre. [s tag b7 2.5 1-0] Lasker gagne."""),
"percee_3v3_1_fr": ("blancs", "Trois pions chacun.|Un seul gagne.",   # jumeau FR de percee_3v3_1 ; T13 B
"""[p """ + PERCEE + """] [f b5b6 a5a6 c5c6] Trois pions contre trois, et les deux rois sont loin. [h] Aux Blancs de jouer : un seul coup gagne, les autres perdent. Tu le trouves ? [q 1 Lequel ?] Abonne-toi : une astuce de finale par jour. Le pion en [m b6 brillant] [z b6 1.3 2.0] b6 ! Si les Noirs prennent avec le [m axb6] pion a, alors le pion c saute [m c6 brillant] en c6 ! Les Noirs doivent [m bxc6] reprendre, mais plus rien n'arrête le pion a. Il file [m a6] en a6. Le pion noir [m b5] court aussi, trop tard. Le [m a7] pion arrive en a7. Encore un [m b4] pas pour les Noirs, et le pion a [m a8=Q] [x impact] [z a8 1.3 2.0] devient dame ! [s tag a8 2.5 DAME] Donne deux pions pour en libérer un."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "percee_3v3_1": "Would you have|found b6?",
    "lasker_bauer_1": "Would you sacrifice|both bishops?",
    "vienne_stanley_1": "Analyze your own|game, free",
    "fou_mauvaise_couleur_1": "Did you know|this draw?",
    "lasker_bauer_1_fr": "Tu aurais sacrifié|les deux fous ?",
    "percee_3v3_1_fr": "Tu aurais trouvé|b6 ?",
})

# 8/11 (Producteur) : file du Scénariste du 7/11 ; lignes vérifiées python-chess + Stockfish 16 (prof. 20-22) ; « Follow / Abonne-toi » juste avant la révélation (Simon, 3/11)
# E3 remplacé : Kieninger déjà fait en EN (pigeon_en_12, 29/10, vu par deja_fait.py --verifier) → réserve n° 20 (Bishop's Opening, prise en passant à la découverte, 2 parties Lichess ~1874)
# Rotlewi : 22.g3 n'enferme PAS la dame (22…Qe7 possible, −3,5) → « attaquée », jamais « piégée »
SHORT = "fen:4rrk1/1bpR1p1p/1pq1pQp1/p3P3/P1PR4/5N1P/2P2PP1/6K1_w_-_-_4_30"
SICIL = "fen:r2qkb1r/pp2pppp/3p1n2/1Bp1n3/4P1b1/2P2N2/PP1P1PPP/RNBQR1K1_b_kq_-_2_7"
PASSANT = "fen:r1bq1b1r/pppp1kpp/2n5/4P1N1/6n1/2Pp4/PP3PPP/RNBQK2R_b_KQ_-_2_8"
ROTLEWI = "fen:2rr2k1/1b3ppp/pb2p3/1p2P3/1P2BPnq/P1N5/1B2Q1PP/R4R1K_w_-_-_5_22"
_S = {
"short_timman_1": ("blancs", "Queen and rooks in.|What's missing?",   # Short – Timman, Tilburg 1991 : 30.h4 … 35.Kh6 (abandon) ; Stockfish +3,6 → mat en 8 après 33.Kf4 → Qg7# menacé
"""[p """ + SHORT + """] [f f6g7] Tilburg, 1991. White's queen and two rooks are already at Black's king, [h] but one piece is missing: the king itself. Can it join the attack? [q 1 Your_plan?] New story every day. Follow to get tomorrow's. The pawn [m h4] goes to h4, and Black [m h5] answers. Now the king walks to [m Kh2] h2. Black just moves [m Rc8] a rook. The king goes [m Kg3] to g3, and the rook [m Rce8] goes back. King [m Kf4 brillant] to f4! The bishop [m Bc8] retreats. And the king steps [m Kg5 brillant] [z g5 1.3 2.0] to g5, right into the enemy camp! Black [m Bxd7] takes a rook, and the king goes [m Kh6 brillant] [z h6 1.3 2.0] to h6. [f f6g7] Queen to g7 will be mate, [s tag g7 2.5 1-0] and Black resigns. Sometimes your king is your best attacker."""),
"sicilienne_dame_1": ("blancs", "Queen attacked.|Ignore it!",   # réserve n° 12 (Old Sicilian, 4 parties Lichess ~1776) : 7…Nfd7?? (7…Bd7 +0,7) 8.Nxe5! (+4,8 ; 8.d4 +0,6) … 11.Rxd1+ (+5,1)
"""[p """ + SICIL + """] [f b5e8] Sicilian. Bishop check, and Black blocks [m Nfd7 gaffe] with the knight. [h] [f b5e8] Now that knight is pinned. But White's knight is pinned too, [f g4d1] against his queen. White to move: what now? [q 1 Your_move?] Follow: one new trap every day. Knight [m Nxe5 brillant] [z e5 1.3 2.0] takes e5! His queen hangs, but who cares? Black [m Bxd1] takes her. Bishop [m Bxd7+ brillant] takes d7, check! The queen [m Qxd7] takes it. The knight takes [m Nxd7] the queen, and the king takes [m Kxd7] the knight. Now the rook [m Rxd1+] [x impact] [z d1 1.3 2.0] takes the bishop, with check. [s tag d1 2.5 +3] White gave a queen, and ends a piece up. A pinned piece defends nothing."""),
"passant_decouverte_1": ("blancs", "King in check.|Hide in the corner?",   # réserve n° 20 (Bishop's Opening, 2 parties Lichess, puzzle ~1874) : 8…Kg8?? (8…Ke8 −0,2) 9.Qb3+ d5 (seul coup) 10.exd6+ e.p. Be6 (seul coup) 11.Qxe6# ; T18 ton imagé
"""[p """ + PASSANT + """] [f g5f7] The black king is in check from the knight. [h] The corner looks like the safest room. Should he hide there? [q 1 Hide_there?] One new trap a day. Follow so you don't miss it. The king runs [m Kg8 gaffe] to the corner. It's a dead end! The queen [m Qb3+ brillant] [z b3 1.3 2.0] checks on the long diagonal. Only one shield: the pawn [m d5] jumps two squares. And now, magic: the pawn takes [m exd6+ brillant] [z d6 1.3 2.0] en passant, and the queen's check is back! The bishop [m Be6] is the last shield, and the queen [m Qxe6# mat] [x impact] [z e6 1.3 2.0] eats it. Checkmate! [s tag e6 2.5 MATE] [p """ + PASSANT + """] The safe door was the king [m Ke8 meilleur] to e8. Analyze your own game, free."""),
"rotlewi_rubinstein_1": ("noirs", "Queen attacked.|Save her?",   # Rotlewi – Rubinstein, Lodz 1907 (Wikipédia) : 22.g3 Rxc3! 23.gxh4 Rd2!! 24.Qxd2 Bxe4+ 25.Qg2 Rh3 0-1 ; Stockfish −4,4 → −6,1 → mat en 3 (Noirs)
"""[p """ + ROTLEWI + """] Lodz, 1907. White pushes [m g3 gaffe] [z h4 1.3 2.0] the pawn and attacks the black queen. [h] Rubinstein does not save her. What does he play? [q 1 Your_move?] Follow: one new chess story every day. Rook [m Rxc3 brillant] takes c3! [f b6g1 b7h1] Both bishops now aim at the white king. White [m gxh4] takes the queen. The other rook goes [m Rd2 brillant] [z d2 1.3 2.0] to d2! The queen [m Qxd2] takes it, and the bishop takes [m Bxe4+] e4, check. The [m Qg2] queen blocks, and the last rook jumps [m Rh3 brillant] [x impact] [z h3 1.3 2.0] to h3. [s tag h3 2.5 0-1] Mate is coming, and White resigns. A queen is only a piece: count the checks."""),
"short_timman_1_fr": ("blancs", "Dame et tours en place.|Qui manque ?",   # jumeau FR de short_timman_1
"""[p """ + SHORT + """] [f f6g7] Tilburg, 1991. La dame et les deux tours blanches sont déjà chez le roi noir, [h] mais il manque une pièce : le roi blanc. Peut-il rejoindre l'attaque ? [q 1 Ton_plan ?] Abonne-toi : une histoire d'échecs par jour. Le pion [m h4] va en h4, et les Noirs [m h5] répondent. Puis le roi [m Kh2] monte en h2. Les [m Rc8] Noirs bougent une tour. Le [m Kg3] roi va en g3, et la [m Rce8] tour revient. Roi en [m Kf4 brillant] f4 ! Le fou [m Bc8] recule. Et le roi file [m Kg5 brillant] [z g5 1.3 2.0] en g5, en plein camp ennemi ! Les Noirs [m Bxd7] prennent une tour, et le roi va [m Kh6 brillant] [z h6 1.3 2.0] en h6. [f f6g7] La dame en g7 fera mat, [s tag g7 2.5 1-0] et les Noirs abandonnent. Parfois, le meilleur attaquant, c'est ton roi."""),
"rotlewi_rubinstein_1_fr": ("noirs", "Dame attaquée.|Tu la sauves ?",   # jumeau FR de rotlewi_rubinstein_1
"""[p """ + ROTLEWI + """] Lodz, 1907. Les Blancs poussent [m g3 gaffe] [z h4 1.3 2.0] le pion et attaquent la dame noire. [h] Rubinstein ne la sauve pas. Que joue-t-il ? [q 1 Ton_coup ?] Abonne-toi : une histoire d'échecs par jour. La tour [m Rxc3 brillant] prend c3 ! [f b6g1 b7h1] Les deux fous visent le roi blanc. Les Blancs [m gxh4] prennent la dame. L'autre tour va [m Rd2 brillant] [z d2 1.3 2.0] en d2 ! La dame [m Qxd2] la prend, et le fou prend [m Bxe4+] e4, échec. La dame [m Qg2] s'interpose, et la dernière tour [m Rh3 brillant] [x impact] [z h3 1.3 2.0] saute en h3. [s tag h3 2.5 0-1] Le mat arrive, et les Blancs abandonnent. Une dame, ce n'est qu'une pièce : compte les échecs."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "short_timman_1": "Would you walk|your king up?",
    "sicilienne_dame_1": "Would you have|saved your queen?",
    "passant_decouverte_1": "Analyze your own|game, free",
    "rotlewi_rubinstein_1": "Would you give|the queen?",
    "short_timman_1_fr": "Tu aurais fait|marcher ton roi ?",
    "rotlewi_rubinstein_1_fr": "Tu aurais donné|la dame ?",
})

# 9/11 (Producteur) : file du Scénariste du 8/11 ; lignes vérifiées python-chess + Stockfish 16 (prof. 20-28) ; « Follow / Abonne-toi » juste avant la révélation (Simon, 3/11)
# Looks variés (bois, mono, papier, ardoise, émeraude, corail) ; E2 = T23-muet (sans voix, Simon 8/11 : test du lundi) ; E4 avancé à 17 h, E2 à 21 h
CAV2 = "fen:kN1K4/p7/8/8/5N2/8/8/8_w_-_-_0_1"
OPPO = "fen:8/4k3/8/5K2/3P4/8/8/8_w_-_-_0_1"
ALBIN = "fen:rnbqk1nr/ppp2ppp/8/4P3/1bP5/4p3/PP1B1PPP/RN1QKBNR_w_KQkq_-_0_6"
RETI = "fen:rnb1kb1r/pp3ppp/2p2n2/4q3/4N3/3Q4/PPPB1PPP/2KR1BNR_b_kq_-_1_8"
_S = {
"deux_cavaliers_1": ("blancs", "Two knights.|Mate in 4?",   # composée : 1.Kc7 a5 2.Nc6 a4 3.Nd5 a3 4.Nb6# ; mat en 4 (recherche exhaustive + Stockfish 16) ; sans le pion, 3…pat (python-chess)
"""[p """ + CAV2 + """] Two knights alone can't force checkmate. [h] But here, Black has a pawn! White to move: mate in four. Can you find it? [q 1 Mate_in_4?] New puzzle every day. Follow to get tomorrow's. King to [m Kc7 brillant] [z c7 1.3 2.0] c7! A quiet move: the king takes away b7 and b8. The pawn [m a5] runs, and the knight jumps to [m Nc6] c6. The pawn runs [m a4] again. Now the other knight jumps [m Nd5] to d5. Without that pawn, this would be stalemate! But Black must [m a3] push it, and the knight lands on [m Nb6# mat] [x impact] [z b6 1.4 2.0] b6: checkmate! [s tag a8 2.5 MATE] The pawn gave White the extra move."""),
"opposition_ke5_1": ("blancs", "King and pawn.|One move wins.",   # composée : 1.Ke5! (mat en 17, Stockfish 16 prof. 32) ; Kg6, Kg5, Kg4, Kf4, Ke4, d5 = nulle (0,00 à +0,03) ; 1.d5 Kd6 0,00 ; T23-muet
"""[p """ + OPPO + """] King and pawn against king. [h] White to move. Only one move wins. Which one? [q 2 Find_it!] Follow: one new endgame every day. King to [m Ke5 brillant] [z e5 1.3 2.0] e5! Kings face to face: the opposition. Black steps [m Kd7] aside. The white king walks in [m Kd5] front of the pawn. Black waits [m Ke7] on e7. The king goes [m Kc6 brillant] to c6. Black comes [m Ke6] back. Now the pawn [m d5+] runs, with check. The king steps [m Ke5] away. The pawn goes [m d6] to d6. The king is [m Ke4] too far. The pawn goes [m d7] to d7. One last step, [m Kd3] but it's too late. The pawn [m d8=Q+] [x impact] [z d8 1.3 2.0] queens! [s tag d8 2.5 QUEEN] [p """ + OPPO + """] Push the pawn [m d5 erreur] first? The king blocks [m Kd6] it: draw. [s tag d6 2.5 DRAW] King first, pawn second."""),
"lasker_albin_1": ("blancs", "Free bishop?|Look first!",   # Albin, piège de Lasker : 6.Bxb4?? exf2+ 7.Ke2 fxg1=N+ 8.Ke1 Qh4+ 9.Kd2 Nc6 10.Qe1 Qxe1+ 11.Kxe1 Nxb4 ; Stockfish 16 : −0,1 → −6,0 ; fxg1=Q ne fait pas échec (python-chess) ; 6.fxe3 −0,1 ; T18 ton imagé
"""[p """ + ALBIN + """] [f d2b4] Albin Countergambit. Black's bishop on b4 is attacked, and nothing defends it. [h] Should White take it? [q 1 Take_it?] One new trap a day. Follow so you don't miss it. White grabs [m Bxb4 gaffe] the candy. The pawn takes [m exf2+ brillant] f2, check! The king steps to [m Ke2] e2, and the pawn becomes a [m fxg1=N+ brillant] [z g1 1.4 2.2] knight, with check! A queen would give no check here. The king runs [m Ke1] back, and the queen jumps out [m Qh4+] with check. The king goes [m Kd2] to d2, and the other knight [m Nc6] hits [f c6b4] the bishop. White offers [m Qe1] a queen trade. Black [m Qxe1+] takes, with check. The king [m Kxe1] takes back, and the knight grabs the [m Nxb4] [x impact] [z b4 1.3 2.0] bishop. [s tag b4 2.5 BLACK_WINS] Black is winning. [p """ + ALBIN + """] Better: take the [m fxe3 meilleur] pawn first. Analyze your own game, free."""),
"reti_tartakower_1": ("blancs", "Queen sacrifice.|Mate in 3.",   # Réti – Tartakower, Vienne 1910 (Edward Winter, chesshistory.com) : 8…Nxe4 9.Qd8+ Kxd8 10.Bg5++ Kc7 11.Bd8# ; Stockfish 16 mat en 3 ; 10…Ke8 11.Rd8#
"""[p """ + RETI + """] Vienna, 1910. Réti plays White, and Black grabs [m Nxe4 gaffe] a knight. [h] White to move: mate in three. Can you find it? [q 1 Mate_in_3?] New story every day. Follow to get tomorrow's. Queen to [m Qd8+ brillant] [z d8 1.4 2.0] d8, check! The king must [m Kxd8] take her. Bishop to [m Bg5+ brillant] g5: [f g5d8 d1d8] double check! The king steps [m Kc7] to c7, and the bishop goes [m Bd8# mat] [x impact] [z d8 1.4 2.0] to d8: checkmate! [s tag c7 2.5 1-0] A queen sacrifice, and a mate with a bishop. Against a double check, only the king can move."""),
"deux_cavaliers_1_fr": ("blancs", "Deux cavaliers.|Mat en 4 ?",   # jumeau FR de deux_cavaliers_1
"""[p """ + CAV2 + """] Deux cavaliers seuls ne peuvent pas forcer le mat. [h] Mais ici, les Noirs ont un pion ! Aux Blancs de jouer : mat en quatre. Tu trouves ? [q 1 Mat_en_4 ?] Abonne-toi : un défi d'échecs par jour. Le roi va [m Kc7 brillant] [z c7 1.3 2.0] en c7 ! Un coup calme : il prend les cases b7 et b8. Le pion [m a5] avance, et le cavalier saute [m Nc6] en c6. Le pion avance [m a4] encore. Puis l'autre cavalier saute [m Nd5] en d5. Sans ce pion, ce serait pat ! Mais les Noirs doivent [m a3] le pousser, et le cavalier arrive [m Nb6# mat] [x impact] [z b6 1.4 2.0] en b6 : échec et mat ! [s tag a8 2.5 MAT] Le pion a donné aux Blancs le temps qui manquait."""),
"opposition_ke5_1_fr": ("blancs", "Roi et pion.|Un seul coup gagne.",   # jumeau FR de opposition_ke5_1 (avec voix)
"""[p """ + OPPO + """] Roi et pion contre roi. [h] Aux Blancs de jouer, et un seul coup gagne. Lequel ? [q 1 Trouve-le !] Abonne-toi : un défi d'échecs par jour. Le roi va [m Ke5 brillant] [z e5 1.3 2.0] en e5 ! Les rois face à face : l'opposition. Les Noirs [m Kd7] s'écartent. Le roi blanc passe devant [m Kd5] le pion. Les Noirs attendent [m Ke7] en e7. Le roi va [m Kc6 brillant] en c6. Les Noirs [m Ke6] reviennent. Le pion file, [m d5+] avec échec. Le roi noir [m Ke5] s'écarte. Le pion va [m d6] en d6. Le roi [m Ke4] est trop loin. Le pion va [m d7] en d7. Un dernier pas, [m Kd3] mais c'est trop tard. Le pion devient [m d8=Q+] [x impact] [z d8 1.3 2.0] dame ! [s tag d8 2.5 DAME] [p """ + OPPO + """] Pousser le pion [m d5 erreur] d'abord ? Le roi noir le [m Kd6] bloque : nulle. [s tag d6 2.5 NULLE] Le roi d'abord, le pion ensuite."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "deux_cavaliers_1": "Would you have|found Kc7?",
    "opposition_ke5_1": "Would you have|found Ke5?",
    "lasker_albin_1": "Analyze your own|game, free",
    "reti_tartakower_1": "Would you give|the queen?",
    "deux_cavaliers_1_fr": "Tu aurais trouvé|Rc7 ?",
    "opposition_ke5_1_fr": "Tu aurais trouvé|Re5 ?",
})

# 10/11 (Producteur) : file du Scénariste du 9/11 ; lignes revérifiées python-chess + Stockfish 16 (prof. 22) ; « Follow / Abonne-toi » juste avant la révélation (Simon, 3/11)
# E1 émeraude + T22, E2 ardoise T24-boucle, E3 bois vers /try, E4 papier + T22 ; F1 corail, F2 mono
DPE6 = "fen:k7/3p2p1/8/3PP3/8/8/7K/8_w_-_-_0_1"
COURSE = "fen:7k/1p4p1/8/3P4/6P1/8/7K/8_w_-_-_0_1"
KRAUSE = "fen:rnb1k2r/pp3ppp/1q2pn2/2bP2B1/8/5N2/PPP2PPP/RN1QKB1R_w_KQkq_-_1_7"
KASPA = "fen:b2r3r/k4p1p/p2q1np1/NppP4/3p1Q2/P4PPB/1PP4P/1K1RR3_w_-_-_1_24"
_S = {
"deux_pions_e6_1": ("blancs", "Push or|sacrifice?",   # composée : 1.e6! seul gain (Stockfish 16 prof. 22 : +34,9 ; d6, Kg3, Kh3, Kg2 0,00 ; Kh1, Kg1 −0,02) ; ligne 1.e6 dxe6 2.dxe6 g5 3.Kg3 Kb7 4.e7 Kc7 5.e8=Q
"""[p """ + DPE6 + """] Two pawns each, and the kings are far away. [h] White to move: only one move wins. Which one? [q 2 Find_it!] Follow for one new puzzle every day. Pawn to [m e6 brillant] [z e6 1.3 2.0] e6! Black [m dxe6] takes the pawn. And White takes [m dxe6] back: now this pawn is free. The black pawn [m g5] runs too, but the white king [m Kg3] stops it. The black king [m Kb7] hurries, but it is too far. The pawn steps [m e7] to e7, the king comes [m Kc7] closer, but too late: the pawn [m e8=Q] [x impact] [z e8 1.3 2.0] queens! [s tag e8 2.5 QUEEN] [p """ + DPE6 + """] Push the other [m d6 erreur] pawn instead? Only a draw. [s tag d6 2.5 DRAW] The pawn you give opens the road."""),
"course_d6_1": ("blancs", "Race!|One move wins.",   # composée : 1.d6! seul gain (Stockfish 16 prof. 22 : +34,3 ; g5 −6,6, coups de roi −5,7 à −6,5) ; T24-boucle : la dernière image revient au départ
"""[p """ + COURSE + """] A pawn race. [h] White to move: only one move wins. [q 2 Race!] Follow for one new puzzle every day. Pawn to [m d6 brillant] [z d6 1.3 2.0] d6! The black king [m Kg8] runs to stop it. But the pawn is faster: it goes to [m d7] d7, and the king only reaches [m Kf7] f7. One step short! The pawn [m d8=Q] [x impact] [z d8 1.3 2.0] queens! [s tag d8 2.5 QUEEN] Any other move, and the black king catches the pawn. [p """ + COURSE + """] Race! One move wins."""),
"krause_bxf6_1": ("blancs", "Take on f6?|Look at f2.",   # Pion Dame (Krause) : 1.d4 d5 2.Nf3 c5 3.dxc5 e6 4.Bg5 Nf6 5.e4 Bxc5 6.exd5 Qb6 ; 7.Bxf6?? Bxf2+ 8.Kd2 Qe3# (Kxf2 illégal, Ke2 Qe3#) ; Stockfish 16 : −0,50 avant ; meilleur 7.Qe2 ; réserve n° 8 (Lichess ≈ 1 385)
"""[p """ + KRAUSE + """] [f g5f6] Queen's Pawn Game. Black's queen has just jumped to b6. White's bishop can take the knight on f6. [h] Should it? [q 1 Take_it?] One new trap a day. Follow so you don't miss it. White [m Bxf6 gaffe] takes the knight. But the bishop takes [m Bxf2+ brillant] [z f2 1.3 2.0] f2, check! The king can't take it: the queen guards f2. The king runs [m Kd2] to d2. Now the queen jumps to [m Qe3# mat] [x impact] [z e3 1.3 2.0] e3: checkmate! [s tag e3 2.5 MATE] The bishop on c5 was hiding the queen. [p """ + KRAUSE + """] Better: queen to [m Qe2 meilleur] e2. Analyze your own game, free."""),
"kasparov_topalov_1": ("blancs", "Rook sacrifice.|Why?",   # Kasparov – Topalov, Wijk aan Zee 1999, 1–0 (44 coups, partie rejouée entière python-chess) ; 24.Rxd4!! cxd4 25.Re7+ Kb6 26.Qxd4+ Kxa5 27.b4+ Ka4 28.Qc3 (menace Qb3#, vérifié) ; Stockfish 16 : pas de gain forcé (−0,37 → +0,73) : on ne dit pas « forcé »
"""[p """ + KASPA + """] Wijk aan Zee, 1999. Kasparov has White, and Black's king hides on a7. [h] Kasparov gives a rook! Can you see why? [q 1 Why?] New story every day. Follow to get tomorrow's. Rook takes [m Rxd4 brillant] [z d4 1.3 2.0] d4! Black's pawn has no choice: it [m cxd4] takes the rook. Now the other rook goes to [m Re7+ brillant] e7, check! The king has to run [m Kb6] to b6. The queen takes [m Qxd4+] d4, check, and the king [m Kxa5] takes the knight. Pawn to [m b4+ brillant] b4, check! The king walks [m Ka4] to a4. Then a quiet move: queen [m Qc3] [z a4 1.3 2.0] to c3, and queen to b3 is mate. [s tag a4 2.5 TRAPPED] The king is trapped in the open, and Kasparov wins on move 44."""),
"deux_pions_e6_1_fr": ("blancs", "Pousser ou|sacrifier ?",   # jumeau FR de deux_pions_e6_1
"""[p """ + DPE6 + """] Deux pions chacun, et les rois sont loin. [h] Aux Blancs de jouer : un seul coup gagne. Lequel ? [q 2 Trouve-le !] Abonne-toi : un défi d'échecs par jour. Pion en [m e6 brillant] [z e6 1.3 2.0] e6 ! Les Noirs [m dxe6] prennent le pion. Et les Blancs [m dxe6] reprennent : ce pion est libre. Le pion noir [m g5] file aussi, mais le roi blanc [m Kg3] l'arrête. Le roi noir [m Kb7] se dépêche, mais il est trop loin. Le pion va [m e7] en e7, le roi [m Kc7] s'approche, mais trop tard : le pion devient [m e8=Q] [x impact] [z e8 1.3 2.0] dame ! [s tag e8 2.5 DAME] [p """ + DPE6 + """] Pousser l'autre [m d6 erreur] pion ? Seulement nulle. [s tag d6 2.5 NULLE] Le pion offert ouvre la route."""),
"course_d6_1_fr": ("blancs", "Course !|Un seul coup gagne.",   # jumeau FR de course_d6_1 (T24-boucle)
"""[p """ + COURSE + """] Une course de pions. [h] Aux Blancs de jouer : un seul coup gagne. [q 2 Course !] Abonne-toi : un défi d'échecs par jour. Pion en [m d6 brillant] [z d6 1.3 2.0] d6 ! Le roi noir court [m Kg8] pour l'arrêter. Mais le pion est plus rapide : il va en [m d7] d7, et le roi n'arrive qu'en [m Kf7] f7. Un pas trop court ! Le pion devient [m d8=Q] [x impact] [z d8 1.3 2.0] dame ! [s tag d8 2.5 DAME] Tout autre coup, et le roi noir attrape le pion. [p """ + COURSE + """] Course ! Un seul coup gagne."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "deux_pions_e6_1": "Would you have|sacrificed the pawn?",
    "course_d6_1": "Race or wait?|One move wins.",
    "krause_bxf6_1": "Analyze your own|game, free",
    "kasparov_topalov_1": "Would you give|the rook?",
    "deux_pions_e6_1_fr": "Tu aurais sacrifié|le pion ?",
    "course_d6_1_fr": "Courir ou attendre ?|Un seul coup gagne.",
})

# 10/11 après-midi (Simon : « l'accroche décroche ») : Krause et Kasparov refaits selon claude/regles-montage.md
# (un coup dès la 1re seconde, 1re phrase = l'enjeu, contexte après, plus court) ; contrôlés par outils/controle_accroche.py
_S = {
"krause_bxf6_2": ("blancs", "Free knight?|Big mistake.",   # mêmes coups que krause_bxf6_1 (vérifiés python-chess + Stockfish 16)
"""[p """ + KRAUSE + """] White takes [m Bxf6 gaffe] [z f6 1.2 1.5] the knight. [h] Big mistake! Can you see why? [q 1 Why?] Follow for one new trap every day. The bishop takes [m Bxf2+ brillant] [z f2 1.3 2.0] f2, check! The queen guards f2, so the king must run [m Kd2] to d2. Queen to [m Qe3# mat] [x impact] [z e3 1.3 2.0] e3: checkmate! [s tag e3 2.5 MATE] [p """ + KRAUSE + """] Better: queen [m Qe2 meilleur] to e2. Analyze your own game, free."""),
"kasparov_topalov_2": ("blancs", "Kasparov gives|a rook. Why?",   # mêmes coups que kasparov_topalov_1 (partie rejouée entière, Wijk aan Zee 1999)
"""[p """ + KASPA + """] Kasparov gives [m Rxd4 brillant] [z d4 1.3 1.5] a rook! [h] Can you see why? [q 1 Why?] Follow for one new story every day. Black [m cxd4] takes it. Now the other rook goes to [m Re7+ brillant] e7, check! The black king has to run [m Kb6] to b6. Then the queen takes [m Qxd4+] d4, with check, and the king [m Kxa5] grabs a knight. Now a pawn goes to [m b4+ brillant] b4, check! The king steps up [m Ka4] to a4, and the queen slides [m Qc3] [z a4 1.3 2.0] to c3. [s tag a4 2.5 TRAPPED] Kasparov against Topalov, 1999: Kasparov won."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({"krause_bxf6_2": "Analyze your own|game, free", "kasparov_topalov_2": "Would you give|the rook?"})

# 11/11 (Producteur) : file du Scénariste du 10/11 ; lignes revérifiées python-chess + Stockfish 16 (prof. 22) ; quelque chose bouge dès la 1re seconde (flèches ou étiquette)
# E1 papier + T22, E2 ardoise (histoire), E3 corail T25 vers /try (barre Stockfish pas encore dans le rendu : étiquette « WHO WINS? » puis « MATE IN 3 »), E4 émeraude T24-boucle + T22 ; F1 émeraude, F2 bois
TROIS = "fen:1k6/2pp4/2PP4/4p3/4P3/8/8/2K5_w_-_-_0_1"
LEVM = "fen:5rk1/pp4pp/4p3/2R3Q1/3n4/2q4r/P1P2PPP/5RK1_b_-_-_1_23"
LEVQ = "fen:5rk1/pp4pp/4p3/2R3Q1/3n4/6qr/P1P2PPP/5RK1_w_-_-_2_24"
DECG = "fen:8/7Q/8/8/2R1n1r1/1k6/6n1/6K1_b_-_-_0_1"
PG5 = "fen:8/7N/P2k4/6pp/8/K7/8/8_w_-_-_0_1"
_S = {
"trois_pions_d7_1": ("blancs", "Which capture|wins?",   # composée : 1.cxd7! (SF16 d22 +43) ; 1.dxc7+ 0,00 ; Kc2/Kd1 ≈ −0,25
"""[p """ + TROIS + """] [f c6d7 d6c7] Which capture wins? [h] [z d7 1.2 1.5] Three pawns each, White to move. [q 2 Think…] Follow for one new puzzle every day. Pawn takes [m cxd7 brillant] [z d7 1.3 2.0] d7! Now d8 threatens a queen. [s tag d8 2.0 QUEEN?] The black king runs [m Kb7] to b7, but White queens [m d8=Q] [x impact] anyway. Black takes [m cxd6] on d6, and then the white queen [m Qxd6] [z d6 1.3 2.0] takes back. [s tag d6 2.5 ONLY_1_WINS] [p """ + TROIS + """] The other capture, d takes [m dxc7+ erreur] c7, only draws. [s tag c7 2.5 DRAW]"""),
"levitsky_marshall_1": ("noirs", "Run, or|give it away?",   # Levitsky – Marshall, Breslau 1912, 0–1 (partie rejouée python-chess) ; 23…Qg3 +5,36 (Qb4/Qa3/Qb2 gagnent aussi : pas « seul coup ») ; hxg3 Ne2# ; fxg3 Ne2+ Kh1 Rxf1# ; Qxg3 Ne2+ Kh1 Nxg3+
"""[p """ + LEVM + """] [f c5c3 g2h3] Black's queen is attacked, and so is his rook. [h] Does the queen run? [q 2 Run?] Follow for one new story every day. No! Queen to [m Qg3 brillant] [z g3 1.3 2.0] g3! [f h2g3 f2g3 g5g3] Three pieces can take her. If the h pawn [m hxg3] takes, knight to e2 [m Ne2# mat] [x impact] is checkmate! [s tag e2 2.0 MATE] [p """ + LEVQ + """] If the f pawn [m fxg3] takes, knight e2 is [m Ne2+] check again, the king steps [m Kh1] aside, and the rook takes on [m Rxf1# mat] f1: mate. [p """ + LEVQ + """] If the [m Qxg3] queen takes, the knight checks from [m Ne2+] e2, the king steps [m Kh1] away, and the knight takes [m Nxg3+ brillant] [z g3 1.3 2.0] her back. [s tag g3 2.5 0-1] White resigned."""),
"decouverte_g_1": ("noirs", "Who's|winning?",   # composée : 1…Ne3+! mat en 3 (SF16 d22) ; Nh4+ +0,37, Nf4+ +0,14, Ne1+ 0 ; Blancs au trait : ils gagnent
"""[p """ + DECG + """] [s tag d5 2.5 WHO_WINS?] White has a queen and a rook. [f c4e4] [z e4 1.2 1.5] Black has a rook and two knights. [h] Black to move. Who is winning? [q 2 Think…] Follow for one new puzzle every day. Black! Knight to [m Ne3+ brillant] [z g1 1.3 2.0] e3: [f g4g1] the rook checks from behind! The king steps [m Kh2] to h2. Knight to [m Nf1+] f1, check. The king goes [m Kh3] to h3, and knight to [m Nf2# mat] [x impact] [z f2 1.3 2.0] f2 is checkmate! [s tag h3 2.5 MATE_IN_3] Analyze your own game, free."""),
"pion_g5_1": ("blancs", "Free pawn?|Careful.",   # composée : 1.a7! (SF16 d22 +34) ; 1.Nxg5 / 1.Kb4 ≈ +0,2 (nulle, 0,00 à d26 d'après le Scénariste) ; T24-boucle
"""[p """ + PG5 + """] [f h7g5] A free pawn on g5. Take it? [h] [q 2 Take_it?] Follow for one new puzzle every day. No! Pawn to [m a7 brillant] [z a7 1.3 2.0] a7. It queens next move, and the black king [m Ke5] is too far. Queen [m a8=Q] [x impact] [s tag a8 2.0 QUEEN] on a8! [p """ + PG5 + """] Taking [m Nxg5 erreur] on g5 lets the king [m Kc6] catch the pawn: a draw. [s tag a6 2.5 DRAW] [p """ + PG5 + """] Free pawn? Careful."""),
"trois_pions_d7_1_fr": ("blancs", "Quelle prise|gagne ?",   # jumeau FR de trois_pions_d7_1
"""[p """ + TROIS + """] [f c6d7 d6c7] Quelle prise gagne ? [h] Trois pions chacun, aux Blancs de jouer. [q 2 Réfléchis…] Abonne-toi : un défi d'échecs par jour. Le pion prend [m cxd7 brillant] [z d7 1.3 2.0] en d7 ! Maintenant, d8 menace de faire une dame. [s tag d8 2.0 DAME?] Le roi noir file [m Kb7] en b7, mais les Blancs font [m d8=Q] [x impact] dame quand même. Les Noirs prennent [m cxd6] en d6, et la dame blanche [m Qxd6] [z d6 1.3 2.0] reprend. [s tag d6 2.5 UNE_SEULE] [p """ + TROIS + """] L'autre prise, d prend [m dxc7+ erreur] c7, ne donne que nulle. [s tag c7 2.5 NULLE]"""),
"levitsky_marshall_1_fr": ("noirs", "Fuir ou|la donner ?",   # jumeau FR de levitsky_marshall_1
"""[p """ + LEVM + """] [f c5c3 g2h3] La dame noire est attaquée, et la tour aussi. [h] La dame s'enfuit-elle ? [q 2 Fuir ?] Abonne-toi : une histoire d'échecs par jour. Non ! Dame en [m Qg3 brillant] [z g3 1.3 2.0] g3 ! [f h2g3 f2g3 g5g3] Trois pièces peuvent la prendre. Si le pion h [m hxg3] prend, le cavalier file en e2 : [m Ne2# mat] [x impact] mat ! [s tag e2 2.0 MAT] [p """ + LEVQ + """] Si le pion f [m fxg3] prend, le cavalier en e2 donne [m Ne2+] échec, le roi se met à [m Kh1] l'abri, et la tour prend en f1 : [m Rxf1# mat] mat. [p """ + LEVQ + """] Si [m Qxg3] la dame prend, le cavalier donne [m Ne2+] échec, le roi s'écarte, [m Kh1] et le cavalier regagne la dame. [m Nxg3+ brillant] [z g3 1.3 2.0] [s tag g3 2.5 0-1] Les Blancs ont abandonné."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "trois_pions_d7_1": "Which capture did|you pick first?",
    "levitsky_marshall_1": "Would you have|saved the queen?",
    "decouverte_g_1": "Analyze your own|game, free",
    "pion_g5_1": "Would you have|taken the pawn?",
    "trois_pions_d7_1_fr": "Quelle prise as-tu|choisie d'abord ?",
    "levitsky_marshall_1_fr": "Tu aurais sauvé|la dame ?",
})

# 12/11 (Producteur) : file du Scénariste du 11/11 ; lignes revérifiées python-chess + Stockfish 16 (d20) ; ça bouge dès l'image 1 (flèches ou étiquette), question en 1re phrase
# E1 mono + T22, E2 ardoise (histoire), E3 émeraude T26 vers /try, E4 corail + T22 ; F1 papier, F2 bois
MUR = "fen:4k3/2p1p3/2PPP3/8/8/8/8/5K2_w_-_-_0_1"
TORRE = "fen:r3rnk1/pb3pp1/3pp2p/1q4BQ/1P1P4/4N1R1/P4PPP/4R1K1_w_-_-_4_25"
PAT = "fen:5bnr/4p1pq/4Qpkr/7p/7P/4P3/PPPP1PP1/RNB1KBNR_b_KQ_-_2_10"
DEPART = "fen:rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR_w_KQkq_-_0_1"
D5C6 = "fen:8/2p5/1kP5/1p6/1P1P4/4K3/8/8_w_-_-_0_1"
_S = {
"mur_trois_pions_1": ("blancs", "c7 or e7?",   # composée : 1.dxc7! mat en 9 (SF16 d20) ; 1.d7+ 0,00 ; 1.dxe7 −0,03 ; après dxc7 seul Kf8 est légal
"""[p """ + MUR + """] [f d6c7 d6e7] Take c7, or take e7? [h] Three white pawns against two, White to move. [q 2 Think…] Follow for one new puzzle every day. Pawn takes [m dxc7 brillant] [z c7 1.3 2.0] c7! The black king has one move only: [m Kf8] f8. Then the pawn [m c8=Q+] [x impact] queens, with check. The king runs [m Kg7] to g7, and another pawn [m c7] steps up, ready to queen. [s tag c7 2.5 ONLY_1_WINS] [p """ + MUR + """] Taking on [m dxe7 erreur] [z e7 1.3 2.0] e7 only draws. [s tag e7 2.5 DRAW]"""),
"torre_lasker_1": ("blancs", "One move|wins. Which?",   # Torre – Lasker, Moscou 1925, 1–0 (partie rejouée python-chess) ; 25.Bf6 +5,04 seul coup gagnant (a4 −0,05, Rc1 −0,64) ; après 32.Rxh5 +5,03
"""[p """ + TORRE + """] [f b5g5 g5h5] Two queens, and a bishop in between. [h] White to move: what does he play? [q 2 Think…] Follow for one new story every day. Bishop to [m Bf6 brillant] [z f6 1.3 2.0] f6! Black takes [m Qxh5] the queen, and the rook starts a windmill. Rook takes [m Rxg7+] g7, check. The king goes [m Kh8] to h8, and the rook takes [m Rxf7+] f7: [f f6h8] the bishop gives check. The king [m Kg8] steps back, and the rook [m Rg7+] checks again. The king [m Kh8] returns, and the rook takes [m Rxb7+] [z b7 1.3 2.0] the bishop on b7! Back [m Kg8] to g8, check [m Rg7+] on g7, the king [m Kh8] returns, and check [m Rg5+] from g5. The king [m Kh7] runs, and the rook [m Rxh5] [x ding] [z h5 1.3 2.0] takes the queen back! [s tag h5 2.5 1-0] Torre against Lasker, Moscow, 1925."""),
"pat_10_coups_1": ("blancs", "Checkmate?",   # problème de Sam Loyd (1882) : pat en 10 coups, plus court connu ; rejoué python-chess, is_stalemate() vrai, pas d'échec
"""[p """ + PAT + """] [s tag g6 2.5 CHECKMATE?] Black to move. Is it checkmate? [h] [q 2 Think…] Follow for one new puzzle every day. No! It's [s tag g6 2.5 STALEMATE] [x ding] stalemate: Black can't move, but there is no check. How fast can that happen? Just ten moves! [p """ + DEPART + """] White [m e3] pushes a pawn, Black [m a5] too. The queen [m Qh5] comes out, a rook [m Ra6] lifts, and the queen [m Qxa5] eats one. Pawn [m h5] h5, pawn [m h4] h4, the rook [m Rah6] slides over, and the queen [m Qxc7] eats two. Pawn [m f6] f6, and [m Qxd7+] three, check! The king [m Kf7] steps up, and [m Qxb7] four! Black's queen [m Qd3] jumps out, and [m Qxb8] five! The queen [m Qh7] hides, [m Qxc8] six! The king [m Kg6] walks in, and queen [m Qe6] [x impact] [z e6 1.3 2.0] e6. [s tag g6 2.5 10_MOVES] The shortest known stalemate. Analyze your own game, free."""),
"pion_d5_c6_1": ("blancs", "Save the|pawn!",   # composée : 1.d5! mat en 15 (SF16 d20) ; 1.Kf4 +0,06 / 1.Ke4 +0,05 (nulle après Kxc6) ; après d5 seuls Ka7/Ka6 légaux
"""[p """ + D5C6 + """] [f b6c6] The black king attacks the pawn on c6. [h] Can White save it, and win? [q 2 Think…] Follow for one new puzzle every day. Pawn to [m d5 brillant] [z d5 1.3 2.0] d5! Now c6 is protected, [s tag c6 2.0 SAVED] and the black king [m Ka7] is stuck. The white king walks [m Kd4] to d4. Black [m Ka8] waits. [m Ke4] e4, and Black [m Kb8] waits. [m Kf5] f5, and [m Ka7] again. [m Ke6] e6, and [m Ka8] again. [m Kd7] d7, and [m Kb8] again. [m Kd8] d8, [m Ka8] and the king takes [m Kxc7] [x ding] [z c7 1.3 2.0] c7! [s tag c8 2.5 ONLY_1_WINS] Defending with the king only draws."""),
"pion_d5_c6_1_fr": ("blancs", "Sauve le|pion !",   # jumeau FR de pion_d5_c6_1
"""[p """ + D5C6 + """] [f b6c6] Le roi noir attaque le pion c6. [h] Les Blancs peuvent-ils le sauver, et gagner ? [q 2 Réfléchis…] Abonne-toi : un défi d'échecs par jour. Pion en [m d5 brillant] [z d5 1.3 2.0] d5 ! Maintenant c6 est protégé, [s tag c6 2.0 SAUVÉ] et le roi noir [m Ka7] est bloqué. Le roi blanc marche [m Kd4] en d4. Les Noirs [m Ka8] attendent. [m Ke4] e4, et les Noirs [m Kb8] attendent. [m Kf5] f5, et [m Ka7] encore. [m Ke6] e6, et [m Ka8] encore. [m Kd7] d7, et [m Kb8] encore. [m Kd8] d8, [m Ka8] et le roi prend [m Kxc7] [x ding] [z c7 1.3 2.0] c7 ! [s tag c8 2.5 SEUL_COUP] Défendre avec le roi ne fait que nulle."""),
"torre_lasker_1_fr": ("blancs", "Un seul coup|gagne. Lequel ?",   # jumeau FR de torre_lasker_1
"""[p """ + TORRE + """] [f b5g5 g5h5] Deux dames, et un fou au milieu. [h] Aux Blancs de jouer : que jouent-ils ? [q 2 Réfléchis…] Abonne-toi : une histoire d'échecs par jour. Le fou file en [m Bf6 brillant] [z f6 1.3 2.0] f6 ! Les Noirs prennent [m Qxh5] la dame, et la tour lance un moulin. La tour prend [m Rxg7+] g7, échec. Le roi va [m Kh8] en h8, et la tour prend [m Rxf7+] f7 : [f f6h8] le fou donne échec. Le roi [m Kg8] recule, et la tour [m Rg7+] redonne échec. Le roi [m Kh8] revient, et la tour prend [m Rxb7+] [z b7 1.3 2.0] le fou en b7 ! Retour [m Kg8] en g8, échec [m Rg7+] en g7, le roi [m Kh8] revient, et échec [m Rg5+] depuis g5. Le roi [m Kh7] s'enfuit, et la tour [m Rxh5] [x ding] [z h5 1.3 2.0] regagne la dame ! [s tag h5 2.5 1-0] Torre contre Lasker, Moscou, 1925."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "mur_trois_pions_1": "c7 or e7: which|did you pick?",
    "torre_lasker_1": "Would you have left|the queen hanging?",
    "pat_10_coups_1": "Analyze your own|game, free",
    "pion_d5_c6_1": "Would you have|saved the pawn?",
    "pion_d5_c6_1_fr": "Tu aurais sauvé|le pion ?",
    "torre_lasker_1_fr": "Tu aurais laissé|la dame ?",
})

# 13/11 (Producteur) : file du Scénariste du 12/11 ; lignes revérifiées python-chess + Stockfish 16 (d20) ; RÉTENTION seule (regles-retention-simon-12-11.md)
# 1er coup = le coup noir qui crée le drame, sur le 2e mot (≈ 0,3 s) ; flèche + étiquette avant 1,5 s ; la vraie tactique juste après la question (< 3 s) ;
# boucle : la dernière phrase s'enchaîne à la première, et la position de départ revient pendant la dernière phrase ; rien après.
PA = "fen:5k2/7p/3p2P1/8/4P3/8/4K3/8_b_-_-_0_1"        # avant …d6-d5 ; 1.gxh7! seul gain (SF16 d20 +43) ; exd5, Ke3 = 0,00
PB = "fen:5k2/7p/6P1/3p4/4P3/8/4K3/8_w_-_-_0_2"
TA = "fen:r5k1/2RQ1pp1/8/P3P3/7q/5K2/P7/8_b_-_-_0_1"   # avant …Ta8-d8 ; 1.Qxf7+! mat en 2 ; Rc8 = 0,00 ; Qxd8+?? Qxd8
TB = "fen:3r2k1/2RQ1pp1/8/P3P3/7q/5K2/P7/8_w_-_-_1_2"
GA = "fen:8/5p2/K5p1/8/5P1P/1k6/8/8_b_-_-_0_1"         # avant …g6-g5 ; 1.fxg5! gagne (+35) ; hxg5 = 0,00
GB = "fen:8/5p2/K7/6p1/5P1P/1k6/8/8_w_-_-_0_2"
RA = "fen:1r6/5pkp/5Rpp/5Q2/3P3b/8/6K1/8_b_-_-_0_1"    # avant …Tb8-b6 ; 1.Rxf7+! mat en 3 ; Rxb6 = +0,07 (égal)
RB = "fen:8/5pkp/1r3Rpp/5Q2/3P3b/8/6K1/8_w_-_-_1_2"
_S = {
"pions_attaques_1": ("blancs", "Which pawn|takes first?",
"""[p """ + PA + """] Which [m d5] pawn [f h7g6 d5e4] takes [s tag e4 1.6 BOTH_ATTACKED] first? [h] [m gxh7 brillant] [z h7 1.3 2.0] Pawn takes h7! The king [m Ke7] runs to e7, and the pawn [m h8=Q] [x ding] queens! Taking [f e4d5] on d5 [s tag d5 2.0 ONLY_A_DRAW] only draws. So when [p """ + PB + """] both your pawns [f h7g6 d5e4] are attacked, ask yourself:"""),
"tour_gratuite_1": ("blancs", "Should you|take this rook?",
"""[p """ + TA + """] Should you [m Rd8] take [f d8d7] this [s tag d8 1.6 FREE_ROOK?] rook? [h] [m Qxf7+ brillant] [z f7 1.3 2.0] No! Queen takes f7, [f f7g8] check. The king [m Kh7] goes to h7, and the queen [m Qxg7# mat] [x ding] takes g7: [s tag g7 2.0 MATE_IN_2] checkmate! Taking [f d7d8 h4d8] the rook loses [s tag d8 2.0 BAIT] the queen. So when a rook [p """ + TB + """] is free, [f d7d8] with check, always wonder:"""),
"fourchette_g5_1": ("blancs", "Which pawn|takes on g5?",
"""[p """ + GA + """] Which [m g5] pawn [f f4g5 h4g5] takes [s tag g5 1.6 WHICH_PAWN?] on g5? [h] [m fxg5 brillant] [z g5 1.3 2.0] The f pawn takes! The black king [m Kc2] runs, but the h pawn [m h5] runs faster. [m Kd3] Again, and [m h6] again. [m Ke3] Still too [m h7] late, [m Kf2] and the pawn [m h8=Q] [x ding] [z h8 1.3 2.0] queens! If the h pawn [f h4g5] takes, [s tag g5 2.0 ONLY_A_DRAW] it's only a draw. [p """ + GB + """] Analyze your own game, [f f4g5] free. So [f f4g5 h4g5] when two pawns [s tag g5 1.6 WHICH_PAWN?] can take, think first:"""),
"tour_attaquee_f7_1": ("blancs", "Take his rook,|or run?",
"""[p """ + RA + """] Take [m Rb6] his [f b6f6] rook, [s tag f6 1.6 ROOK_ATTACKED] or run? [h] [m Rxf7+ brillant] [z f7 1.3 2.0] Neither! Rook takes f7, [f f7g7] check. The king [m Kg8] goes to g8, the rook [m Rf8+] checks on f8, the king [m Kg7] comes back, and the queen [m Qf7# mat] [x ding] [z f7 1.3 2.0] mates on f7! Taking [f f6b6] his rook [s tag b6 2.0 ONLY_EQUAL] is only equal. So when your [p """ + RB + """] rook [f b6f6] is attacked, look at every [f f6f7 f5f7] check before you ask:"""),
"pions_attaques_1_fr": ("blancs", "Quel pion|prend en premier ?",
"""[p """ + PA + """] Quel [m d5] pion [f h7g6 d5e4] prend [s tag e4 1.6 DEUX_ATTAQUÉS] en premier ? [h] [m gxh7 brillant] [z h7 1.3 2.0] Le pion prend h7 ! [f h7h8] Le roi file [m Ke7] en e7, et le pion [m h8=Q] [x ding] devient dame ! Prendre [f e4d5] en d5 [s tag d5 2.0 SEULEMENT_NULLE] ne fait que nulle. Alors, quand [p """ + PB + """] tes deux pions [f h7g6 d5e4] sont attaqués, demande-toi :"""),
"tour_attaquee_f7_1_fr": ("blancs", "Tu prends sa tour,|ou tu fuis ?",
"""[p """ + RA + """] Tu prends [m Rb6] sa [f b6f6] tour, [s tag f6 1.6 TOUR_ATTAQUÉE] ou tu fuis ? [h] [m Rxf7+ brillant] [z f7 1.3 2.0] Aucun des deux ! La tour [f f7g7] prend f7, [s tag g7 1.5 ÉCHEC] échec. Le [m Kg8] roi va en g8, la tour [m Rf8+] donne échec en f8, le roi [m Kg7] revient, et la dame [m Qf7# mat] [x ding] [z f7 1.3 2.0] fait mat [s tag g7 2.0 MAT] en f7 ! Prendre [f f6b6] sa tour [s tag b6 2.0 ÉGALITÉ] ne fait qu'égaliser. Alors, quand ta [p """ + RB + """] tour [f b6f6] est attaquée, regarde tous les [f f6f7 f5f7] échecs avant de te demander :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "pions_attaques_1": "Which pawn|takes first?",
    "tour_gratuite_1": "Should you|take this rook?",
    "fourchette_g5_1": "Analyze your game|blundercheck.app/try",
    "tour_attaquee_f7_1": "Take his rook,|or run?",
    "pions_attaques_1_fr": "Quel pion|prend en premier ?",
    "tour_attaquee_f7_1_fr": "Tu prends sa tour,|ou tu fuis ?",
})

# 14/11 (Producteur) : file du Scénariste du 13/11 ; lignes revérifiées python-chess + Stockfish 16 (d18) ; RÉTENTION seule (regles-retention-simon-12-11.md)
# 1er coup noir sur le 1er mot (≈ 0,3 s) ; flèche + étiquette avant 1,5 s ; tactique juste après la question (< 3 s) ; boucle ; rien après.
C4A = "fen:8/8/8/Pp1K4/2p5/P5k1/8/8_b_-_-_0_1"          # avant …b5-b4 ; 1.Kxc4! gagne (+34) ; a6, Kd4 = 0,00 ; axb4 = −6,9
C4B = "fen:8/8/8/P2K4/1pp5/P5k1/8/8_w_-_-_0_2"
B8A = "fen:r5k1/5ppp/8/1r6/8/6Q1/1R3PPP/6K1_b_-_-_0_1"   # avant …Ta8-a5 ; 1.Qb8+! mat en 2 ; h3 = −0,15 ; Rxb5?? Ra1+ mat
B8B = "fen:6k1/5ppp/8/rr6/8/6Q1/1R3PPP/6K1_w_-_-_1_2"
D5A = "fen:8/8/5k2/3P4/2K5/8/8/8_b_-_-_0_1"              # avant …Kf6-e5 ; 1.Kc5! gagne (+34) ; d6 Kxd6 = 0,00
D5B = "fen:8/8/8/3Pk3/2K5/8/8/8_w_-_-_1_2"
E7A = "fen:2Q2bk1/5ppp/8/3N4/5qB1/8/2r2PPP/6K1_b_-_-_0_1" # avant …Df4-c4 ; 1.Ne7+! mat en 2 ; Qxc4 Rxc4 = −3,5 ; Nf6+ = −4,9
E7B = "fen:2Q2bk1/5ppp/8/3N4/2q3B1/8/2r2PPP/6K1_w_-_-_1_2"
_S = {
"pion_c4_1": ("blancs", "Which of his pawns|do you take?",
"""[p """ + C4A + """] Which of [m b4] his [f b4a3] pawns [s tag c4 1.6 BOTH_HANG] do you [f d5c4] take? [h] [m Kxc4 brillant] [z c4 1.3 2.0] King takes c4! [f b4a3] He [m bxa3] takes a3, [f c4b3] and the king [m Kb3] comes back for it, [f a5a8] while the a-pawn [s tag a5 2.0 A-PAWN_RUNS] runs home. Taking [f a3b4] on b4 [s tag b4 2.0 LOSES_THE_RACE] loses the race. So when [p """ + C4B + """] two enemy [f b4a3 d5c4] pawns hang, ask [s tag c4 1.6 BOTH_HANG] yourself:"""),
"mat_couloir_b8_1": ("blancs", "Should you|take his rook?",
"""[p """ + B8A + """] Should [m Raa5] you [f a5a1] take [s tag a1 1.6 MATE_THREAT] his [f b2b5] rook? [h] [m Qb8+ brillant] [z b8 1.3 2.0] No! [s tag b8 1.5 SACRIFICE] Queen to b8, [f b8g8] check! He [f b5b8] must [m Rxb8] take, and the rook [m Rxb8# mat] [x ding] takes back: [s tag b8 2.0 CHECKMATE] checkmate. Taking [f b2b5] his rook [f a5a1] gets you [s tag a1 2.0 BACK_RANK] mated. So when [p """ + B8B + """] your king [f a5a1] is in danger, check [s tag g1 1.6 BACK_RANK] your back rank, then ask yourself:"""),
"roi_defend_d5_1": ("blancs", "Defend the pawn,|or push it?",
"""[p """ + D5A + """] Do you [m Ke5] defend [f e5d5] [s tag d5 1.6 DEFEND?] the pawn, [f d5d6] or push it? [h] [m Kc5 brillant] [z c5 1.3 2.0] Defend! King to [f c5d5] c5. Push [f d5d6] it, and he [s tag d6 2.0 ONLY_A_DRAW] takes the pawn: [f e5d6] a draw. The [m Kf5] king leads, [m Kc6] the pawn [f d5d8] follows, and the win [x ding] [s tag d5 1.6 IT_WINS] is yours. Analyze [s tag c6 1.6 YOUR_GAME] your own game, free. So when [p """ + D5B + """] your pawn [f e5d5] is attacked, don't [s tag d5 1.6 DEFEND?] rush. Ask yourself:"""),
"dames_face_e7_1": ("blancs", "Take his queen,|or run?",
"""[p """ + E7A + """] Take [m Qc4] his [f c4c8] queen, [s tag c8 1.6 QUEEN_ATTACKED] or [f c8c4] run? [h] [m Ne7+ brillant] [z e7 1.3 2.0] Neither! Knight [f e7g8] to e7, check. The [f f8e7] bishop is [s tag f8 2.0 PINNED] pinned, so it can't take. [m Kh8] Then [f c8f8] the queen [m Qxf8# mat] [x ding] takes f8: [s tag f8 2.0 CHECKMATE] checkmate. Trading [f c8c4] queens leaves [s tag c4 2.0 DOWN_MATERIAL] you down material. So when [p """ + E7B + """] queens [f c4c8] clash, find the check [s tag e7 1.6 CHECK_FIRST] first, then ask yourself:"""),
"pion_c4_1_fr": ("blancs", "Lequel de ses pions|prends-tu ?",
"""[p """ + C4A + """] Lequel [m b4] de ses [f b4a3] pions [s tag c4 1.6 DEUX_EN_PRISE] prends-tu [f d5c4] ? [h] [m Kxc4 brillant] [z c4 1.3 2.0] Le roi prend en c4 ! Il [m bxa3] prend a3, [f c4b3] le roi [m Kb3] revient le chercher, [f a5a8] et ton pion a [s tag a5 2.0 LE_PION_FILE] file vers la dame. Prendre [f a3b4] en b4 perd la [s tag b4 2.0 PERD_LA_COURSE] course. Alors, quand [p """ + C4B + """] deux pions [f b4a3 d5c4] ennemis sont en prise, [s tag c4 1.6 DEUX_EN_PRISE] demande-toi :"""),
"dames_face_e7_1_fr": ("blancs", "Dame prend dame,|ou tu fuis ?",
"""[p """ + E7A + """] Dame [m Qc4] prend [f c4c8] dame, [s tag c8 1.6 DAME_ATTAQUÉE] ou tu [f c8c4] fuis ? [h] [m Ne7+ brillant] [z e7 1.3 2.0] Ni l'un [f e7g8] ni l'autre ! Cavalier en e7, [s tag e7 1.5 ÉCHEC] échec. Le [f f8e7] fou est [s tag f8 2.0 CLOUÉ] cloué, il ne peut pas prendre. [m Kh8] Alors [f c8f8] la dame [m Qxf8# mat] [x ding] prend en f8 : [s tag f8 2.0 MAT] mat. Échanger [f c8c4] les dames [s tag c4 2.0 MOINS_DE_MATÉRIEL] te laisse en retard de matériel. Quand les dames [p """ + E7B + """] s'affrontent, [f c4c8] cherche d'abord [s tag e7 1.6 ÉCHEC_D'ABORD] l'échec, puis demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "pion_c4_1": "Which of his pawns|do you take?",
    "mat_couloir_b8_1": "Should you|take his rook?",
    "roi_defend_d5_1": "Analyze your game|blundercheck.app/try",
    "dames_face_e7_1": "Take his queen,|or run?",
    "pion_c4_1_fr": "Lequel de ses pions|prends-tu ?",
    "dames_face_e7_1_fr": "Dame prend dame,|ou tu fuis ?",
})

# 15/11 (Producteur) : file du Scénariste du 14/11 ; lignes revérifiées python-chess + Stockfish 16 (d20-22, toutes les réponses adverses) ; RÉTENTION seule
# 1er coup noir sur le 2e mot (≈ 0,3 s) ; flèche + étiquette avant 1,5 s ; tactique juste après la question (< 3 s) ; 2-3 flèches seulement (règle 3 bis) ;
# les trous sont tenus par des étiquettes et le retour à la position de départ ; boucle : dernière phrase enchaînée à la première ; rien après.
P2A = "fen:8/8/6p1/1p5P/8/2P5/6K1/1k6_b_-_-_0_1"          # avant …b5-b4 ; 1.cxb4! gagne (+35) ; hxg6, c4, h6, Kf3 = 0,00
P2B = "fen:8/8/6p1/7P/1p6/2P5/6K1/1k6_w_-_-_0_2"
F7A = "fen:6k1/pp2R1pp/7r/6N1/8/8/2r2PKP/3B4_b_-_-_0_1"   # avant …Kg8-f8 ; 1.Rf7+! +5,7 (Ke8/Kg8 seuls) ; Rxb7 +0,5 ; Bxc2?? Kxe7 −3,8
F7B = "fen:5k2/pp2R1pp/7r/6N1/8/8/2r2PKP/3B4_w_-_-_1_2"
G5A = "fen:8/8/5Kp1/7p/5PP1/8/8/7k_b_-_-_0_1"             # avant …g6-g5 ; 1.Kxg5! gagne (+35) ; gxh5, fxg5, f5 = 0,00
G5B = "fen:8/8/5K2/6pp/5PP1/8/8/7k_w_-_-_0_2"
G6A = "fen:5rrk/p1b1N1pp/8/8/8/7Q/6PP/7K_b_-_-_0_1"       # avant …Fc7-d8 ; 1.Ng6# ; 1.Nxg8?? Rf1# ; Nf5 −1,6
G6B = "fen:3b1rrk/p3N1pp/8/8/8/7Q/6PP/7K_w_-_-_1_2"
_S = {
"pions_attaques_2": ("blancs", "Which of your|pawns takes?",
"""[p """ + P2A + """] Which [m b4] of your [f b4c3 g6h5] pawns [s tag c3 1.6 BOTH_ATTACKED] takes? [h] [m cxb4 brillant] [z b4 1.3 2.0] Take on b4! He [m gxh5] takes on h5, and the b-pawn [m b5] runs [f b5b8] home [s tag b8 1.6 B-PAWN_RUNS] and queens. [x ding] Take [p """ + P2B + """] on g6, [f h5g6] and it's only [s tag g6 2.0 ONLY_A_DRAW] a draw: both sides [s tag d4 1.4 BOTH_QUEEN] queen. So when [s tag c3 1.6 BOTH_ATTACKED] two of your pawns are attacked, ask [s tag h5 1.4 WHICH_ONE?] yourself:"""),
"echec_f7_tour_1": ("blancs", "Take his rook,|or save yours?",
"""[p """ + F7A + """] Take [m Kf8] his [f f8e7 d1c2] rook, [s tag c2 1.6 FREE_ROOK?] or save yours? [h] [m Rf7+ brillant] [z f7 1.3 2.0] Neither! Rook to f7, [s tag f8 1.4 CHECK!] check! The knight [f g5f7] guards it, [s tag f7 1.6 KNIGHT_GUARDS] so the king [m Ke8] steps aside. Then the bishop [m Bxc2] [x ding] takes [s tag c2 1.6 ROOK_WON] his rook. Taking [p """ + F7B + """] now [f d1c2] lets his king [s tag e7 1.8 KING_TAKES] take yours. So when your rook [s tag e7 1.6 ATTACKED] is attacked, find the check, [s tag f7 1.4 CHECK_FIRST] then ask yourself:"""),
"pions_roi_g5_1": ("blancs", "Pawn takes,|or king takes?",
"""[p """ + G5A + """] Pawn [m g5] takes, [f g5f4 h5g4] or king [s tag f6 1.6 WHO_TAKES?] takes? [h] [m Kxg5 brillant] [z g5 1.3 2.0] King takes g5! He [m hxg4] takes g4, the king [m Kxg4] takes again, and the f-pawn [f f4f8] walks [s tag f8 1.6 F-PAWN_RUNS] home. [x ding] A [p """ + G5B + """] pawn [f g4h5] takes, and it's [s tag h5 1.8 ONLY_A_DRAW] only a draw. Analyze your [s tag f6 1.6 YOUR_GAME] own game, free. So when your [s tag g5 1.6 WHO_TAKES?] pawns are attacked, ask yourself:"""),
"cavalier_g6_1": ("blancs", "Do you take|the free rook?",
"""[p """ + G6A + """] Do you [m Bd8] take [f d8e7 e7g8] the free [s tag g8 1.6 FREE_ROOK?] rook? [h] [m Ng6# mat] [z g6 1.3 2.0] [x ding] No! Knight to g6: [s tag g6 1.6 CHECKMATE] checkmate. His h-pawn [f h3h7] is pinned, [s tag h7 1.6 PINNED] so it can't take. Taking [p """ + G6B + """] [m Nxg8 erreur] the rook loses [m Rf1#] to [s tag f1 1.8 MATE_ON_F1] mate on f1. So [p """ + G6B + """] when a rook [s tag g8 1.6 FREE_ROOK?] is free, check for mate [s tag g6 1.4 MATE_FIRST] first, then ask yourself:"""),
"pions_attaques_2_fr": ("blancs", "Lequel de tes|pions prend ?",
"""[p """ + P2A + """] Lequel [m b4] de tes [f b4c3 g6h5] pions [s tag c3 1.6 DEUX_ATTAQUÉS] prend ? [h] [m cxb4 brillant] [z b4 1.3 2.0] Prends en b4 ! Il [m gxh5] prend en h5, et ton pion b [m b5] file [f b5b8] à la [s tag b8 1.6 LE_PION_FILE] promotion. [x ding] Prendre [p """ + P2B + """] en g6 [f h5g6] ne fait [s tag g6 2.0 NULLE_SEULEMENT] que nulle : les deux camps [s tag d4 1.4 DEUX_DAMES] font dame. Alors, quand [s tag c3 1.6 DEUX_ATTAQUÉS] deux de tes pions sont attaqués, [s tag h5 1.4 LEQUEL_?] demande-toi :"""),
"cavalier_g6_1_fr": ("blancs", "Tu prends la|tour gratuite ?",
"""[p """ + G6A + """] Tu prends [m Bd8] la [f d8e7 e7g8] tour [s tag g8 1.6 TOUR_GRATUITE?] gratuite ? [h] [m Ng6# mat] [z g6 1.3 2.0] [x ding] Non ! Cavalier [s tag g6 1.6 MAT] en g6 : mat. Son [f h3h7] pion h est [s tag h7 1.6 CLOUÉ] cloué, il ne peut pas prendre. Prendre [p """ + G6B + """] [m Nxg8 erreur] la tour perd [m Rf1#] sur un [s tag f1 1.8 MAT_EN_F1] mat en f1. Alors, [p """ + G6B + """] quand une [s tag g8 1.6 TOUR_GRATUITE?] tour est gratuite, cherche d'abord [s tag g6 1.4 LE_MAT_D'ABORD] le mat, puis demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "pions_attaques_2": "Which of your|pawns takes?",
    "echec_f7_tour_1": "Take his rook,|or save yours?",
    "pions_roi_g5_1": "Analyze your game|blundercheck.app/try",
    "cavalier_g6_1": "Do you take|the free rook?",
    "pions_attaques_2_fr": "Lequel de tes|pions prend ?",
    "cavalier_g6_1_fr": "Tu prends la|tour gratuite ?",
})

# 16/11 (Producteur) : file du Scénariste du 15/11 ; lignes revérifiées python-chess + Stockfish 16 (d18, toutes les réponses adverses) ; RÉTENTION seule
# 1er coup noir sur le 1er-2e mot (≈ 0,3 s) ; flèche + étiquette avant 1,5 s ; tactique juste après la question (< 3 s) ; 2-4 flèches ; boucle ; rien après.
DPA = "fen:6k1/5pqp/2n5/3N4/6Q1/8/6PP/7K_b_-_-_0_1"        # avant …Nc6-e5 ; 1.Nf6+! mat (Kf8 Qb4# ; Kh8 Qc8+) ; Qxg7+ Kxg7 = 0
DPB = "fen:6k1/5pqp/8/3Nn3/6Q1/8/6PP/7K_w_-_-_1_2"
PFA = "fen:3k4/6pp/1p6/1K3P1P/8/8/8/8_b_-_-_0_1"           # avant …g7-g6 ; 1.fxg6! +7 ; hxg6 = 0,00 ; h6, Kc6 perdent
PFB = "fen:3k4/7p/1p4p1/1K3P1P/8/8/8/8_w_-_-_0_2"
DGA = "fen:6k1/2p1nppr/3q4/8/6Q1/8/R4PPN/7K_b_-_-_0_1"     # avant …Qd6-g6 ; 1.Ra8+ Nc8 (seul) 2.Rxc8# ; Qxg6 = 0
DGB = "fen:6k1/2p1nppr/6q1/8/6Q1/8/R4PPN/7K_w_-_-_1_2"
PGA = "fen:3k4/3p2p1/5P2/4Pp2/8/8/8/6K1_b_-_-_0_1"         # avant …d7-d6 ; 1.fxg7! +35 (toutes réponses) ; f7 −3,5 ; exd6 et le reste perdent
PGB = "fen:3k4/6p1/3p1P2/4Pp2/8/8/8/6K1_w_-_-_0_2"
_S = {
"dames_pin_g7_1": ("blancs", "Take his queen,|or run?",
"""[p """ + DPA + """] Take [m Ne5] his [f e5g4 g7g4] queen, [s tag g4 1.6 ATTACKED_TWICE] or run? [h] [m Nf6+ brillant] [z f6 1.3 2.0] Neither! Knight to f6, [s tag g8 1.4 CHECK!] check! His queen [f g4g8] is pinned, [s tag g7 1.6 PINNED] so it can't take. The king [m Kf8] steps aside, and the queen [m Qb4# mat] [x ding] gives [s tag b4 1.6 CHECKMATE] mate. Take [p """ + DPB + """] his queen, [f g4g7] and he [s tag g7 1.8 ONLY_A_TRADE] takes back: nothing is [s tag g8 1.4 NOTHING_WON] won. So when queens [s tag g4 1.6 ATTACKED_TWICE] face each other, look for the check, [s tag f6 1.4 CHECK_FIRST] then ask yourself:"""),
"pions_fourchette_g6_1": ("blancs", "Which pawn|takes?",
"""[p """ + PFA + """] Which [m g6] pawn [f g6f5 g6h5] [s tag g6 1.6 BOTH_ATTACKED] takes? [h] [m fxg6 brillant] [z g6 1.3 2.0] Take with the f-pawn! He [m hxg6] takes back, then h6: [m h6] [f h6h8] the pawn [s tag h8 1.6 PAWN_RUNS_HOME] runs home, and his king [s tag d8 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + PFB + """] with the [f h5g6] h-pawn, and [s tag g6 1.8 ONLY_A_DRAW] it's only a draw. So when one pawn [s tag g6 1.6 BOTH_ATTACKED] attacks two of yours, [s tag f5 1.4 WHICH_ONE?] ask yourself:"""),
"dames_g4_g6_1": ("blancs", "Trade queens,|or run?",
"""[p """ + DGA + """] Trade [m Qg6] queens, [f g6g4] or [s tag g4 1.4 ATTACKED] run? [h] [m Ra8+ brillant] [z a8 1.3 2.0] Neither! Rook to a8, [f a8g8] check! [s tag g8 1.4 BACK_RANK] The knight [m Nc8] must block, and the rook [m Rxc8# mat] [x ding] takes [s tag c8 1.6 CHECKMATE] it: checkmate. [p """ + DGB + """] Trade [f g4g6] queens, and [s tag g6 1.8 ONLY_A_TRADE] nothing is won. Analyze your [s tag d4 1.6 YOUR_GAME] own game, free. So when his queen [s tag g4 1.6 ATTACKED] attacks yours, look for the check, [s tag a8 1.4 CHECK_FIRST] then ask yourself:"""),
"pions_g7_e5_1": ("blancs", "Take on g7,|or on d6?",
"""[p """ + PGA + """] Take [m d6] on g7, [f d6e5 g7f6] or [s tag f6 1.4 BOTH_ATTACKED] on [m fxg7 brillant] [z g7 1.3 2.0] d6? [h] Take [s tag g7 1.4 TAKE_ON_G7] on g7! If [s tag g8 1.4 GOING_HOME] he takes [m dxe5] on e5, the [f g7g8] g-pawn [m g8=Q+ brillant] [x ding] queens [s tag g8 1.6 QUEENS_WITH_CHECK] with check. Take [p """ + PGB + """] on d6, [f e5d6] and [s tag d6 1.8 YOU_LOSE] you lose. So when two [s tag e5 1.6 BOTH_ATTACKED] of your pawns are attacked, [s tag f6 1.4 WHICH_ONE?] ask yourself:"""),
"dames_pin_g7_1_fr": ("blancs", "Tu prends sa dame,|ou tu fuis ?",
"""[p """ + DPA + """] Tu prends [m Ne5] sa [f e5g4 g7g4] dame, [s tag g4 1.6 ATTAQUÉE_2_FOIS] ou tu fuis ? [h] [m Nf6+ brillant] [z f6 1.3 2.0] Ni l'un ni l'autre ! Cavalier en f6, [s tag g8 1.4 ÉCHEC_!] échec ! Sa dame [f g4g8] est clouée, [s tag g7 1.6 CLOUÉE] elle ne peut pas le prendre. Le roi [m Kf8] s'écarte, et la dame [m Qb4# mat] [x ding] donne [s tag b4 1.6 MAT] mat. Prendre [p """ + DPB + """] sa dame [f g4g7] ne gagne [s tag g7 1.8 SIMPLE_ÉCHANGE] rien : il [s tag g8 1.4 RIEN_GAGNÉ] reprend. Alors, quand deux dames [s tag g4 1.6 ATTAQUÉE_2_FOIS] se font face, cherche l'échec, [s tag f6 1.4 L'ÉCHEC_D'ABORD] puis demande-toi :"""),
"pions_fourchette_g6_1_fr": ("blancs", "Quel pion|prend ?",
"""[p """ + PFA + """] Quel pion [m g6] prend [f g6f5 g6h5] [s tag g6 1.6 DEUX_ATTAQUÉS] ? [h] [m fxg6 brillant] [z g6 1.3 2.0] Prends avec [s tag f5 1.4 PION_F] le pion f ! Il [m hxg6] reprend, puis [m h6] h6 : [f h6h8] ton pion h [s tag h8 1.6 LE_PION_FILE] file à la promotion, et son roi [s tag d8 1.6 ROI_TROP_LOIN] est trop loin. [x ding] Avec [p """ + PFB + """] le [f h5g6] pion h, ce n'est [s tag g6 1.8 NULLE_SEULEMENT] qu'une nulle. [s tag h5 1.4 PION_H] Alors, quand un pion [s tag g6 1.6 DEUX_ATTAQUÉS] en attaque deux des tiens, [s tag f5 1.4 LEQUEL_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "dames_pin_g7_1": "Take his queen,|or run?",
    "pions_fourchette_g6_1": "Which pawn|takes?",
    "dames_g4_g6_1": "Analyze your game|blundercheck.app/try",
    "pions_g7_e5_1": "Take on g7,|or on d6?",
    "dames_pin_g7_1_fr": "Tu prends sa dame,|ou tu fuis ?",
    "pions_fourchette_g6_1_fr": "Quel pion|prend ?",
})

# 17/11 (Producteur) : file du Scénariste du 16/11 ; lignes revérifiées python-chess + Stockfish 16 (d18, tous les coups blancs, toutes les réponses noires) ; RÉTENTION seule
T1A = "fen:6nk/3R1pp1/8/8/8/1N4r1/6PP/6K1_b_-_-_0_1"       # avant …Ng8-f6 ; 1.Rd8+! +4,7 (Kh7/Ng8/Ne8 perdent) ; hxg3 Nxd7 = 0 ; Rb7 = 0
T1B = "fen:7k/3R1pp1/5n2/8/8/1N4r1/6PP/6K1_w_-_-_1_2"
P2A = "fen:6k1/ppp5/8/PPP5/8/8/8/6K1_b_-_-_0_1"            # avant …a7-a6 ; 1.c6! gagne (toutes réponses) ; b6, bxa6, coups de roi = 0
P2B = "fen:6k1/1pp5/p7/PPP5/8/8/8/6K1_w_-_-_0_2"
T3A = "fen:4k3/p4p1R/8/5b2/8/8/4rPBP/5K2_b_-_-_0_1"        # avant …Bf5-g6 ; 1.Rh8+! +6,1 (Ke7/Kd7 puis Kxe2) ; Kxe2 Bxh7 = 0
T3B = "fen:4k3/p4p1R/6b1/8/8/8/4rPBP/5K2_w_-_-_1_2"
P4A = "fen:6k1/2ppp3/8/3PP3/2P5/8/8/7K_b_-_-_0_1"          # avant …c7-c6 ; 1.e6! gagne (toutes réponses) ; dxc6 = 0
P4B = "fen:6k1/3pp3/2p5/3PP3/2P5/8/8/7K_w_-_-_0_2"
_S = {
"tours_hang_d8_1": ("blancs", "Take his rook,|or save yours?",
"""[p """ + T1A + """] Take his [m Nf6] rook, [f f6d7 h2g3] [s tag d7 1.6 BOTH_HANG] or save yours? [h] [m Rd8+ brillant] [z d8 1.3 2.0] Neither! Rook to d8, [s tag h8 1.4 CHECK!] check! The king [m Kh7] steps aside, and the pawn [m hxg3 brillant] [x ding] takes [s tag g3 1.6 ROOK_WON] his rook. Take [p """ + T1B + """] at once, [f f6d7] and he [s tag d7 1.8 JUST_A_TRADE] takes yours: [s tag g3 1.4 NOTHING_WON] nothing is won. So when your rook [s tag d7 1.6 ATTACKED] is attacked, look for the check, [s tag d8 1.4 CHECK_FIRST] then ask yourself:"""),
"percee_a6_1": ("blancs", "Which pawn|do you push?",
"""[p """ + P2A + """] Which [m a6] pawn [f a6b5 b5b6] [s tag b5 1.6 ONLY_ONE_WINS] do you push? [h] [m c6 brillant] [z c6 1.3 2.0] The c-pawn! He [m bxc6] takes, you [m bxa6] take on a6, [f a6a8] and the pawn [s tag a8 1.6 IT_RUNS_HOME] on a6 runs home: his king [s tag g8 1.6 KING_TOO_FAR] is too far. [x ding] Push [p """ + P2B + """] the [f b5b6] b-pawn, and [s tag b6 1.8 ONLY_A_DRAW] it's only a draw. So when three pawns [s tag c5 1.6 ONLY_ONE_WINS] face three, [s tag b5 1.4 WHICH_ONE?] ask yourself:"""),
"tour_fou_h7_1": ("blancs", "Take his rook,|or run?",
"""[p """ + T3A + """] Take his [m Bg6] rook, [f g6h7 f1e2] [s tag h7 1.6 BOTH_HANG] or run? [h] [m Rh8+ brillant] [z h8 1.3 2.0] Neither! Rook to h8, [s tag e8 1.4 CHECK!] check! His king [m Ke7] steps aside, and your king [m Kxe2 brillant] [x ding] takes [s tag e2 1.6 ROOK_WON] his rook. Take [p """ + T3B + """] at once, [f g6h7] and he [s tag h7 1.8 ONLY_A_TRADE] takes yours: [s tag e2 1.4 NOTHING_WON] nothing is won. Analyze your [s tag d4 1.6 YOUR_GAME] own game, free. So when your rook [s tag h7 1.6 ATTACKED] is attacked, look for the check, [s tag h8 1.4 CHECK_FIRST] then ask yourself:"""),
"pion_e6_push_1": ("blancs", "Take his pawn,|or push?",
"""[p """ + P4A + """] Take [m c6] his [f c6d5] pawn, [s tag d5 1.6 PAWN_ATTACKED] or push? [h] [m e6 brillant] [z e6 1.3 2.0] Push the e-pawn! He [m dxe6] takes, you [m dxc6] take on c6, [f c6c8] and the c-pawn [s tag c8 1.6 IT_RUNS_HOME] runs home: his king [s tag g8 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + P4B + """] on c6 [f d5c6] at once, and [s tag c6 1.8 ONLY_A_DRAW] it's only a draw. So when one [s tag d5 1.6 PAWN_ATTACKED] of your pawns is attacked, [s tag e5 1.4 WHICH_ONE?] ask yourself:"""),
"tours_hang_d8_1_fr": ("blancs", "Tu prends sa tour,|ou tu fuis ?",
"""[p """ + T1A + """] Tu prends [m Nf6] sa [f f6d7 h2g3] tour, [s tag d7 1.6 DEUX_EN_PRISE] ou tu fuis ? [h] [m Rd8+ brillant] [z d8 1.3 2.0] Ni l'un ni l'autre ! Tour en d8, [s tag h8 1.4 ÉCHEC_!] échec ! Le roi [m Kh7] s'écarte, et le pion [m hxg3 brillant] [x ding] prend [s tag g3 1.6 TOUR_GAGNÉE] sa tour. Si tu [p """ + T1B + """] [f f6d7] prends tout de suite, [s tag d7 1.4 IL_REPREND] il prend [s tag d7 1.8 SIMPLE_ÉCHANGE] la tienne : [s tag g3 1.4 RIEN_DE_GAGNÉ] rien de gagné. Alors, quand ta tour [s tag d7 1.6 ATTAQUÉE] est attaquée, cherche l'échec, [s tag d8 1.4 L'ÉCHEC_D'ABORD] puis demande-toi :"""),
"percee_a6_1_fr": ("blancs", "Quel pion|tu pousses ?",
"""[p """ + P2A + """] Quel pion [m a6] tu [f a6b5 b5b6] [s tag b5 1.6 UN_SEUL_GAGNE] pousses ? [h] [m c6 brillant] [z c6 1.3 2.0] Le pion c ! Il [m bxc6] prend, tu [m bxa6] prends en a6, [f a6a8] et le pion a6 [s tag a8 1.6 IL_FILE] file à la promotion : son roi [s tag g8 1.6 ROI_TROP_LOIN] est trop loin. [x ding] Avec [p """ + P2B + """] le [f b5b6] pion b, ce n'est [s tag b6 1.8 NULLE_SEULEMENT] qu'une nulle. Alors, quand trois pions [s tag c5 1.6 UN_SEUL_GAGNE] en affrontent trois, [s tag b5 1.4 LEQUEL_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "tours_hang_d8_1": "Take his rook,|or save yours?",
    "percee_a6_1": "Which pawn|do you push?",
    "tour_fou_h7_1": "Analyze your game|blundercheck.app/try",
    "pion_e6_push_1": "Take his pawn,|or push?",
    "tours_hang_d8_1_fr": "Tu prends sa tour,|ou tu fuis ?",
    "percee_a6_1_fr": "Quel pion|tu pousses ?",
})

# 18/11 (Producteur) : file du Scénariste du 17/11 ; lignes revérifiées python-chess + Stockfish 16 (tous les coups blancs, toutes les réponses noires) ; RÉTENTION seule
D1A = "fen:2k5/ppp3q1/6BQ/8/8/8/PPPr4/1K6_b_-_-_0_1"       # avant …Rd2-h2 ; 1.Bf5+! +4,2 (Kb8/Kd8 perdent, Qd7 2.Qf8#) ; Qxh2 = 0 ; Qxg7?? Rh1#
D1B = "fen:2k5/ppp3q1/6BQ/8/8/8/PPP4r/1K6_w_-_-_1_2"
P2A = "fen:8/3pp3/1K6/3P1Pk1/8/8/8/8_b_-_-_0_1"             # avant …e7-e6 ; 1.fxe6! mat en 16 (toutes réponses perdent) ; dxe6 = 0 ; d6 = 0
P2B = "fen:8/3p4/1K2p3/3P1Pk1/8/8/8/8_w_-_-_0_2"
D3A = "fen:1k6/ppp5/1q3N2/Q7/8/8/1PPn4/2K5_b_-_-_0_1"       # avant …Nd2-c4 ; 1.Nd7+! +4,6 (Kc8/Ka8 puis Nxb6+) ; Qxb6 cxb6 = −0,1
D3B = "fen:1k6/ppp5/1q3N2/Q7/2n5/8/1PP5/2K5_w_-_-_1_2"
P4A = "fen:8/K7/8/1pp5/7k/1P1P4/8/8_b_-_-_0_1"              # avant …c5-c4 ; 1.dxc4! gagne (toutes réponses) ; bxc4 b4 = 0
P4B = "fen:8/K7/8/1p6/2p4k/1P1P4/8/8_w_-_-_0_2"
_S = {
"dame_fou_h6_1": ("blancs", "Take,|or run?",
"""[p """ + D1A + """] Take, [m Rh2] or [f h2h6 g7h6] [s tag h6 1.6 HIT_TWICE] run? [h] [m Bf5+ brillant] [z f5 1.3 2.0] Neither! Bishop to f5, [s tag c8 1.4 CHECK!] check! The king [m Kb8] steps aside, and your queen [m Qxh2 brillant] [x ding] takes [s tag h2 1.6 ROOK_WON] the rook. Take [p """ + D1B + """] his queen [f h6g7] at once, [s tag g7 1.6 TAKING_LOSES] and his rook [f h2h1] mates you. [s tag h1 1.4 MATE!] So when your queen [s tag h6 1.6 HIT_TWICE] is attacked twice, look for the check, [s tag f5 1.4 CHECK_FIRST] then ask yourself:"""),
"pions_fourchette_e6_1": ("blancs", "Which pawn|takes?",
"""[p """ + P2A + """] Which [m e6] pawn [f e6d5 e6f5] [s tag e6 1.6 ATTACKS_TWO] takes? [h] [m fxe6 brillant] [z e6 1.3 2.0] The f-pawn! He [m dxe6] takes back, and your [m d6 brillant] d-pawn [f d6d8] runs home: [s tag d8 1.6 IT_RUNS_HOME] his king [s tag g5 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + P2B + """] with [f d5e6] the d-pawn, and [s tag e6 1.8 ONLY_A_DRAW] it's only a draw. So when one pawn [s tag e6 1.6 ATTACKS_TWO] attacks two of yours, [s tag f5 1.4 WHICH_ONE?] ask yourself:"""),
"dame_cavalier_d7_1": ("blancs", "Take his queen,|or run?",
"""[p """ + D3A + """] Take his [m Nc4] queen, [f b6a5 c4a5] [s tag a5 1.6 HIT_TWICE] or run? [h] [m Nd7+ brillant] [z d7 1.3 2.0] Neither! Knight to d7, [s tag b8 1.4 CHECK!] check! It forks [f d7b8 d7b6] his king and his queen. The king [m Kc8] steps aside, and the knight [m Nxb6+ brillant] [x ding] takes [s tag b6 1.6 QUEEN_WON] the queen. Take [p """ + D3B + """] at once, [f a5b6] and [s tag b6 1.8 ONLY_A_TRADE] it's only a trade. Analyze your [s tag d4 1.6 YOUR_GAME] own game, free. So when two pieces [s tag a5 1.6 HIT_TWICE] attack your queen, look for a fork, [s tag d7 1.4 FORK_FIRST] then ask yourself:"""),
"pions_fourchette_c4_1": ("blancs", "Which pawn|takes?",
"""[p """ + P4A + """] Which [m c4] pawn [f c4b3 c4d3] [s tag c4 1.6 ATTACKS_TWO] takes? [h] [m dxc4 brillant] [z c4 1.3 2.0] The d-pawn! He [m bxc4] takes back, you [m bxc4 brillant] take on c4, [f c4c8] and the c-pawn [s tag c8 1.6 IT_RUNS_HOME] runs home. [x ding] Take [p """ + P4B + """] with [f b3c4] the b-pawn, and [s tag c4 1.8 ONLY_A_DRAW] it's only a draw. So when one pawn [s tag c4 1.6 ATTACKS_TWO] attacks two of yours, [s tag d3 1.4 WHICH_ONE?] ask yourself:"""),
"dame_fou_h6_1_fr": ("blancs", "Tu prends sa dame,|ou tu fuis ?",
"""[p """ + D1A + """] Tu prends [m Rh2] sa dame, [f h2h6 g7h6] [s tag h6 1.6 DEUX_ATTAQUES] ou tu fuis ? [h] [m Bf5+ brillant] [z f5 1.3 2.0] Ni l'un ni l'autre ! Fou [f g6f5] en f5, [s tag c8 1.4 ÉCHEC_!] échec ! Le roi [m Kb8] s'écarte, et ta dame [m Qxh2 brillant] [x ding] prend [s tag h2 1.6 TOUR_GAGNÉE] la tour. Si tu [p """ + D1B + """] prends sa dame [f h6g7] tout de suite, [s tag g7 1.6 PRENDRE_PERD] sa tour [f h2h1] te mate. [s tag h1 1.4 MAT_!] Alors, quand ta dame [s tag h6 1.6 DEUX_ATTAQUES] est attaquée deux fois, cherche l'échec, [s tag f5 1.4 L'ÉCHEC_D'ABORD] puis demande-toi :"""),
"pions_fourchette_e6_1_fr": ("blancs", "Quel pion|prend ?",
"""[p """ + P2A + """] Quel [m e6] pion prend [f e6d5 e6f5] [s tag e6 1.6 EN_ATTAQUE_DEUX] ? [h] [m fxe6 brillant] [z e6 1.3 2.0] Le pion f ! Il [m dxe6] reprend, et ton [m d6 brillant] pion d [f d6d8] file à la promotion : [s tag d8 1.6 IL_FILE] son roi [s tag g5 1.6 ROI_TROP_LOIN] est trop loin. [x ding] Avec [p """ + P2B + """] le [f d5e6] pion d, ce n'est [s tag e6 1.8 NULLE_SEULEMENT] qu'une nulle. Alors, quand un pion [s tag e6 1.6 EN_ATTAQUE_DEUX] en attaque deux des tiens, [s tag f5 1.4 LEQUEL_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "dame_fou_h6_1": "Take,|or run?",
    "pions_fourchette_e6_1": "Which pawn|takes?",
    "dame_cavalier_d7_1": "Analyze your game|blundercheck.app/try",
    "pions_fourchette_c4_1": "Which pawn|takes?",
    "dame_fou_h6_1_fr": "Tu prends sa dame,|ou tu fuis ?",
    "pions_fourchette_e6_1_fr": "Quel pion|prend ?",
})

# 19/11 (Producteur) : file du Scénariste du 18/11 ; lignes revérifiées python-chess + Stockfish 16 natif (tous les coups blancs, toutes les réponses noires) ; RÉTENTION seule
B1A = "fen:7k/1ppp4/8/1PPP4/8/2K5/8/8_b_-_-_0_1"             # avant …b7-b6 ; 1.d6! mat en 11 (toutes réponses perdent) ; cxb6 / c6 / roi = 0
B1B = "fen:7k/2pp4/1p6/1PPP4/8/2K5/8/8_w_-_-_0_2"
C2A = "fen:k7/2ppp3/8/2PP4/4P3/8/8/1K6_b_-_-_0_1"            # avant …e7-e6 ; 1.c6! mat en 14 (toutes réponses perdent) ; dxe6 / roi = 0
C2B = "fen:k7/2pp4/4p3/2PP4/4P3/8/8/1K6_w_-_-_0_2"
D3A = "fen:k7/3ppp2/8/3PPP2/8/8/8/K7_b_-_-_0_1"              # avant …f7-f6 ; 1.d6! mat en 12 ; exf6 / e6 / roi = 0
D3B = "fen:k7/3pp3/5p2/3PPP2/8/8/8/K7_w_-_-_0_2"
F4A = "fen:8/k4ppp/8/5PP1/7P/8/8/5K2_b_-_-_0_1"              # avant …h7-h6 ; 1.f6! mat en 16 ; gxh6 / g6 / h5 / roi = 0
F4B = "fen:8/k4pp1/7p/5PP1/7P/8/8/5K2_w_-_-_0_2"
_S = {
"percee_b_d_1": ("blancs", "Which pawn|do you push?",
"""[p """ + B1A + """] Which [m b6] pawn [f b6c5 d5d6] do [s tag c5 1.6 WHICH_PUSH?] you push? [h] [m d6 brillant] [z d6 1.3 2.0] The d-pawn! He [m cxd6] takes it, you [m cxb6 brillant] take on b6, [f b6b8] and your pawn [s tag b8 1.6 IT_RUNS_HOME] runs home: his king [s tag h8 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + B1B + """] at once, [f c5b6] and [s tag b6 1.8 ONLY_A_DRAW] it's only a draw. So when he moves [s tag b6 1.6 ONE_PAWN_MOVES] one pawn, [s tag d5 1.4 WHICH_ONE?] ask yourself:"""),
"pion_c6_push_1": ("blancs", "Take it,|or push?",
"""[p """ + C2A + """] Take [m e6] it, [f e6d5 c5c6] or [s tag d5 1.6 TAKE_OR_PUSH?] push? [h] [m c6 brillant] [z c6 1.3 2.0] Push! [f c6d7] Pawn to c6! He [m dxc6] takes it, your d-pawn [m dxe6 brillant] takes on e6, [f e6e8] and it [s tag e8 1.6 IT_RUNS_HOME] runs home: his king [s tag a8 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + C2B + """] at once, [f d5e6] and [s tag e6 1.8 ONLY_A_DRAW] it's only a draw. So when his pawn [s tag d5 1.6 PAWN_ATTACKED] attacks yours, [s tag c5 1.4 WHICH_ONE?] ask yourself:"""),
"percee_d_f_1": ("blancs", "Which pawn|runs?",
"""[p """ + D3A + """] Which [m f6] pawn [f f6e5 d5d6] [s tag e5 1.6 WHICH_RUNS?] runs? [h] [m d6 brillant] [z d6 1.3 2.0] The d-pawn! He [m exd6] takes it, you [m exf6 brillant] take on f6, [f f6f8] and that pawn [s tag f8 1.6 IT_RUNS_HOME] runs home: his king [s tag a8 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + D3B + """] at once, [f e5f6] and [s tag f6 1.8 ONLY_A_DRAW] it's only a draw. Analyze your [s tag d4 1.6 YOUR_GAME] own game, free. So when [s tag e5 1.6 ONLY_ONE_WINS] three pawns face three, [s tag d5 1.4 WHICH_ONE?] ask yourself:"""),
"pion_f6_push_1": ("blancs", "Push,|or take?",
"""[p """ + F4A + """] Push, [m h6] or [f h6g5 f5f6] [s tag g5 1.6 PUSH_OR_TAKE?] take? [h] [m f6 brillant] [z f6 1.3 2.0] Push! [f f6g7] Pawn to f6! He [m gxf6] takes it, you [m gxh6 brillant] take on h6, [f h6h8] and your pawn [s tag h8 1.6 IT_RUNS_HOME] runs home: his king [s tag a7 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + F4B + """] at once, [f g5h6] and [s tag h6 1.8 ONLY_A_DRAW] it's only a draw. So when a pawn [s tag g5 1.6 PAWN_ATTACKED] attacks yours, [s tag f5 1.4 WHICH_ONE?] ask yourself:"""),
"percee_b_d_1_fr": ("blancs", "Quel pion|tu pousses ?",
"""[p """ + B1A + """] Quel [m b6] pion [f b6c5 d5d6] tu [s tag c5 1.6 QUEL_PION_?] pousses ? [h] [m d6 brillant] [z d6 1.3 2.0] Le pion d ! Il [m cxd6] le prend, tu [m cxb6 brillant] prends en b6, [f b6b8] et ton pion [s tag b8 1.6 IL_FILE] file à la promotion : son roi [s tag h8 1.6 ROI_TROP_LOIN] est trop loin. [x ding] Si tu [p """ + B1B + """] prends [f c5b6] tout de suite, [s tag b6 1.8 NULLE_SEULEMENT] ce n'est qu'une nulle. Alors, quand il avance [s tag b6 1.6 UN_PION_AVANCE] un pion, [s tag d5 1.4 LEQUEL_?] demande-toi :"""),
"pion_c6_push_1_fr": ("blancs", "Tu prends,|ou tu pousses ?",
"""[p """ + C2A + """] Tu prends, [m e6] ou [f e6d5 c5c6] [s tag d5 1.6 PRENDRE_OU_POUSSER_?] tu pousses ? [h] [m c6 brillant] [z c6 1.3 2.0] Tu pousses ! Pion en c6 ! Il [m dxc6] le prend, ton pion d [m dxe6 brillant] prend en e6, [f e6e8] et il [s tag e8 1.6 IL_FILE] file à la promotion : son roi [s tag a8 1.6 ROI_TROP_LOIN] est trop loin. [x ding] Si tu [p """ + C2B + """] prends [f d5e6] tout de suite, [s tag e6 1.8 NULLE_SEULEMENT] ce n'est qu'une nulle. Alors, quand son pion [s tag d5 1.6 PION_ATTAQUÉ] attaque le tien, [s tag c5 1.4 LEQUEL_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "percee_b_d_1": "Which pawn|do you push?",
    "pion_c6_push_1": "Take it,|or push?",
    "percee_d_f_1": "Analyze your game|blundercheck.app/try",
    "pion_f6_push_1": "Push,|or take?",
    "percee_b_d_1_fr": "Quel pion|tu pousses ?",
    "pion_c6_push_1_fr": "Tu prends,|ou tu pousses ?",
})

# 20/11 (Producteur) : file du Scénariste du 19/11 (variantes des hits « pawn hits two » / « pawn forks two ») ; lignes revérifiées python-chess + Stockfish 16 natif d22 (tous les coups blancs, toutes les réponses noires) ; RÉTENTION seule
F6A = "fen:8/5pp1/2k5/4P1P1/8/8/8/7K_b_-_-_0_1"             # avant …f7-f6 ; 1.exf6! +34,8 (toutes réponses perdent) ; gxf6 = 0 ; autres ≈ −8 à −36
F6B = "fen:8/6p1/2k2p2/4P1P1/8/8/8/7K_w_-_-_0_2"
G4A = "fen:8/8/5K2/6pp/8/5P1P/8/k7_b_-_-_0_1"               # avant …g5-g4 ; 1.fxg4! +35,2 (toutes réponses perdent) ; hxg4 = 0 ; autres ≈ −33 à −35
G4B = "fen:8/8/5K2/7p/6p1/5P1P/8/k7_w_-_-_0_2"
D4A = "fen:8/4K3/8/2pp4/8/2P1P3/6k1/8_b_-_-_0_1"             # avant …d5-d4 ; 1.exd4! +35,4 (toutes réponses perdent) ; cxd4 = 0 ; autres perdent
D4B = "fen:8/4K3/8/2p5/3p4/2P1P3/6k1/8_w_-_-_0_2"
B6A = "fen:8/1p1p4/k7/P1P5/1K6/8/8/8_b_-_-_0_1"              # avant …b7-b6 ; 1.cxb6! +43 (3 réponses, toutes perdent) ; axb6 = 0 ; autres ≈ −33
B6B = "fen:8/3p4/kp6/P1P5/1K6/8/8/8_w_-_-_0_2"
_S = {
"pions_fourchette_f6_1": ("blancs", "Which pawn|takes?",
"""[p """ + F6A + """] Which [m f6] pawn [f f6e5 f6g5] [s tag f6 1.6 WHICH_PAWN?] takes? [h] [m exf6 brillant] [z f6 1.3 2.0] The e-pawn! He [m gxf6] takes back, your g-pawn [m g6 brillant] jumps to g6, [f g6g8] and it [s tag g8 1.6 IT_RUNS_HOME] runs home: his king [s tag c6 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + F6B + """] with [f g5f6] the g-pawn, and [s tag f6 1.8 ONLY_A_DRAW] he catches your [f c6d6] last pawn. So when [s tag f6 1.6 ATTACKS_TWO] his pawn forks two of yours, [s tag e5 1.4 WHICH_ONE?] ask yourself:"""),
"pions_fourchette_g4_1": ("blancs", "Which one|takes?",
"""[p """ + G4A + """] Which [m g4] one [f g4f3 g4h3] [s tag g4 1.6 WHICH_ONE?] takes? [h] [m fxg4 brillant] [z g4 1.3 2.0] The f-pawn! He [m hxg4] takes back, you [m hxg4 brillant] take again on g4, [f g4g8] and your pawn [s tag g8 1.6 IT_RUNS_HOME] runs home: his king [s tag a1 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + G4B + """] with [f h3g4] the h-pawn, and [s tag h5 1.8 ONLY_A_DRAW] his pawn runs too. So when he hits [s tag g4 1.6 HITS_TWO] two pawns at once, [s tag f3 1.4 WHICH_ONE?] ask yourself:"""),
"pions_fourchette_d4_1": ("blancs", "Take with|which pawn?",
"""[p """ + D4A + """] Take [m d4] with [f d4c3 d4e3] which [s tag d4 1.6 WHICH_PAWN?] pawn? [h] [m exd4 brillant] [z d4 1.3 2.0] The e-pawn! He [m cxd4] takes back, you [m cxd4 brillant] take again, [f d4d8] and your pawn [s tag d8 1.6 IT_RUNS_HOME] runs home: his king [s tag g2 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + D4B + """] with [f c3d4] the c-pawn, and [s tag c5 1.8 ONLY_A_DRAW] his c-pawn runs too. Analyze your [s tag d4 1.6 YOUR_GAME] own game, free. So when [s tag d4 1.6 HITS_TWO] a pawn steps in and hits two, [s tag e3 1.4 WHICH_ONE?] ask yourself:"""),
"pions_fourchette_b6_1": ("blancs", "Which of the two|takes?",
"""[p """ + B6A + """] Which of [m b6] the two [f b6a5 b6c5] [s tag b6 1.6 WHICH_ONE?] takes? [h] [m cxb6 brillant] [z b6 1.3 2.0] The c-pawn! Now your a-pawn [f a5b6] guards it, [s tag b6 1.6 A-PAWN_GUARDS_IT] his king [m Kb7] can't touch it, and yours [m Kb5] walks in. [s tag b7 1.6 KING_STUCK] [x ding] Take [p """ + B6B + """] with [f a5b6] the a-pawn, and his king [s tag b6 1.8 ONLY_A_DRAW] takes your pawn: [f a6b6] only a draw. So when [s tag b6 1.6 ONE_TARGET] two pawns share one target, [s tag c5 1.4 WHICH_ONE?] ask yourself:"""),
"pions_fourchette_f6_1_fr": ("blancs", "Quel pion|prend ?",
"""[p """ + F6A + """] Quel [m f6] pion prend [f f6e5 f6g5] [s tag f6 1.6 QUEL_PION_?] ? [h] [m exf6 brillant] Le pion e ! [z f6 1.3 2.0] Il [m gxf6] reprend, ton pion g [m g6 brillant] saute en g6, [f g6g8] et il file [s tag g8 1.6 IL_FILE] à la promotion : son roi [s tag c6 1.6 ROI_TROP_LOIN] est trop loin. [x ding] Si tu [p """ + F6B + """] prends [f g5f6] avec le pion g, [s tag f6 1.8 NULLE_SEULEMENT] il rattrape [f c6d6] ton dernier pion. Alors, [s tag f6 1.6 EN_VISE_DEUX] quand son pion en vise deux, [s tag e5 1.4 LEQUEL_?] demande-toi :"""),
"pions_fourchette_d4_1_fr": ("blancs", "Avec quel pion|tu prends ?",
"""[p """ + D4A + """] Avec [m d4] quel pion [f d4c3 d4e3] [s tag d4 1.6 QUEL_PION_?] tu prends ? [h] [m exd4 brillant] [z d4 1.3 2.0] Le pion e ! Il [m cxd4] reprend, tu [m cxd4 brillant] reprends en d4, [f d4d8] et ton pion [s tag d8 1.6 IL_FILE] file à la promotion : son roi [s tag g2 1.6 ROI_TROP_LOIN] est trop loin. [x ding] Si tu [p """ + D4B + """] prends [f c3d4] avec le pion c, [s tag c5 1.8 NULLE_SEULEMENT] son pion c file aussi. Alors, [s tag d4 1.6 VISE_DEUX] quand il pousse et vise deux pions, [s tag e3 1.4 LEQUEL_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "pions_fourchette_f6_1": "Which pawn|takes?",
    "pions_fourchette_g4_1": "Which one|takes?",
    "pions_fourchette_d4_1": "Analyze your game|blundercheck.app/try",
    "pions_fourchette_b6_1": "Which of the two|takes?",
    "pions_fourchette_f6_1_fr": "Quel pion|prend ?",
    "pions_fourchette_d4_1_fr": "Avec quel pion|tu prends ?",
})

# 21/11 (Producteur) : file variée du Scénariste du 20/11 (pions h6 ; tour + Fe3+ ; sous-promotion d8=N+ ; pat par Rb8+) ; lignes revérifiées python-chess + Stockfish 16 (tous les coups blancs, toutes les réponses noires) ; E4 : avant-coup corrigé …Df8-c5 (…Dc8 de la fiche = roi blanc en échec, position illégale) ; RÉTENTION seule
H6A = "fen:8/5pp1/3k4/7P/7P/3K4/8/8_b_-_-_0_1"               # avant …g7-g6 ; 1.h6! mat en 15 (toutes réponses perdent) ; hxg6 = 0 ; Ke4 = 0 ; autres ≈ −6 à −8
H6B = "fen:8/5p2/3k2p1/7P/7P/3K4/8/8_w_-_-_0_2"
E3A = "fen:3r4/2p1R3/2K5/8/3k4/8/6p1/2B5_b_-_-_0_1"          # avant …Td8-e8 ; 1.Be3+! +33,6 (Kc4/Kd3/Kc3 : toutes perdent) ; Rxe8 = 0 ; Rg7/Rd7+/Bb2+ ≈ 0 ; autres perdent
E3B = "fen:4r3/2p1R3/2K5/8/3k4/8/6p1/2B5_w_-_-_1_2"
D8A = "fen:8/q2P1k2/3K1P2/4B3/8/8/8/8_b_-_-_0_1"             # avant …Da7-b7 ; 1.d8=N+! mat (Kg8/Kf8/Ke8/Kg6 : toutes matées) ; d8=Q = 0 (perpétuel) ; autres perdent
D8B = "fen:8/1q1P1k2/3K1P2/4B3/8/8/8/8_w_-_-_1_2"
B8A = "fen:k4q2/8/KR6/p7/8/8/8/8_b_-_-_0_1"                  # avant …Df8-c5 ; 1.Rb8+! Kxb8 (seul coup) = pat (python-chess is_stalemate) ; tous les autres coups ≤ −35
B8B = "fen:k7/8/KR6/p1q5/8/8/8/8_w_-_-_1_2"
_S = {
"pions_pousser_h6_1": ("blancs", "Push,|or take?",
"""[p """ + H6A + """] Push, [m g6] or [f g6h5 h5h6] [s tag h6 1.6 PUSH_OR_TAKE?] take? [h] [m h6 brillant] [z h6 1.3 2.0] Push! Your pawn [m Ke6] runs [f h6h8] home, [m h7 brillant] and his king [s tag e6 1.6 KING_TOO_FAR] is too far. [x ding] Take [p """ + H6B + """] his pawn, [f h5g6] and he [s tag g6 1.8 ONLY_A_DRAW] takes back: it's [f f7g6] only a draw. So when his pawn [s tag g6 1.6 PAWN_ATTACKED] hits yours, [s tag h5 1.4 PUSH_OR_TAKE?] ask yourself:"""),
"tour_fou_e3_1": ("blancs", "Take|his rook?",
"""[p """ + E3A + """] Take [m Re8] his [f e8e7 c1e3] [s tag e8 1.6 TAKE_HIS_ROOK?] rook? [h] [m Be3+ brillant] [z e3 1.3 2.0] No! Bishop to e3, [f e3d4] check! His king [m Kd3] runs, and [m Rxe8 brillant] his rook [s tag e8 1.6 ROOK_FALLS] falls for free. [f e3g1] [s tag g1 1.6 G1_COVERED] [x ding] Take [p """ + E3B + """] at once, [f e7e8] and his pawn [f g2g1] queens: [s tag g2 1.8 ONLY_A_DRAW] only a draw. So when [s tag e7 1.6 ROOK_HANGS] your rook hangs, [s tag e8 1.4 TAKE_HIS_ROOK?] ask yourself:"""),
"sous_promotion_d8_1": ("blancs", "Queen,|or knight?",
"""[p """ + D8A + """] Queen, [m Qb7] or [f b7d7 d7d8] [s tag d8 1.6 QUEEN?_KNIGHT?] knight? [h] [m d8=N+ brillant] [z d8 1.3 2.0] Knight! It checks [f d8f7 d8b7] the king, [m Kf8] he steps away, and [m Nxb7 brillant] [s tag b7 1.6 HIS_QUEEN_FALLS] his queen falls. [x ding] [p """ + D8B + """] Queen? He [f b7b4] checks [s tag b4 1.8 ONLY_A_DRAW] you [f b4c4] forever: only a draw. [s tag d4 1.6 YOUR_GAME] Analyze your own game, [f d7d8] free. [s tag d7 1.6 LAST_RANK] So when a pawn reaches the last rank, [s tag d8 1.4 QUEEN_OR_KNIGHT?] ask yourself:"""),
"pat_tour_b8_1": ("blancs", "Which move|saves the game?",
"""[p """ + B8A + """] Which move [m Qc5] saves [f c5b6 b6b8] [s tag b8 1.6 WHICH_MOVE?] the game? [h] [m Rb8+ brillant] [z b8 1.3 2.0] Rook to b8, check! He [m Kxb8] has to take, [f c5a7 c5b5] [s tag a6 1.6 NO_MOVES] and you have no moves: [x impact] [s tag b8 1.8 STALEMATE] stalemate. Any other [p """ + B8B + """] move, [f c5b6] and he [s tag c5 1.6 HE_WINS] wins. So when [f c5a7] you are lost, [s tag b8 1.4 WHICH_MOVE?] ask yourself:"""),
"tour_fou_e3_1_fr": ("blancs", "Tu prends|sa tour ?",
"""[p """ + E3A + """] Tu prends [m Re8] sa [f e8e7 c1e3] [s tag e8 1.6 TU_PRENDS_?] tour ? [h] [m Be3+ brillant] [z e3 1.3 2.0] Non ! Fou en e3, [f e3d4] échec ! Son roi [m Kd3] s'écarte, et [m Rxe8 brillant] sa tour [s tag e8 1.6 TOUR_PERDUE] tombe. [f e3g1] [s tag g1 1.6 G1_COUVERT] [x ding] Si tu [p """ + E3B + """] prends tout de suite, [f e7e8] son pion devient [f g2g1] dame : [s tag g2 1.8 NULLE_SEULEMENT] nulle seulement. Alors, [s tag e7 1.6 TOUR_EN_PRISE] quand ta tour est en prise, [s tag e8 1.4 TU_PRENDS_?] demande-toi :"""),
"sous_promotion_d8_1_fr": ("blancs", "Dame|ou cavalier ?",
"""[p """ + D8A + """] Dame [m Qb7] ou [f b7d7 d7d8] [s tag d8 1.6 DAME_?_CAVALIER_?] cavalier ? [h] [m d8=N+ brillant] [z d8 1.3 2.0] Cavalier ! Il fait [f d8f7 d8b7] échec au roi, [m Kf8] le roi s'écarte, et [m Nxb7 brillant] [s tag b7 1.6 SA_DAME_TOMBE] sa dame tombe. [x ding] [p """ + D8B + """] En dame ? Il te [f b7b4] fait échec [f b4c4] sans fin : [s tag b4 1.8 NULLE_SEULEMENT] nulle seulement. Alors, [s tag d7 1.6 DERNIÈRE_RANGÉE] quand un pion arrive au bout, [s tag d8 1.4 DAME_OU_CAVALIER_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "pions_pousser_h6_1": "Push,|or take?",
    "tour_fou_e3_1": "Take|his rook?",
    "sous_promotion_d8_1": "Analyze your game|blundercheck.app/try",
    "pat_tour_b8_1": "Which move|saves the game?",
    "tour_fou_e3_1_fr": "Tu prends|sa tour ?",
    "sous_promotion_d8_1_fr": "Dame|ou cavalier ?",
})

# 22/11 (Producteur) : file variée du Scénariste du 21/11 (pions d6 ; tour « gratuite » e6 + Dg7# ; quiz tour clouée c4 ; dames face à face + Cc4+) ; lignes revérifiées python-chess + Stockfish 16 (tous les coups blancs, toutes les réponses noires) ; RÉTENTION seule
D6A = "fen:3k4/3p4/p5K1/2P1P3/8/8/8/8_b_-_-_0_1"             # avant …d7-d6 ; 1.cxd6! +35 (Ke8/Kc8/Kd7/a5 : toutes perdent) ; exd6 = 0 ; Kf6/Kf5 = 0 ; c6/e6 ≈ 0 ; coups de roi ≈ −7
D6B = "fen:3k4/8/p2p2K1/2P1P3/8/8/8/8_w_-_-_0_2"
T6A = "fen:6R1/7k/5r2/3q4/6QK/8/8/8_b_-_-_0_1"               # avant …Tf6-e6 ; 1.Qg7# seul gagnant ; Qxe6 Qxe6 −3,05 ; Rg7+ = 0 ; autres perdent
T6B = "fen:6R1/7k/4r3/3q4/6QK/8/8/8_w_-_-_1_2"
C4A = "fen:4r1k1/8/b7/8/4R3/8/P6P/4K3_b_-_-_0_1"             # avant …Fa6-c4 ; 1.Rxc4 illégal (clouée) ; 1.Rxe8+ +6,5 (Kf7/Kg7/Kh7) ; autres ≤ −6
C4B = "fen:4r1k1/8/8/8/2b1R3/8/P6P/4K3_w_-_-_1_2"
N4A = "fen:8/8/1k1Nq3/5n2/8/3Q4/2K5/8_b_-_-_0_1"             # avant …De6-e3 ; 1.Nc4+! +35 seul gagnant (toutes réponses perdent) ; Qxe3+ = 0 ; Qb5+ ≈ 0
N4B = "fen:8/8/1k1N4/5n2/8/3Qq3/2K5/8_w_-_-_1_2"
_S = {
"pions_fourchette_d6_1": ("blancs", "Which|takes?",
"""[p """ + D6A + """] Which [m d6] [f d6c5 d6e5] [s tag d6 1.6 WHICH_TAKES?] takes? [h] [m cxd6 brillant] [z d6 1.3 2.0] The c-pawn! Then [m Kd7] the e-pawn [f e5e8] runs [m Kf7 brillant] home. [s tag e5 1.6 IT_RUNS_HOME] [x ding] Take [p """ + D6B + """] with the e-pawn, [f e5d6] and his far pawn [f a6a1] runs: [s tag a6 1.8 ONLY_A_DRAW] only a draw. So when [s tag c5 1.6 BOTH_HANG] two of your pawns hang, [s tag e5 1.4 WHICH_TAKES?] ask yourself:"""),
"tour_libre_e6_1": ("blancs", "Take it,|or not?",
"""[p """ + T6A + """] Take [m Re6] it, [f g4e6] [s tag e6 1.6 FREE_ROOK?] or not? [h] [m Qg7# mat] [z g7 1.3 2.0] Don't! Queen to g7: [x impact] [s tag h7 1.6 MATE] checkmate! [f g8g7] Take [p """ + T6B + """] the [f d5e6] rook, [m Qxe6 gaffe] and his [m Qxe6] queen [s tag e6 1.8 QUEEN_LOST] takes yours. So when [f g4e6] a rook looks free, [s tag e6 1.4 FREE_ROOK?] ask yourself:"""),
"quiz_tour_clouee_c4_1": ("blancs", "Legal,|or not?",
"""[p """ + C4A + """] Legal, [m Bc4] [f e4c4] [s tag c4 1.6 ROOK_TAKES_BISHOP?] or not? [h] [f e8e1] [s tag e4 1.4 PINNED] Illegal: [m Rxe8+ brillant] [z e8 1.3 2.0] pinned! [f e8g8] Take his rook, [s tag e8 1.4 CHECK] check! [m Kf7] You're [s tag f7 1.6 WINNING] winning. [m Rc8 brillant] [f c8c4] Analyze your [s tag d4 1.6 YOUR_GAME] own game, [p """ + C4B + """] [f e4c4] free. So when [f e8e1] a capture looks easy, [s tag e4 1.4 LEGAL?] ask yourself:"""),
"dames_cavalier_c4_1": ("blancs", "Take,|or check?",
"""[p """ + N4A + """] Take, [m Qe3] [f e3d3] [s tag e3 1.6 TAKE?_CHECK?] or check? [h] [m Nc4+ brillant] [z c4 1.3 2.0] Check! Knight to c4 [f c4b6 c4e3] hits his king [m Kc6] and his [m Nxe3 brillant] queen. [s tag e3 1.6 QUEEN_WON] [x ding] Take [p """ + N4B + """] the queen, [f d3e3 f5e3] and it's [s tag e3 1.8 JUST_A_TRADE] just a trade. So when [f d3e3] queens face each other, [s tag e3 1.4 TAKE_OR_CHECK?] ask yourself:"""),
"tour_libre_e6_1_fr": ("blancs", "Tu la|prends ?",
"""[p """ + T6A + """] Tu la [m Re6] [f g4e6] [s tag e6 1.6 TOUR_GRATUITE_?] prends ? [h] [m Qg7# mat] [z g7 1.3 2.0] Non ! Dame en g7 : [x impact] [s tag h7 1.6 MAT] échec et mat ! [f g8g7] Si tu [p """ + T6B + """] prends [f d5e6] la tour, [m Qxe6 gaffe] sa dame [m Qxe6] [s tag e6 1.8 DAME_PERDUE] prend la tienne. Alors, [f g4e6] quand une tour semble gratuite, [s tag e6 1.4 TU_LA_PRENDS_?] demande-toi :"""),
"pions_fourchette_d6_1_fr": ("blancs", "Lequel|prend ?",
"""[p """ + D6A + """] Lequel [m d6] [f d6c5 d6e5] [s tag d6 1.6 LEQUEL_PREND_?] prend ? [h] [m cxd6 brillant] [z d6 1.3 2.0] Le pion [s tag d6 1.4 PION_C] c ! Ensuite [m Kd7] le pion e [f e5e8] file [m Kf7 brillant] en dame. [s tag e5 1.6 LE_PION_FILE] [x ding] Si le pion e [p """ + D6B + """] prend, [f e5d6] son pion éloigné [f a6a1] file : [s tag a6 1.8 NULLE_SEULEMENT] nulle seulement. Alors, [s tag c5 1.6 DEUX_EN_PRISE] quand deux de tes pions sont attaqués, [s tag e5 1.4 LEQUEL_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "pions_fourchette_d6_1": "Which|takes?",
    "tour_libre_e6_1": "Take it,|or not?",
    "quiz_tour_clouee_c4_1": "Analyze your game|blundercheck.app/try",
    "dames_cavalier_c4_1": "Take,|or check?",
    "tour_libre_e6_1_fr": "Tu la|prends ?",
    "pions_fourchette_d6_1_fr": "Lequel|prend ?",
})

# 23/11 (Producteur) : file variée du Scénariste du 22/11 (pions e6 ; deux pièces sur la tour e6 ; pat par Th2+ ; quiz fou contre cavalier 1.Fb7#) ; lignes revérifiées python-chess + Stockfish 16 (tous les coups blancs, toutes les réponses noires) ; RÉTENTION seule
E6A = "fen:8/2k2p2/8/4PP2/3p4/8/4K3/8_b_-_-_0_1"             # avant …f7-f6 ; 1.e6! +7,2 d18 seul gagnant (Kd8/Kc8/Kb8/Kb7/Kd6/Kc6/Kb6/d3+ : toutes perdent) ; exf6 = 0 ; coups de roi perdent
E6B = "fen:8/2k5/5p2/4PP2/3p4/8/4K3/8_w_-_-_0_2"
R6A = "fen:3k4/3p4/1r6/2N5/3KR3/8/8/8_b_-_-_0_1"             # avant …Tb6-e6 ; 1.Nxe6+! +34 seul gagnant (dxe6/Ke8/Kc8/Ke7 : toutes perdent) ; Rxe6 = 0 ; autres ≤ 0
R6B = "fen:3k4/3p4/4r3/2N5/3KR3/8/8/8_w_-_-_1_2"
H2A = "fen:8/4q3/8/p7/8/8/6R1/5K1k_b_-_-_0_1"                # avant …De7-e3 ; 1.Rh2+! Kxh2 (seul coup) = pat (is_stalemate) ; tous les autres ≤ −34
H2B = "fen:8/8/8/p7/8/4q3/6R1/5K1k_w_-_-_1_2"
B7A = "fen:k1B5/2K5/2n5/8/8/8/8/8_b_-_-_0_1"                 # avant …Cc6-a7 ; 1.Bb7# seul mat (is_checkmate) ; tout le reste = 0
B7B = "fen:k1B5/n1K5/8/8/8/8/8/8_w_-_-_1_2"
_S = {
"pions_pousser_e6_1": ("blancs", "Push,|or take?",
"""[p """ + E6A + """] Push, [m f6] or [f f6e5] [s tag e5 1.6 PUSH_OR_TAKE?] take? [h] [m e6 brillant] [z e6 1.3 2.0] Push! His king [m Kd8] is stuck, [f e2d4] and yours [m Kd3 brillant] takes the d-pawn. [s tag d4 1.6 WINS_D-PAWN] [x ding] Take [p """ + E6B + """] instead, [f e5f6] and it's [s tag f6 1.8 ONLY_A_DRAW] a draw. So when his pawn [s tag f6 1.6 PAWN_ATTACKED] hits yours, [s tag e5 1.4 PUSH_OR_TAKE?] ask yourself:"""),
"tour_deux_pieces_e6_1": ("blancs", "Which of the two|takes?",
"""[p """ + R6A + """] Which of [m Re6] the two [f c5e6 e4e6] [s tag e6 1.6 WHICH_TAKES?] takes? [h] [m Nxe6+ brillant] [z e6 1.3 2.0] The knight, with check! Pawn [m dxe6] takes knight, [f e4e6] rook [m Rxe6 brillant] takes pawn: [s tag e6 1.6 WINNING] you win. [x ding] Rook takes [p """ + R6B + """] first? [f d7e6] His pawn [s tag d7 1.8 PAWN_TAKES_BACK] takes back: a draw. So when [f c5e6 e4e6] two pieces hit a rook, [s tag e6 1.4 WHICH_TAKES?] ask yourself:"""),
"pat_tour_h2_1": ("blancs", "Which move|saves it?",
"""[p """ + H2A + """] Which [m Qe3] move [f e3f2] [s tag f1 1.6 LOST_GAME] saves it? [h] [m Rh2+ brillant] [z h2 1.3 2.0] Rook to h2, check! He [m Kxh2] must take. Now you [s tag f1 1.6 NO_MOVES] have no move: [x impact] [s tag h2 1.8 STALEMATE] stalemate! Analyze your [s tag d4 1.6 YOUR_GAME] own game, [p """ + H2B + """] [f g2f2] free. So when [f e3f2] you're lost, [s tag f1 1.4 WHICH_MOVE?] ask yourself:"""),
"quiz_fou_cavalier_b7_1": ("blancs", "Is it a draw,|or checkmate?",
"""[p """ + B7A + """] Is it [m Na7] a draw, [f a7a8] [s tag a7 1.6 HIS_OWN_KNIGHT] or checkmate? [h] [m Bb7# mat] [z b7 1.3 2.0] Checkmate! [x impact] His own knight [f a7a8] blocks his king. [s tag a8 1.6 MATE] Bishop to b7: [f c7b8] mate! It isn't [s tag b7 1.6 NOT_A_DRAW] a draw: [p """ + B7B + """] mate is [f c8b7] still possible. So when [s tag a7 1.6 ONE_PIECE_EACH] each side has one piece, [s tag a8 1.4 DRAW_OR_MATE?] ask yourself:"""),
"pions_pousser_e6_1_fr": ("blancs", "Tu pousses|ou tu prends ?",
"""[p """ + E6A + """] Tu pousses [m f6] ou [f f6e5] [s tag e5 1.6 POUSSER_OU_PRENDRE_?] tu prends ? [h] [m e6 brillant] [z e6 1.3 2.0] Pousse ! Son roi [m Kd8] est coincé, [f e2d4] et le tien [m Kd3 brillant] prend le pion d. [s tag d4 1.6 PION_D_GAGNÉ] [x ding] Si tu [p """ + E6B + """] prends, [f e5f6] c'est [s tag f6 1.8 NULLE_SEULEMENT] nulle. Alors, quand son pion [s tag f6 1.6 PION_ATTAQUÉ] attaque le tien, [s tag e5 1.4 POUSSER_OU_PRENDRE_?] demande-toi :"""),
"pat_tour_h2_1_fr": ("blancs", "Quel coup|te sauve ?",
"""[p """ + H2A + """] Quel coup [m Qe3] te [f e3f2] [s tag f1 1.6 PERDU_?] sauve ? [h] [m Rh2+ brillant] [z h2 1.3 2.0] Tour en h2, [f h2h1] échec ! Il [m Kxh2] doit la prendre. Et tu n'as [s tag f1 1.6 PLUS_DE_COUP] plus de coup : [x impact] [s tag h2 1.8 PAT] pat ! [p """ + H2B + """] [f g2f2] [s tag g2 1.6 LES_AUTRES_PERDENT] Alors, quand tu es perdu, [f e3f2] [s tag f1 1.4 QUEL_COUP_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "pions_pousser_e6_1": "Push,|or take?",
    "tour_deux_pieces_e6_1": "Which of the two|takes?",
    "pat_tour_h2_1": "Analyze your game|blundercheck.app/try",
    "quiz_fou_cavalier_b7_1": "Is it a draw,|or checkmate?",
    "pions_pousser_e6_1_fr": "Tu pousses|ou tu prends ?",
    "pat_tour_h2_1_fr": "Quel coup|te sauve ?",
})

# 24/11 (Producteur) : file variée du Scénariste du 23/11 (pion f4 qui attaque deux pions ; tour a3 « gratuite », 1.Ff5# ; échec perpétuel 1.Df7+ ; dames face à face, 1.Fe4+) ; lignes revérifiées python-chess + Stockfish 16 d14 (tous les coups blancs) ; RÉTENTION seule
F4A = "fen:8/6K1/4p3/5p2/8/4P1P1/2k5/8_b_-_-_0_1"            # avant …f5-f4 ; 1.exf4! +35,8 seul gagnant ; gxf4 = 0 ; g4 −4,2
F4B = "fen:8/6K1/4p3/8/5p2/4P1P1/2k5/8_w_-_-_0_2"
A3A = "fen:5Q2/7k/4B3/3K4/8/7r/8/q7_b_-_-_0_1"               # avant …Th3-a3 ; 1.Bf5# seul mat (is_checkmate) ; échecs = 0 ; Qxa3 Qxa3 perd la dame
A3B = "fen:5Q2/7k/4B3/3K4/8/r7/8/q7_w_-_-_1_2"
P8A = "fen:5Q2/7k/6pp/2r5/4q3/8/8/K7_b_-_-_0_1"              # avant …Tc5-c3 ; 1.Qf7+ = 0 seul coup qui tient (Kh8 forcé, 2.Qf8+ Kh7 forcé : répétition) ; tous les autres −mat
P8B = "fen:5Q2/7k/6pp/8/4q3/2r5/8/K7_w_-_-_1_2"
C2A = "fen:8/2q5/5K2/3B4/8/3k4/7Q/8_b_-_-_0_1"               # avant …Dc7-c2 ; 1.Be4+! +34,5 seul gagnant (Kxe4 Qxc2+) ; Qxc2+ Kxc2 = 0
C2B = "fen:8/8/5K2/3B4/8/3k4/2q4Q/8_w_-_-_1_2"
_S = {
"pions_fourchette_f4_1": ("blancs", "Which of your|pawns takes?",
"""[p """ + F4A + """] Which of [m f4] your pawns [f f4e3 f4g3] [s tag f4 1.6 WHICH_TAKES?] takes? [h] The [m exf4 brillant] e-pawn! [z f4 1.3 2.0] Then [m Kd3] your king [f g7f6] runs [m Kf6 brillant] to e6 and [s tag e6 1.6 EATS_E-PAWN] eats his pawn. [x ding] [p """ + F4B + """] [f g3f4] Take with the g-pawn? [s tag g3 1.4 OR_THIS_ONE?] His king [f c2e3] takes your [s tag e3 1.8 ONLY_A_DRAW] other pawn: a draw. [f f4e3 f4g3] So when one pawn hits two of yours, [s tag f4 1.4 WHICH_TAKES?] ask yourself:"""),
"tour_libre_a3_1": ("blancs", "Take it,|or not?",
"""[p """ + A3A + """] Take [m Ra3] it, or [f f8a3] [s tag a3 1.6 FREE_ROOK?] not? [h] Don't! [m Bf5# mat] [z h7 1.3 2.0] Bishop to f5: [x impact] [s tag h7 1.6 CHECKMATE] checkmate! [f f5h7] Take with [p """ + A3B + """] the queen, [f f8a3] and his queen [f a1a3] [s tag a1 1.6 QUEEN_LOST] takes yours. So when a rook [s tag a3 1.6 NOT_THE_ROOK] looks free, ask yourself:"""),
"perpetuel_f8_1": ("blancs", "Defend,|or check?",
"""[p """ + P8A + """] Defend, [m Rc3] or [f e4b1] [s tag c3 1.6 DOWN_A_ROOK] check? [h] [f f8f7] Check! [m Qf7+ brillant] [z h8 1.3 2.0] His king [m Kh8] must go back. Check [f f7f8] again! [s tag h8 1.6 CHECK_AGAIN] It repeats: [s tag h7 1.6 PERPETUAL] a draw. [x ding] Any [p """ + P8B + """] other move [f e4b1] gets you [s tag a1 1.6 OTHERS_GET_MATED] mated. Analyze your [s tag d4 1.6 YOUR_GAME] own game, free. So when [f c3c1] you're lost, [s tag a1 1.4 DEFEND_OR_CHECK?] ask yourself:"""),
"dames_fou_c2_1": ("blancs", "Take,|or check?",
"""[p """ + C2A + """] Take, [m Qc2] or [f h2c2 c2h2] [s tag c2 1.6 TAKE_OR_CHECK?] check? [h] Check! [m Be4+ brillant] [z e4 1.3 2.0] Bishop to e4. His king [m Kxe4] takes it, [f h2c2] and you [m Qxc2+ brillant] win his queen. [s tag c2 1.6 WINS_THE_QUEEN] [x ding] Trade [p """ + C2B + """] queens? [f h2c2] Only a bishop [s tag d5 1.8 ONLY_A_DRAW] is left: a draw. [f h2c2 c2h2] So when both queens hang, [s tag c2 1.4 TAKE_OR_CHECK?] ask yourself:"""),
"tour_libre_a3_1_fr": ("blancs", "Tu la prends,|ou pas ?",
"""[p """ + A3A + """] Tu la [m Ra3] prends, [f f8a3] [s tag a3 1.6 TOUR_GRATUITE_?] ou pas ? [h] Non ! [m Bf5# mat] [z h7 1.3 2.0] Fou en f5 : [x impact] [s tag h7 1.6 MAT] mat ! [f f5h7] Si tu prends [p """ + A3B + """] avec la dame, [f f8a3] sa dame [f a1a3] [s tag a1 1.6 DAME_PERDUE] prend la tienne. Alors, quand une tour [s tag a3 1.6 PAS_LA_TOUR] semble gratuite, demande-toi :"""),
"dames_fou_c2_1_fr": ("blancs", "Prendre,|ou échec ?",
"""[p """ + C2A + """] Prendre, [m Qc2] ou [f h2c2 c2h2] [s tag c2 1.6 PRENDRE_OU_ÉCHEC_?] échec ? [h] [m Be4+ brillant] Échec ! [z e4 1.3 2.0] Fou en e4. Son roi [m Kxe4] le prend, [f h2c2] et tu [m Qxc2+ brillant] gagnes sa dame. [s tag c2 1.6 GAGNE_LA_DAME] [x ding] Échanger [p """ + C2B + """] les dames ? [f h2c2] Il ne reste [s tag d5 1.8 NULLE_SEULEMENT] qu'un fou : nulle. [f h2c2 c2h2] Alors, quand deux dames sont en prise, [s tag c2 1.4 PRENDRE_OU_ÉCHEC_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "pions_fourchette_f4_1": "Which of your|pawns takes?",
    "tour_libre_a3_1": "Take it,|or not?",
    "perpetuel_f8_1": "Analyze your game|blundercheck.app/try",
    "dames_fou_c2_1": "Take,|or check?",
    "tour_libre_a3_1_fr": "Tu la prends,|ou pas ?",
    "dames_fou_c2_1_fr": "Prendre,|ou échec ?",
})

# 25/11 (Producteur) : file variée du Scénariste du 24/11 (tour attaquée deux fois, 1.Bxf6+ ; deux cavaliers + pion, 1.Nf7# ; pat de dame 1.Qh4+ vers /try ; quatre échecs, 1.Ra5#) ; lignes revérifiées python-chess + Stockfish 16 (tous les coups blancs) ; RÉTENTION seule
F6A = "fen:3q4/4k3/r7/1K6/8/2B2R2/8/8_b_-_-_0_1"              # avant …Ta6-f6 ; 1.Bxf6+ +32 seul gagnant ; Rxf6 −0,25 (Qd5+)
F6B = "fen:3q4/4k3/5r2/1K6/8/2B2R2/8/8_w_-_-_1_2"
H8A = "fen:8/6pk/5N1N/8/8/8/3K4/8_b_-_-_0_1"                  # avant …Rh7-h8 ; 1.Nf7# seul mat sur 20 coups
H8B = "fen:7k/6p1/5N1N/8/8/8/3K4/8_w_-_-_1_2"
H4A = "fen:6q1/8/3p3K/8/8/6pk/5Q2/8_b_-_-_0_1"                # avant …g3-g2 ; 1.Qh4+ = 0 seul coup qui tient (Kxh4 forcé, pat) ; autres −6,7 à −36
H4B = "fen:6q1/8/3p3K/8/8/7k/5Qp1/8_w_-_-_0_2"
A5A = "fen:8/k1K5/6Q1/p2R4/8/8/8/8_b_-_-_0_1"                 # avant …a5-a4 ; 4 échecs : Ra5# seul mat ; Qa6+ Kxa6 ; Qb6+ Ka8 ; Qg1+
A5B = "fen:8/k1K5/6Q1/3R4/p7/8/8/8_w_-_-_0_2"
_S = {
"tour_double_f6_1": ("blancs", "Which of your|pieces takes?",
"""[p """ + F6A + """] Which [m Rf6] of your pieces [f c3f6 f3f6] [s tag f6 1.6 WHICH_ONE?] takes? [h] The [m Bxf6+ brillant] bishop! Check! [z e7 1.3 2.0] His king [m Ke6] must move, [f f6d8] then the bishop [m Bxd8 brillant] takes his queen. [s tag d8 1.6 QUEEN_WON] [x ding] Take [p """ + F6B + """] with the rook? [f f3f6] His queen [f d8d5] escapes [s tag d5 1.6 QUEEN_ESCAPES] with check. [f c3f6 f3f6] So when a rook hangs twice, [s tag f6 1.4 WHICH_ONE?] ask yourself:"""),
"deux_cavaliers_h8_1": ("blancs", "Draw,|or checkmate?",
"""[p """ + H8A + """] Draw, [m Kh8] or [f f6h7] [s tag h8 1.6 DRAW?] checkmate? [h] Checkmate! [m Nf7# mat] [z h8 1.3 2.0] [x impact] Knight to f7. [s tag h8 1.6 CHECKMATE] [f f6g8] His own pawn [s tag g7 1.6 HIS_OWN_PAWN] blocks [f h8g7] the king. [p """ + H8B + """] [f f6h7] So when you only have two knights, [s tag h8 1.4 DRAW?] ask yourself:"""),
"pat_dame_h4_1": ("blancs", "Which move|saves you?",
"""[p """ + H4A + """] Which move [m g2] saves [f g2g1] [s tag g1 1.6 PAWN_QUEENS] you? [h] [m Qh4+ brillant] Queen to h4, check! [z h4 1.3 2.0] His king [m Kxh4] must take it. [f g8h7] Now you can't move: [s tag h6 1.6 STALEMATE] stalemate! [x ding] Any [p """ + H4B + """] other move [f f2g1] [s tag g1 1.6 OTHERS_LOSE] loses. Analyze your [s tag d4 1.6 YOUR_GAME] own game, free. So when [f g2g1] you're lost, [s tag h6 1.4 WHICH_MOVE?] ask yourself:"""),
"quel_echec_a5_1": ("blancs", "Which check|ends it?",
"""[p """ + A5A + """] Which check [m a4] ends [f d5a5] [s tag a7 1.6 4_CHECKS] it? [h] Rook [m Ra5# mat] to a5: [z a7 1.3 2.0] [x impact] [s tag a7 1.6 CHECKMATE] checkmate! [p """ + A5B + """] Queen [f g6a6] to a6? [s tag a6 1.4 KING_TAKES] His king takes it. Queen [f g6b6] to b6? [s tag a8 1.4 KING_ESCAPES] The king runs. [f g6a6 g6b6] So when you can check four ways, [s tag a7 1.4 WHICH_CHECK?] ask yourself:"""),
"tour_double_f6_1_fr": ("blancs", "Lequel|prend ?",
"""[p """ + F6A + """] Lequel [m Rf6] prend [f c3f6 f3f6] [s tag f6 1.6 LEQUEL_?] ? [h] Le fou ! [m Bxf6+ brillant] Échec ! [z e7 1.3 2.0] Son roi [m Ke6] bouge, [f f6d8] puis le fou [m Bxd8 brillant] prend sa dame. [s tag d8 1.6 DAME_GAGNÉE] [x ding] Avec [p """ + F6B + """] la tour ? [f f3f6] Sa dame [f d8d5] s'échappe [s tag d5 1.6 DAME_LIBRE] avec échec. [f c3f6 f3f6] Alors, quand une tour est attaquée deux fois, [s tag f6 1.4 LEQUEL_?] demande-toi :"""),
"pat_dame_h4_1_fr": ("blancs", "Quel coup|te sauve ?",
"""[p """ + H4A + """] Quel coup [m g2] te [f g2g1] [s tag g1 1.6 LE_PION_PROMEUT] sauve ? [h] [m Qh4+ brillant] Dame en h4, échec ! [z h4 1.3 2.0] Son roi [m Kxh4] doit la prendre. [f g8h7] Tu ne peux plus jouer : [s tag h6 1.6 PAT] pat ! [x ding] Tout [p """ + H4B + """] autre coup [f f2g1] [s tag g1 1.6 LES_AUTRES_PERDENT] est perdu. Alors, quand [f g2g1] tu es perdu, [s tag h6 1.4 QUEL_COUP_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "tour_double_f6_1": "Which of your|pieces takes?",
    "deux_cavaliers_h8_1": "Draw,|or checkmate?",
    "pat_dame_h4_1": "Analyze your game|blundercheck.app/try",
    "quel_echec_a5_1": "Which check|ends it?",
    "tour_double_f6_1_fr": "Lequel|prend ?",
    "pat_dame_h4_1_fr": "Quel coup|te sauve ?",
})

# 26/11 (Producteur) : file variée du Scénariste du 25/11 (dames face à face, 1.Be5+ ; tour f5 « gratuite », 1.Nf3# à la découverte ; échec perpétuel 1.Qe8+ Ka7 2.Qa4+ vers /try ; NEUF : gagner sans pater, 1.Qe1#) ; règle du 25/11 : 1er coup ≤ 0,5 s + zoom collé ; python-chess + Stockfish 16 d16 (tous les coups blancs) ; RÉTENTION seule
G3A = "fen:7B/K7/8/8/5k2/8/6q1/4Q3_b_-_-_0_1"                 # avant …Dg2-g3 ; 1.Be5+ mat en 11 seul gagnant ; Qxg3+ Kxg3 = 0 (matériel insuffisant) ; autres 0
G3B = "fen:7B/K7/8/8/5k2/6q1/8/4Q3_w_-_-_1_2"
F5A = "fen:8/2K5/5q2/8/8/7Q/7N/5r1k_b_-_-_0_1"                # avant …Tf1-f5 ; 1.Nf3# seul mat ; Qxf5 Qxf5 −96
F5B = "fen:8/2K5/5q2/5r2/8/7Q/7N/7k_w_-_-_1_2"
E8A = "fen:1k6/1pp3q1/1p6/8/4Q3/8/r7/1K6_b_-_-_0_1"           # avant …Ta2-f2 (menace Db2#) ; 1.Qe8+ = 0 (Ka7 et Kb8 seules réponses) ; Qc2 mat en 10, autres mat en 1-2
E8B = "fen:1k6/1pp3q1/1p6/8/4Q3/8/5r2/1K6_w_-_-_1_2"
E1A = "fen:8/8/4Q3/8/8/7K/8/6k1_b_-_-_0_1"                    # avant …Rg1-h1 ; 1.Qe1# seul mat ; pats : Qg8 Qg6 Qb6 Qg4 Qe3
E1B = "fen:8/8/4Q3/8/8/7K/8/7k_w_-_-_1_2"
_S = {
"dames_fou_g3_1": ("blancs", "Take,|or check?",
"""[p """ + G3A + """] Take, [m Qg3] [z g3 1.3 2.0] or [f g3e1 e1g3] [s tag g3 1.6 BOTH_HANG] check? [h] Check! [m Be5+ brillant] Bishop to e5. The queen [f e1e5] guards it, so his king [m Kg4] must step away. Then queen [m Qxg3+ brillant] [z g3 1.3 2.0] takes queen. [s tag g3 1.6 QUEEN_WON] [x ding] [p """ + G3B + """] Queen takes [f e1g3] first? Just [s tag f4 1.6 JUST_A_DRAW] a draw. [f g3e1 e1g3] So when both queens hang, [s tag g3 1.4 TAKE_OR_CHECK?] ask yourself:"""),
"tour_libre_f5_1": ("blancs", "Take it,|or not?",
"""[p """ + F5A + """] Take [m Rf5] [z f5 1.3 2.0] it, or [f h3f5] [s tag f5 1.6 FREE_ROOK?] not? [h] Don't! [m Nf3# mat] [x impact] Knight to f3: [s tag h1 1.6 CHECKMATE] checkmate! The queen [f h3h1] gives check, [s tag h2 1.6 DISCOVERED_CHECK] and he has no [z h1 1.3 2.0] escape. [s tag g1 1.4 NO_ESCAPE] [p """ + F5B + """] Take the rook? [f h3f5] His queen [f f6f5] [s tag f5 1.6 QUEEN_LOST] takes yours. [f h3f5] So when a rook looks free, [s tag f5 1.4 TAKE_IT?] ask yourself:"""),
"perpetuel_e8_1": ("blancs", "Defend,|or check?",
"""[p """ + E8A + """] Defend, [m Rf2] [z f2 1.3 2.0] or [f g7b2] [s tag b2 1.6 MATE_THREAT] check? [h] Check! [m Qe8+ brillant] Queen to e8. His king [m Ka7] goes to a7. Queen [m Qa4+ brillant] to a4, check! [z a7 1.3 2.0] [s tag a7 1.6 CHECK_AGAIN] The king [m Kb8] goes back. [f a4e8] Perpetual [s tag b8 1.6 PERPETUAL_CHECK] check: a draw. [x ding] [p """ + E8B + """] Defend? [f g7b2] He [s tag b2 1.6 DEFENDING_LOSES] mates you. Analyze your [s tag d4 1.6 YOUR_GAME] own game, free. So when [f g7b2] mate is coming, [s tag b2 1.4 DEFEND_OR_CHECK?] ask yourself:"""),
"ne_pas_pater_e1_1": ("blancs", "Which move|wins?",
"""[p """ + E1A + """] Which [m Kh1] [z h1 1.3 2.0] move [f h1g1] [s tag g1 1.6 1_SQUARE_LEFT] wins? [h] Queen [m Qe1# mat] [x impact] to e1: [s tag h1 1.6 CHECKMATE] checkmate! [f e1g1] He has no square [s tag g1 1.4 NO_ESCAPE] left. [p """ + E1B + """] Queen [f e6g6] to g6? [s tag g6 1.6 STALEMATE] Stalemate, [z h1 1.3 2.0] a draw. [f e6e1] So when you're up a queen, [s tag h1 1.4 WHICH_MOVE_WINS?] ask yourself:"""),
"tour_libre_f5_1_fr": ("blancs", "Tu la prends,|ou pas ?",
"""[p """ + F5A + """] Tu la [m Rf5] [z f5 1.3 2.0] prends, [f h3f5] [s tag f5 1.6 TOUR_LIBRE_?] ou pas ? [h] [m Nf3# mat] [x impact] Non ! Cavalier en f3 : [s tag h1 1.6 MAT] mat ! La dame [f h3h1] donne échec, [s tag h2 1.6 ÉCHEC_DÉCOUVERT] et il n'a [z h1 1.3 2.0] aucune case. [p """ + F5B + """] Tu prends [f h3f5] la tour ? Sa dame [f f6f5] [s tag f5 1.6 DAME_PERDUE] prend la tienne. [f h3f5] Alors, quand une tour est libre, [s tag f5 1.4 TU_LA_PRENDS_?] demande-toi :"""),
"dames_fou_g3_1_fr": ("blancs", "Tu prends,|ou échec ?",
"""[p """ + G3A + """] Tu prends, [m Qg3] [z g3 1.3 2.0] ou [f g3e1 e1g3] [s tag g3 1.6 DEUX_EN_PRISE] échec ? [h] [m Be5+ brillant] Échec ! [f e5f4] Fou en e5. La dame [f e1e5] le garde, son roi [m Kg4] doit s'écarter. Puis dame [m Qxg3+ brillant] [z g3 1.3 2.0] prend dame. [s tag g3 1.6 DAME_GAGNÉE] [x ding] [p """ + G3B + """] Dame prend [f e1g3] d'abord ? Seulement [s tag f4 1.6 SEULEMENT_NULLE] nulle. [f g3e1 e1g3] Alors, quand deux dames sont en prise, [s tag g3 1.4 TU_PRENDS_?] demande-toi :"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "dames_fou_g3_1": "Take,|or check?",
    "tour_libre_f5_1": "Take it,|or not?",
    "perpetuel_e8_1": "Analyze your game|blundercheck.app/try",
    "ne_pas_pater_e1_1": "Which move|wins?",
    "tour_libre_f5_1_fr": "Tu la prends,|ou pas ?",
    "dames_fou_g3_1_fr": "Tu prends,|ou échec ?",
})

# 27/11 (Producteur) : file du Scénariste du 26/11 (cavalier attaqué deux fois, 1.Qxe3# / 1.Bxe3 pat ; un cavalier chacun, 1.Nc7# ; six échecs, 1.Qb2# ;
# NEUF faux coup brillant : 1.Nf5+? Kc6! nulle, 1.Rb6+ gagne la dame) ; python-chess + Stockfish d18 (tous les coups blancs) ; RÉTENTION seule ;
# plan large à l'image 0, 1er coup + zoom à 0,3-0,4 s, fin sur « ask » / « demande-toi » avec retour à la position A, rien après
E3A = "fen:8/8/1B2K3/8/2n1k3/8/4Q3/8_b_-_-_0_1"                # avant …Cc4-e3 (roi noir en échec) ; 1.Qxe3# seul mat en 1 ; 1.Bxe3 pat
E3B = "fen:8/8/1B2K3/8/4k3/4n3/4Q3/8_w_-_-_1_2"
C7A = "fen:k7/8/1Kn1N3/8/8/8/8/8_b_-_-_0_1"                     # avant …Cc6-b8 ; 1.Nc7# seul coup gagnant (tous les autres = 0)
C7B = "fen:kn6/8/1K2N3/8/8/8/8/8_w_-_-_1_2"
B2A = "fen:8/8/3nK3/8/3Q4/B7/8/k7_b_-_-_0_1"                    # avant …Ka1-a2 ; 6 échecs, 1.Qb2# seul mat ; Qa1+ Kxa1 = 0 ; Qc4+ Nxc4 = 0
B2B = "fen:8/8/3nK3/8/3Q4/B7/k7/8_w_-_-_1_2"
B6A = "fen:7q/1R6/3k4/8/8/4N3/5K2/8_b_-_-_0_1"                  # avant …Dh8-h6 ; 1.Rb6+ +31 seul gagnant (Rxh6 après les 5 réponses) ; 1.Nf5+ Kc6! −0,3 (nulle)
B6B = "fen:8/1R6/3k3q/8/8/4N3/5K2/8_w_-_-_1_2"
_S = {
"cavalier_double_e3_1": ("blancs", "Which one|takes?",
"""[p """ + E3A + """] [f e2e4] Which [m Ne3] [z e3 1.3 1.2] one [s tag e3 1.4 WHICH_ONE?] takes? [h] The [m Bxe3] bishop? Stalemate, [s tag e4 1.6 STALEMATE] only a draw. [p """ + E3B + """] The queen [m Qxe3# mat] [x impact] takes: [s tag e4 1.6 CHECKMATE] checkmate! [f b6e3] So when a knight hangs twice, [p """ + E3A + """] ask"""),
"un_cavalier_chacun_c7_1": ("blancs", "Draw,|or checkmate?",
"""[p """ + C7A + """] [f b6a7] Draw, [m Nb8] [z b8 1.3 1.2] or [s tag a8 1.4 DRAW?] checkmate? [h] [m Nc7# mat] [x impact] Knight to c7: [s tag a8 1.6 CHECKMATE] checkmate! His own knight traps him. So [z a8 1.3 1.2] with one knight each, [p """ + C7A + """] ask"""),
"six_echecs_b2_1": ("blancs", "Which check|ends it?",
"""[p """ + B2A + """] [f d4a1] Which [m Ka2] [z a2 1.3 1.2] check [s tag d4 1.4 6_CHECKS] ends it? [h] Queen [m Qa1+] to a1? [m Kxa1] Just [s tag a1 1.4 JUST_A_DRAW] a draw. [p """ + B2B + """] Queen [m Qc4+] to c4? The knight [m Nxc4] [s tag c4 1.4 DRAW_AGAIN] takes. [p """ + B2B + """] Queen [m Qb2# mat] [x impact] [z b2 1.3 1.2] to b2: [s tag a2 1.6 CHECKMATE] checkmate! So with six checks, [p """ + B2A + """] ask"""),
"fausse_fourchette_b6_1": ("blancs", "Play the fork,|or not?",
"""[p """ + B6A + """] [f e3f5] Play [m Qh6] [z h6 1.3 1.2] the fork, [s tag f5 1.4 ROYAL_FORK?] or not? [h] Knight [m Nf5+] check! His king [m Kc6] goes to c6: you [m Nxh6] take the queen, he [m Kxb7] takes your rook. Just [s tag b7 1.4 ONLY_A_DRAW] a draw. [p """ + B6B + """] Rook [m Rb6+ brillant] to b6, check! [m Ke5] The queen [m Rxh6 brillant] [x impact] [z h6 1.3 1.2] is yours. [s tag h6 1.6 QUEEN_WON] So when a fork appears, [p """ + B6A + """] ask"""),
"un_cavalier_chacun_c7_1_fr": ("blancs", "Nulle,|ou mat ?",
"""[p """ + C7A + """] [f b6a7] Nulle, [m Nb8] [z b8 1.3 1.2] ou [s tag a8 1.4 NULLE_?] mat ? [h] Regarde ! [m Nc7# mat] [x impact] Cavalier en c7 : [s tag a8 1.6 MAT] mat ! Son propre cavalier [z a8 1.3 1.2] l'enferme. Alors, avec un cavalier chacun, [p """ + C7A + """] demande-toi"""),
"cavalier_double_e3_1_fr": ("blancs", "Lequel|prend ?",
"""[p """ + E3A + """] [f e2e4] Lequel [m Ne3] [z e3 1.3 1.2] prend ? [s tag e3 1.4 LEQUEL_?] [h] Le [m Bxe3] fou ? Pat, [s tag e4 1.6 PAT] seulement nulle. [p """ + E3B + """] La dame [m Qxe3# mat] [x impact] prend : [s tag e4 1.6 MAT] mat ! [f b6e3] Alors, quand un cavalier est attaqué deux fois, [p """ + E3A + """] demande-toi"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _S.items()})
QUESTIONS.update({
    "cavalier_double_e3_1": "Which one|takes?",
    "un_cavalier_chacun_c7_1": "Draw,|or checkmate?",
    "six_echecs_b2_1": "Which check|ends it?",
    "fausse_fourchette_b6_1": "Play the fork,|or not?",
    "un_cavalier_chacun_c7_1_fr": "Nulle,|ou mat ?",
    "cavalier_double_e3_1_fr": "Lequel|prend ?",
})

# 27/11 (test Scénariste carte blanche, demandé par Simon) : 5 exemples ; coups vérifiés python-chess (mat forcé)
ETA = "fen:5r1k/p5pp/7N/3Q4/8/8/8/6K1_w_-_-_0_1"      # 1.Qg8+! Rxg8 (seul coup) 2.Nf7# mat étouffé
ETB = "fen:3rr1k1/5ppp/8/8/8/8/4QPPP/4R1K1_w_-_-_0_1"  # 1.Qxe8+! Rxe8 (seul coup) 2.Rxe8# mat du couloir
FKA = "fen:2q3k1/5ppp/8/3N4/8/8/5PPP/6K1_w_-_-_0_1"    # 1.Ne7+ fourchette roi + dame
_T = {
"etouffe_h8_1": ("blancs", "Queen to the|corner?!",
"""[p """ + ETA + """] [f d5g8] Queen to [m Qg8+] [z g8 1.3 1.2] the corner? [s tag g8 1.4 SACRIFICE?] [h] He has to [m Rxg8] take. Now the knight [m Nf7# mat] [x impact] jumps: [s tag h8 1.6 SMOTHERED_MATE] checkmate! His own pieces trap the king. So when a king has no air, [p """ + ETA + """] ask"""),
"etouffe_h8_1_fr": ("blancs", "La dame|dans le coin ?!",
"""[p """ + ETA + """] [f d5g8] La dame [m Qg8+] [z g8 1.3 1.2] dans le coin ? [s tag g8 1.4 SACRIFICE_?] [h] Il doit [m Rxg8] prendre. Alors le cavalier [m Nf7# mat] [x impact] saute : [s tag h8 1.6 MAT_ÉTOUFFÉ] mat ! Ses propres pièces enferment le roi. Alors quand un roi n'a plus d'air, [p """ + ETA + """] demande-toi"""),
"dos_rang_e8_1": ("blancs", "Queen takes|a rook?",
"""[p """ + ETB + """] [f e2e8] Queen [m Qxe8+] [z e8 1.3 1.2] takes a rook? [s tag e8 1.4 FREE_QUEEN?] [h] The other rook [m Rxe8] takes back. Now our rook [m Rxe8# mat] [x impact] takes: [s tag g8 1.6 BACK_RANK_MATE] checkmate! Three pawns, no air. So before you relax, [p """ + ETB + """] ask"""),
"dos_rang_e8_1_fr": ("blancs", "La dame prend|une tour ?",
"""[p """ + ETB + """] [f e2e8] La dame [m Qxe8+] [z e8 1.3 1.2] prend une tour ? [s tag e8 1.4 DAME_GRATUITE_?] [h] L'autre tour [m Rxe8] reprend. Alors notre tour [m Rxe8# mat] [x impact] prend : [s tag g8 1.6 MAT_DU_COULOIR] mat ! Trois pions, plus d'air. Alors avant de te détendre, [p """ + ETB + """] demande-toi"""),
"methode_fourchette_d5_1": ("blancs", "Find the fork|in 3 seconds",
"""[p """ + FKA + """] [f d5e7] Find the fork [m Ne7+] [z e7 1.3 1.2] in three seconds. [s tag e7 1.4 FORK] [h] Here is the method. Before every move, ask three things. Any check? Any capture? Any threat? Start with the checks. [p """ + FKA + """] This knight has one. Knight to [m Ne7+] e7, check! The king has to [m Kh8] move, and the knight [m Nxc8] [x impact] takes the queen. [s tag c8 1.6 QUEEN_WON] Checks first, then captures, then threats. That is how you spot a fork in seconds, so try it on your next game."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _T.items()})
QUESTIONS.update({k: v[1] for k, v in _T.items()})

# 28/11 (Producteur) : file du Scénariste du 27/11 (tour a4 sans faire pat, 1.Rh4# / 1.Rxa2 pat ; TEST badge BLUNDER n° 1 : 1…Txh6?? −5,2, 1.Ra6+ ;
# tour g3 « gratuite » : 1.Qxg3? f1=D, 1.Qc6+ Kd8 2.Qc8# ; NEUF trois échecs ratés : 1.Be1!!) ; python-chess + Stockfish d22 (tous les coups blancs)
PA4A = "fen:8/8/8/8/R7/p7/8/5K1k_b_-_-_0_1"        # avant …a2 ; 1.Rh4# seul mat en 1 ; 1.Rxa2 pat
PA4B = "fen:8/8/8/8/R7/8/p7/5K1k_w_-_-_0_2"
BH6A = "fen:8/8/1kr4N/1P6/R6p/4p3/8/5K2_b_-_-_0_1"  # avant …Txh6?? (0,0 → +5,2) ; 1.Ra6+ seul gagnant, Rxh6 suit toujours
BH6B = "fen:8/8/1k5r/1P6/R6p/4p3/8/5K2_w_-_-_0_2"
TG3A = "fen:8/1K1kbpr1/8/8/8/8/5pQ1/8_b_-_-_0_1"   # avant …Tg3 ; 1.Qc6+ Kd8 (seul) 2.Qc8# ; 1.Qxg3? f1=D −5,5
TG3B = "fen:8/1K1kbp2/8/8/8/6r1/5pQ1/8_w_-_-_1_2"
TE1A = "fen:8/8/3K2P1/8/4p1k1/8/3B1q2/6R1_b_-_-_0_1"  # avant …Rh4 ; 1.Be1!! seul gagnant (mat annoncé) ; Rg4+ −35, Bg5+ −5, Rh1+ nulle
TE1B = "fen:8/8/3K2P1/8/4p2k/8/3B1q2/6R1_w_-_-_1_2"
_U = {
"ne_pas_pater_tour_a4_1": ("blancs", "Take this pawn,|or not?",
"""[p """ + PA4A + """] [f a3a1] Take [m a2] [z a2 1.3 1.2] this pawn, [f a4a2] or not? [h] Rook [m Rxa2] takes: [s tag h1 1.6 STALEMATE] stalemate! Only [z h1 1.3 1.2] a draw. [p """ + PA4B + """] [f a4h4] Rook to [m Rh4# mat] [x impact] h4: [s tag h1 1.6 CHECKMATE] checkmate! [f f1g2] So before you grab it, [p """ + PA4A + """] ask"""),
"badge_tour_h6_1": ("blancs", "Can you|punish this?",
"""[p """ + BH6A + """] [f c6h6] Can [m Rxh6] [z h6 1.3 1.2] you punish [s tag h6 1.4 BLUNDER_−5.2] this? [h] Check [m Ra6+] on a6! [f a6h6] He [m Kxb5] takes your pawn, and you [m Rxh6] [x impact] take [s tag h6 1.6 ROOK_WON] his rook! [p """ + BH6B + """] Run [m Ra6+] the [m Kc7] other way? Still [m Rxh6] [z h6 1.3 1.2] gone. So when he grabs a knight, [p """ + BH6A + """] ask"""),
"tour_libre_g3_1": ("blancs", "Take the free rook,|or not?",
"""[p """ + TG3A + """] [f g2g3] Take [m Rg3] [z g3 1.3 1.2] the free rook, [s tag g3 1.4 FREE_ROOK?] or not? [h] You [m Qxg3] take, and he makes [m f1=Q] [x impact] a [s tag f1 1.6 NEW_QUEEN] new queen! [p """ + TG3B + """] Queen [m Qc6+] to c6, check! He [m Kd8] runs. Queen [m Qc8# mat] [x impact] [z d8 1.3 1.2] to c8: [s tag d8 1.6 CHECKMATE] checkmate! So when a rook looks free, [p """ + TG3A + """] ask"""),
"trois_echecs_e1_1": ("blancs", "Three checks.|All three fail.",
"""[p """ + TE1A + """] [f g1g4 d2g5 g1h1] Three [m Kh4] [z h4 1.3 1.2] checks. [s tag h4 1.4 3_CHECKS] All three fail. [h] Rook [m Rg4+] check? The king [m Kxg4] just takes it. [s tag g4 1.2 1/3] [p """ + TE1B + """] Bishop [m Bg5+] check? He [m Kh5] steps back, you [m g7] push, your [m Qxg1] rook falls. [s tag g1 1.2 2/3] [p """ + TE1B + """] Last [m Rh1+] check? [m Kg4] You [m g7] push, he takes [m Qxd2+] your bishop: draw. [s tag d2 1.2 3/3] [p """ + TE1B + """] The winner [f d2e1] gives no check. Bishop [m Be1 brillant] [z f2 1.3 1.2] to e1! [f e1h4] His queen [s tag f2 1.4 PINNED] is pinned. He [m Qxe1] takes, you [m Rxe1] take back, [m Kg3] and your [m g7] [x impact] pawn runs. [s tag g8 1.6 NEW_QUEEN_NEXT] Did you see it?"""),
"ne_pas_pater_tour_a4_1_fr": ("blancs", "Tu prends ce pion,|ou pas ?",
"""[p """ + PA4A + """] [f a3a1] Tu prends [m a2] [z a2 1.3 1.2] ce pion, [f a4a2] ou pas ? [h] La tour [m Rxa2] [s tag h1 1.6 PAT] prend : pat ! Seulement nulle. [p """ + PA4B + """] [f a4h4] Tour en [m Rh4# mat] [x impact] h4 : [s tag h1 1.6 MAT] mat ! [f f1g2] Alors avant de le croquer, [p """ + PA4A + """] demande-toi"""),
"tour_libre_g3_1_fr": ("blancs", "Tu prends la tour,|ou pas ?",
"""[p """ + TG3A + """] [f g2g3] Tu prends [m Rg3] [z g3 1.3 1.2] la tour, [s tag g3 1.4 TOUR_GRATUITE_?] ou pas ? [h] Tu [m Qxg3] prends, et il fait [m f1=Q] [x impact] une [s tag f1 1.6 NOUVELLE_DAME] nouvelle dame ! [p """ + TG3B + """] Dame en [m Qc6+] c6, échec ! Le roi [m Kd8] fuit. Dame en [m Qc8# mat] [x impact] [z d8 1.3 1.2] c8 : [s tag d8 1.6 MAT] mat ! Alors quand une tour a l'air gratuite, [p """ + TG3A + """] demande-toi"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _U.items()})
QUESTIONS.update({k: v[1] for k, v in _U.items()})

# 29/11 (Producteur) : file du Scénariste du 28/11 (quelle pièce prend b4 : 1.Bxb4+! / 1.Qxb4+? nulle ; TEST badge BLUNDER n° 2 : 1…Tc4?? 0,0 → +5,2, 1.Ne5+ ;
# un cavalier contre pion a3 : 1.Kc2! Ka1 2.Nc1 a2 3.Nb3# / 1.Nc1+? nulle ; ESSAI A, B ou C : 1.Kc6!! seul gagnant) ; python-chess + Stockfish 16 d22-24
QB4A = "fen:8/8/1qnk4/5K2/Q7/8/3B4/8_b_-_-_0_1"      # avant …Qb4 ; 1.Bxb4+ seul gagnant (mat), 1.Qxb4+ Nxb4 = 0,00
QB4B = "fen:8/8/2nk4/5K2/Qq6/8/3B4/8_w_-_-_1_2"
FC4A = "fen:8/5N2/1rk5/6P1/8/6pK/2r1P3/5R2_b_-_-_0_1"  # avant …Tc4?? (0,0 → +5,2) ; 1.Ne5+ seul gagnant
FC4B = "fen:8/5N2/1rk5/6P1/2r5/6pK/4P3/5R2_w_-_-_1_2"
CA3A = "fen:8/8/8/8/8/p1KN4/8/k7_b_-_-_0_1"           # avant …Ka2 ; 1.Kc2! mat en 3, 1.Nc1+ Kb1 = 0,00
CA3B = "fen:8/8/8/8/8/p1KN4/k7/8_w_-_-_1_2"
AB6A = "fen:3R4/k2K4/8/8/8/B4p2/3p4/8_b_-_-_0_1"      # avant …f2 ; 1.Kc6!! seul gagnant ; Ra8+ Kxa8 −99, Bc5+ Kb7 −2,8
AB6B = "fen:3R4/k2K4/8/8/8/B7/3p1p2/8_w_-_-_0_2"
_V = {
"quelle_prend_dame_b4_1": ("blancs", "Queen or bishop:|which takes?",
"""[p """ + QB4A + """] [f a4b4 d2b4] Queen [m Qb4] [z b4 1.3 1.2] or bishop: [s tag b4 1.4 WHICH_ONE?] which takes? [h] [m Qxb4+ gaffe] Queen? His [m Nxb4] knight takes back. [s tag b4 1.3 DRAW] Draw! [p """ + QB4B + """] Bishop, [m Bxb4+ brillant] [x impact] check! The knight [m Nxb4] takes, your queen [m Qxb4+] takes back. Now you're [s tag b4 1.6 QUEEN_UP] a queen up! So before you grab it, [p """ + QB4A + """] ask"""),
"badge_fourchette_c4_1": ("blancs", "He moved his rook.|Did he just blunder?",
"""[p """ + FC4A + """] [f c2c4] He [m Rc4] [z c4 1.3 1.2] moved his rook. [s tag c4 1.6 BLUNDER_−5.2] Did he just blunder? [h] Knight [m Ne5+] to e5, check! [f e5c6 e5c4] King and rook, [s tag e5 1.4 FORK] forked. The king [m Kc5] moves, you [m Nxc4] [x impact] take the rook. He [m Kxc4] takes back, your king [m Kxg3] [x impact] eats his pawn. So when a rook steps up, [p """ + FC4A + """] ask"""),
"un_cavalier_pion_a3_1": ("blancs", "One knight:|draw, or mate?",
"""[p """ + CA3A + """] [f d3c1] One [m Ka2] [z a1 1.3 1.2] knight: [s tag a1 1.4 DRAW?] draw, or mate? [h] [m Nc1+ gaffe] Check? He [m Kb1] slips to b1. [s tag b1 1.2 DRAW] Draw. [p """ + CA3B + """] No check! King [m Kc2 brillant] to c2. [s tag c2 1.2 NO_CHECK!] He has [m Ka1] one square. Knight [m Nc1] to c1. His pawn [m a2] must move. Knight to [m Nb3# mat] [x impact] [z a1 1.3 1.2] b3: [s tag a1 1.6 CHECKMATE] checkmate! So with one knight left, [p """ + CA3A + """] ask"""),
"abc_deux_pions_c6_1": ("blancs", "Two new queens.|A, B, or C?",
"""[p """ + AB6A + """] Two [m f2] [z d5 1.15 1.2] new queens. [f d8a8 a3c5 d7c6] [s tag a8 2.4 A:_ROOK] [s tag c5 2.4 B:_BISHOP] [s tag c6 2.4 C:_KING] A, B, or C? [h] A, rook [m Ra8+ gaffe] check? He just [m Kxa8] [s tag a8 1.2 NO!] takes it. [p """ + AB6B + """] B, bishop [m Bc5+ gaffe] check? He [m Kb7] steps up. [s tag b7 1.2 LOST] You're lost. [p """ + AB6B + """] C: the quiet [m Kc6 brillant] [x impact] king move! He makes [m f1=Q] a queen. Bishop [m Bc5+] check! One [m Ka6] square left. Rook to [m Ra8# mat] [x impact] [z a8 1.3 1.2] a8: [s tag a8 1.6 CHECKMATE] checkmate! Which did you pick?"""),
"quelle_prend_dame_b4_1_fr": ("blancs", "Dame ou fou :|qui prend ?",
"""[p """ + QB4A + """] [f a4b4 d2b4] Dame [m Qb4] [z b4 1.3 1.2] ou fou : [s tag b4 1.4 LAQUELLE_?] qui prend ? [h] La [m Qxb4+ gaffe] dame ? Son [m Nxb4] cavalier reprend. [s tag b4 1.3 NULLE] Nulle ! [p """ + QB4B + """] Le fou, [m Bxb4+ brillant] [x impact] échec ! Le cavalier [m Nxb4] prend, ta dame [m Qxb4+] reprend. Tu as [s tag b4 1.6 DAME_EN_PLUS] une dame de plus ! Alors avant de te servir, [p """ + QB4A + """] demande-toi"""),
"un_cavalier_pion_a3_1_fr": ("blancs", "Un seul cavalier :|nulle ou mat ?",
"""[p """ + CA3A + """] [f d3c1] Un seul [m Ka2] [z a1 1.3 1.2] cavalier : [s tag a1 1.4 NULLE_?] nulle ou mat ? [h] [m Nc1+ gaffe] Échec ? Il [m Kb1] file en b1. [s tag b1 1.2 NULLE] Nulle. [p """ + CA3B + """] Pas d'échec ! Roi [m Kc2 brillant] en c2. [s tag c2 1.2 SANS_ÉCHEC_!] Il n'a qu'une [m Ka1] case. Cavalier [m Nc1] en c1. Son pion [m a2] doit avancer. Cavalier en [m Nb3# mat] [x impact] [z a1 1.3 1.2] b3 : [s tag a1 1.6 MAT] mat ! Alors avec un seul cavalier, [p """ + CA3A + """] demande-toi"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V.items()})
QUESTIONS.update({k: v[1] for k, v in _V.items()})

# 30/11 (Producteur) : file du Scénariste du 29/11 (dame offerte e8 : 1.Re8# / 1.Qxc5?? mat ; TEST badge BLUNDER n° 3 : 1…Rh4?? 0,00 → +7,6 d24, 1.Bd8+ ;
# tour gratuite pat b8 : 1.Rb8+! Kxh7 2.Rb7! / 1.Rxf7?? pat ; quelle pièce prend f1 : 1.Nxf1+! (mat) / 1.Qxf1? Qxh7 nulle) ; python-chess + Stockfish 16 d22-24
# Follow parlé court et varié (Simon 30/11) sur E1, E3, E4, F1 ; sans Follow : E2 (badge) et F2 (comparaison)
DE8A = "fen:1k6/ppp5/4R3/1q6/2Q5/8/r4PPP/6K1_b_-_-_0_1"   # avant …Qc5 ; 1.Re8# seul, 1.Qxc5?? Ra1+ … mat
DE8B = "fen:1k6/ppp5/4R3/2q5/2Q5/8/r4PPP/6K1_w_-_-_1_2"
BD8A = "fen:2K5/4k1p1/1B1p4/7r/8/8/6PP/5B2_b_-_-_0_1"     # avant …Rh4?? (0,00 → +7,6 d24) ; 1.Bd8+ seul gagnant
TP8A = "fen:7k/1R5P/1K6/8/8/8/4Pr2/8_b_-_-_0_1"          # avant …Rf7 ; 1.Rb8+ seul gagnant, 1.Rxf7 pat
TP8B = "fen:7k/1R3r1P/1K6/8/8/8/4P3/8_w_-_-_1_2"
QF1A = "fen:8/3q3P/5K2/8/5Q2/4N3/3k4/4r3_b_-_-_0_1"       # avant …Rf1 ; 1.Nxf1+ mat, 1.Qxf1 Qxh7 = 0,0
QF1B = "fen:8/3q3P/5K2/8/5Q2/4N3/3k4/5r2_w_-_-_1_2"
_W = {
"dame_offerte_e8_1": ("blancs", "Free queen:|take it?",
"""[p """ + DE8A + """] [f c4c5] Free [m Qc5] [z c6 1.2 1.2] queen: [s tag c5 1.4 FREE_QUEEN?] take it? [h] No! [m Qxc5 gaffe] His rook [m Ra1+] checks. [f a1g1] Your queen [m Qc1] blocks, he [m Rxc1+] takes. Your rook [m Re1] blocks... [m Rxe1# mat] [s tag g1 1.4 YOU'RE_MATED] and you're mated. [p """ + DE8B + """] Instead: rook [m Re8# mat] [x impact] to e8. [s tag e8 1.6 CHECKMATE] Checkmate! Follow. [z d7 1.2 1.2] It's cheaper [f e8b8] than a queen. So before [f c4c5] you grab it, [p """ + DE8A + """] ask"""),
"badge_enfilade_d8_1": ("blancs", "He just blundered.|See why?",
"""[p """ + BD8A + """] [f h5h4] He [m Rh4] [z e5 1.15 1.2] just blundered. [s tag h4 1.4 BLUNDER_−7.6] See why? [h] Bishop to [m Bd8+ brillant] [x impact] d8, check! [f d8h4] His king [m Kf7] has to step aside. And right behind him? [s tag h4 1.3 SKEWER] His rook. [m Bxh4] [x impact] Gone! [s tag h4 1.4 2_BISHOPS_UP] Two bishops against none. So when a rook moves, [p """ + BD8A + """] ask"""),
"tour_pat_b8_1": ("blancs", "Free rook:|take it, or not?",
"""[p """ + TP8A + """] [f b7f7] Free [m Rf7] [z e7 1.15 1.2] rook: [s tag f7 1.4 FREE_ROOK?] take it, or not? [h] Take? [m Rxf7 gaffe] His king can't move. [s tag h8 1.4 STALEMATE] Stalemate! [p """ + TP8B + """] Check first, [m Rb8+ brillant] on b8. He [m Kxh7] eats your pawn. Now back [m Rb7 brillant] [x impact] to b7: [f b7h7] [s tag f7 1.4 PINNED] pinned! You [m Kg6] trade [m Rxf7] rooks, [m Kxf7] your king [m Kc5] leads, [f e2e8] your pawn [s tag e2 1.4 WINNING] wins. Follow [z e2 1.2 1.2] if you'd have grabbed it. No [f c5d6 d6e7] judgment. So next [f e2e8] time, [p """ + TP8A + """] ask"""),
"quelle_prend_f1_1": ("blancs", "Queen or knight:|which takes?",
"""[p """ + QF1A + """] [f f4f1 e3f1] Queen [m Rf1] [z e3 1.15 1.2] or knight: [s tag f1 1.4 WHICH_ONE?] which takes? [h] Queen? [m Qxf1 gaffe] He eats [m Qxh7] your pawn. [s tag h7 1.3 DRAW] Only a draw. [p """ + QF1B + """] Knight, [m Nxf1+ brillant] [x impact] check! His king [m Ke2] steps up. Now give him [m Qd2+ brillant] [x impact] your queen! [s tag d2 1.3 !!] He [m Qxd2] takes, your knight [m Nxd2] takes back, his king [m Kxd2] takes the knight. And you [m h8=Q] [z h8 1.3 1.2] [s tag h8 1.6 NEW_QUEEN] queen! Follow. [f h8d4] My knight worked [z e4 1.15 1.2] hard for this. So before [f h8a1] you grab a rook, [p """ + QF1A + """] ask"""),
"dame_offerte_e8_1_fr": ("blancs", "Dame gratuite :|tu la prends ?",
"""[p """ + DE8A + """] [f c4c5] Dame [m Qc5] [z c6 1.2 1.2] gratuite : [s tag c5 1.4 GRATUITE_?] tu la prends ? [h] Non ! [m Qxc5 gaffe] Sa tour [m Ra1+] fait échec. [f a1g1] Ta dame [m Qc1] bloque, il [m Rxc1+] prend. Ta tour [m Re1] bloque... [m Rxe1# mat] [s tag g1 1.4 TU_ES_MAT] et tu es mat. [p """ + DE8B + """] Plutôt tour [m Re8# mat] [x impact] en e8. [s tag e8 1.6 MAT] Échec et mat ! Abonne-toi : [z d7 1.2 1.2] ça coûte moins cher [f e8b8] qu'une dame. Alors avant [f c4c5] de te servir, [p """ + DE8A + """] demande-toi"""),
"tour_pat_b8_1_fr": ("blancs", "Tour gratuite :|tu la prends ?",
"""[p """ + TP8A + """] [f b7f7] Tour [m Rf7] [z e7 1.15 1.2] gratuite : [s tag f7 1.4 GRATUITE_?] tu la prends ? [h] Si tu [m Rxf7 gaffe] prends, son roi ne peut plus bouger. [s tag h8 1.4 PAT] Pat ! [p """ + TP8B + """] D'abord échec [m Rb8+ brillant] en b8. Il [m Kxh7] mange ton pion. Retour [m Rb7 brillant] [x impact] en b7 : [f b7h7] [s tag f7 1.4 CLOUÉE] clouée ! Tu [m Kg6] échanges [m Rxf7] les tours, [m Kxf7] ton roi [m Kc5] mène, [f e2e8] ton pion [s tag e2 1.4 GAGNÉ] gagne. Alors la prochaine fois, [p """ + TP8A + """] demande-toi"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _W.items()})
QUESTIONS.update({k: v[1] for k, v in _W.items()})

# 1/12 (Producteur) : file du Scénariste du 30/11 (quelle pièce prend e5 : 1.Bxe5+! / 1.Nxe5?? Rd1# ; fou et pion c7 : 1.Kb6!! mat en 3 / 1.Bb7+? perdu ;
# 1re vidéo « valeur du site » : 5…f6?? +0,1 → +7,0 d24, 6.Qh5+ g6 7.Nxg6 ; ni pion ni dame : 1.Ra8+!! mat en 3, 1.c8=Q? nulle, 1.Rxg2? perdu) ;
# python-chess + Stockfish 17 d22-30. E2 : roi noir parti de a7 (et non b8, où il aurait pris le fou c8). E4 : 1.Rxg2? perd (mat en 11), pas nulle.
QE5A = "fen:3r3k/8/2N5/7r/5B2/8/5PPP/6K1_b_-_-_0_1"     # avant …Re5 ; 1.Bxe5+ seul gagnant, 1.Nxe5?? Rd1#
QE5B = "fen:3r3k/8/2N5/4r3/5B2/8/5PPP/6K1_w_-_-_1_2"
FC7A = "fen:2B5/k7/2P5/2K5/3p4/8/6p1/8_b_-_-_0_1"        # avant …Ka8 ; 1.Kb6!! mat en 3 (seul), 1.Bb7+? −6
FC7B = "fen:k1B5/8/2P5/2K5/3p4/8/6p1/8_w_-_-_1_2"
SF6A = "fen:rn1qk1nr/pbpp1ppp/1p1bp3/4N3/3P1B2/4P3/PPP2PPP/RN1QKB1R_b_KQkq_-_2_5"   # avant …f6?? (+0,1 → +7,0)
NA8A = "fen:6R1/k1P5/2K5/8/5q2/8/6p1/8_b_-_-_0_1"        # avant …Qd2 ; 1.Ra8+!! mat en 3, 1.c8=Q? Qc3+ nulle, 1.Rxg2? Qxg2+ perdu
NA8B = "fen:6R1/k1P5/2K5/8/8/8/3q2p1/8_w_-_-_1_2"
_X = {
"quelle_prend_e5_1": ("blancs", "Knight or bishop:|which takes?",
"""[p """ + QE5A + """] [f c6e5 f4e5] Knight [m Re5] [z e5 1.15 1.2] or bishop: [s tag e5 1.4 WHICH_ONE?] which takes? [h] Knight? [m Nxe5 gaffe] Rook [m Rd1# mat] [x impact] down. [s tag g1 1.4 YOU'RE_MATED] You're mated. [p """ + QE5B + """] Bishop, [m Bxe5+ brillant] [x impact] check! [f e5h8] His king [m Kg8] runs. Now your knight [m Nxd8] [x impact] [z d7 1.2 1.2] eats the other rook! [s tag d8 1.6 2_ROOKS_GONE] Two rooks, gone. Your follow? [f e5g7] Also free. So before you grab it, [p """ + QE5A + """] ask"""),
"fou_pion_mat_c7_1": ("blancs", "He's queening:|draw, or mate?",
"""[p """ + FC7A + """] [f g2g1 d4d3] He's [m Ka8] [z c6 1.15 1.2] queening: [s tag b8 1.4 DRAW_OR_MATE?] draw, or mate? [h] Check? [m Bb7+ gaffe] His king [m Ka7] steps aside. [s tag a7 1.4 YOU_LOSE] You lose. [p """ + FC7B + """] Instead, the quiet [m Kb6 brillant] [x impact] king move! [f a8b8] He has [s tag b8 1.3 ONE_SQUARE] one [m Kb8] square. Bishop [m Bb7] to b7. [f c6c7] He gets [m g1=Q] his queen... [s tag g1 1.3 NEW_QUEEN] too late. A pawn [m c7# mat] [x impact] [z b7 1.3 1.2] gives checkmate! [s tag b8 1.6 PAWN_MATE] So when his pawn runs, [p """ + FC7A + """] ask"""),
"site_gaffe_f6_1": ("blancs", "One pawn move:|spot the blunder?",
"""[p """ + SF6A + """] [f f7f6] One pawn [m f6 gaffe] [z f6 1.15 1.2] move: [s tag f6 1.4 BLUNDER_−6.9] spot the blunder? [h] Queen [m Qh5+ brillant] check! [f h5e8] He [m g6] blocks, or gets mated. Now the knight [m Nxg6 brillant] [x impact] jumps in! [s tag g6 1.4 KNIGHT_SACRIFICE] He [m hxg6] takes it, and his corner [m Qxh8] [x impact] rook [s tag h8 1.6 ROOK_GONE] is gone. BlunderCheck flags [f f7f6] your own blunders, [s tag e4 2.2 blundercheck.app/try] free. Link on our channel. So before you push a pawn, [p """ + SF6A + """] ask"""),
"ni_pion_ni_dame_a8_1": ("blancs", "Take the pawn,|or queen?",
"""[p """ + NA8A + """] [f g8g2 c7c8] Take [m Qd2] [z c6 1.15 1.2] the pawn, [s tag c8 1.4 PAWN_OR_QUEEN?] or queen? [h] Pawn? [m Rxg2 gaffe] His queen [m Qxg2+] takes. [s tag g2 1.4 YOU_LOSE] You lose. [p """ + NA8B + """] Queen? [m c8=Q gaffe] Endless [m Qc3+] checks. [s tag c3 1.4 DRAW] [p """ + NA8B + """] Neither! [m Ra8+ brillant] [x impact] [s tag a8 1.4 !!] Wave goodbye to your rook, [f a7a8] and follow, he'd want that. King [m Kxa8] takes. Now queen, [m c8=Q+] check! One [m Ka7] square left. [m Qb7# mat] [x impact] [z b7 1.3 1.2] Mate! [s tag b7 1.6 CHECKMATE] So next time, [p """ + NA8A + """] ask"""),
"quelle_prend_e5_1_fr": ("blancs", "Cavalier ou fou :|qui prend ?",
"""[p """ + QE5A + """] [f c6e5 f4e5] Cavalier [m Re5] [z e5 1.15 1.2] ou fou : [s tag e5 1.4 LEQUEL_?] qui prend ? [h] Le cavalier ? [m Nxe5 gaffe] Tour [m Rd1# mat] [x impact] en d1. [s tag g1 1.4 TU_ES_MAT] Tu es mat. [p """ + QE5B + """] Le fou, [m Bxe5+ brillant] [x impact] échec ! [f e5h8] Son roi [m Kg8] file. Ton cavalier [m Nxd8] [x impact] [z d7 1.2 1.2] mange l'autre tour ! [s tag d8 1.6 2_TOURS_EN_MOINS] Deux tours offertes. L'abonnement [f e5g7] aussi, c'est cadeau. Alors avant de te servir, [p """ + QE5A + """] demande-toi"""),
"fou_pion_mat_c7_1_fr": ("blancs", "Il fait dame :|nulle ou mat ?",
"""[p """ + FC7A + """] [f g2g1 d4d3] Il fait [m Ka8] [z c6 1.15 1.2] dame : [s tag b8 1.4 NULLE_OU_MAT_?] nulle ou mat ? [h] Échec ? [m Bb7+ gaffe] Son roi [m Ka7] s'écarte. [s tag a7 1.4 TU_PERDS] Tu perds. [p """ + FC7B + """] Plutôt le coup de roi [m Kb6 brillant] [x impact] tranquille ! [f a8b8] Il n'a [s tag b8 1.3 UNE_CASE] qu'une [m Kb8] case. Fou [m Bb7] en b7. [f c6c7] Il a [m g1=Q] sa dame... [s tag g1 1.3 NOUVELLE_DAME] trop tard. C'est un pion [m c7# mat] [x impact] [z b7 1.3 1.2] qui mate ! [s tag b8 1.6 MAT_AU_PION] Abonne-toi, [f c7c8] le pion a pris la grosse tête. Alors quand son pion fonce, [p """ + FC7A + """] demande-toi"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _X.items()})
QUESTIONS.update({k: v[1] for k, v in _X.items()})

# 2/12 (Producteur) : file du Scénariste du 1/12 (tour libre b2 : 1.Qe8# / 1.Qxb2?? Rd1# ; badge n° 4 promo f8 : 1…Rh6?? ≈0 → mat (#8 d26), 1.f8=Q+ Kd7 2.Qxh6 ;
# deux dames + cavalier f6 : 1.Nf6+! (#10) / 1.Qxd7+? Kxd7 nulle ; sans pat a1 : 1.Nc4! Kb1 2.Qb2# / 10 coups sur 32 font pat). python-chess + Stockfish 17.1.
# E2 : la flèche f8→h6 est une fourchette (échec d8 + tour h6), pas une enfilade : étiquette « FORK ».
TLA = "fen:6k1/5ppp/8/1Q6/3r4/8/r4PPP/6K1_b_-_-_0_1"
TLB = "fen:6k1/5ppp/8/1Q6/3r4/8/1r3PPP/6K1_w_-_-_1_2"
BPA = "fen:3k2K1/5P2/8/8/8/8/7r/7N_b_-_-_0_1"
DCA = "fen:3qk1K1/8/8/8/4N3/7Q/8/8_b_-_-_0_1"
DCB = "fen:4k1K1/3q4/8/8/4N3/7Q/8/8_w_-_-_1_2"
SPA = "fen:8/8/8/K7/8/N7/6Q1/1k6_b_-_-_0_1"
SPB = "fen:8/8/8/K7/8/N7/6Q1/k7_w_-_-_1_2"
_Y = {
"tour_libre_b2_1": ("blancs", "Free rook:|take it, or not?",
"""[p """ + TLA + """] [f b5b2] Free [m Rb2] [z d4e5 1.1 1.2] rook: take it, [s tag b2 1.4 FREE_ROOK?] or not? [h] [m Qxb2 gaffe] Take it? Rook [m Rd1# mat] [x impact] to d1. [f d1g1] [s tag g1 1.4 YOU'RE_MATED] You're mated. [p """ + TLB + """] Don't! Queen [m Qe8# mat] [x impact] [z e8g8 1.3 1.2] to e8: checkmate! [f e8g8] [s tag g7 1.5 BACK_RANK] His pawns locked his own king in. Follow: [f f7h7] unlike that rook, [s tag b2 1.4 FREE] it's actually free. So when a rook looks free, [p """ + TLA + """] ask"""),
"badge_promo_f8_1": ("blancs", "He just blundered:|see why?",
"""[p """ + BPA + """] [f f7f8] He [m Rh6] [z e7f6 1.15 1.2] just [s tag h6 1.4 BLUNDER_−M8] blundered. See why? [h] Pawn [m f8=Q+] [x impact] to f8: queen, check! [f f8d8 f8h6] [s tag f8 1.4 FORK] And she eyes the rook on h6. His king [m Kd7] steps aside. Queen [m Qxh6] [x impact] [z g6 1.25 1.2] takes it! [s tag h6 1.5 ROOK_WON] So when a rook wanders off, [p """ + BPA + """] ask"""),
"dames_cavalier_f6_1": ("blancs", "Both queens hang:|take, or check?",
"""[p """ + DCA + """] [f h3d7 e4f6] Both [m Qd7] [z e6f5 1.12 1.2] queens hang: [s tag d7 1.2 TAKE?] take, [s tag f6 1.2 CHECK?] or check? [h] [m Qxd7+ gaffe] Take? He [m Kxd7] takes back: [s tag d7 1.4 DRAW] only a draw. [p """ + DCB + """] Check! Knight [m Nf6+] [x impact] to f6 [f f6e8 f6d7] [s tag f6 1.4 FORK] forks his king and his queen. His king [m Ke7] steps aside, and the knight [m Nxd7] [x impact] [z e7 1.25 1.2] takes his queen! [s tag d7 1.5 QUEEN_WON] Follow for more forks. [s tag d7 1.4 MOSTLY_FORKS] Mostly forks. So when both queens hang, [p """ + DCA + """] ask"""),
"sans_pat_a1_1": ("blancs", "One slip is stalemate:|which move wins?",
"""[p """ + SPA + """] [f g2c2 a5b4] One [m Ka1] [z c3 1.15 1.2] slip is stalemate: [s tag a1 1.4 NO_MOVES_LEFT] which move wins? [h] Queen [m Qc2 gaffe] to c2? [s tag a1 1.4 STALEMATE] Stalemate. [p """ + SPB + """] King [m Kb4 gaffe] [z c3 1.1 1.0] up? [s tag a1 1.3 STALEMATE] Stalemate too. [p """ + SPB + """] Quiet knight [m Nc4 brillant] [x impact] to c4! [f a1b1] He gets [m Kb1] one square. Queen [m Qb2# mat] [x impact] [z b2 1.3 1.2] to b2: checkmate! [s tag b2 1.5 CHECKMATE] So before you move, [p """ + SPA + """] ask"""),
"tour_libre_b2_1_fr": ("blancs", "Tour gratuite :|tu la prends, ou pas ?",
"""[p """ + TLA + """] [f b5b2] Tour [m Rb2] [z d4e5 1.1 1.2] gratuite : [s tag b2 1.4 TOUR_LIBRE_?] tu la prends, ou pas ? [h] [m Qxb2 gaffe] Tu la prends ? Tour [m Rd1# mat] [x impact] en d1. [f d1g1] [s tag g1 1.4 TU_ES_MAT] Tu es mat. [p """ + TLB + """] Non ! Dame [m Qe8# mat] [x impact] [z e8g8 1.3 1.2] en e8 : échec et mat ! [f e8g8] [s tag g7 1.5 MAT_DU_COULOIR] Ses pions ont enfermé son roi. Abonne-toi : [f f7h7] contrairement à cette tour, [s tag b2 1.4 GRATUIT] c'est vraiment gratuit. Alors quand une tour est gratuite, [p """ + TLA + """] demande-toi"""),
"dames_cavalier_f6_1_fr": ("blancs", "Deux dames en prise :|tu prends, ou échec ?",
"""[p """ + DCA + """] [f h3d7 e4f6] Deux [m Qd7] [z e6f5 1.12 1.2] dames en prise : [s tag d7 1.2 PRENDS_?] tu prends, [s tag f6 1.2 ÉCHEC_?] ou échec ? [h] [m Qxd7+ gaffe] Tu prends ? Il [m Kxd7] reprend : [s tag d7 1.4 NULLE] nulle. [p """ + DCB + """] Échec ! Cavalier [m Nf6+] [x impact] en f6 : [f f6e8 f6d7] [s tag f6 1.4 FOURCHETTE] fourchette sur le roi et la dame. Son roi [m Ke7] s'écarte, et le cavalier [m Nxd7] [x impact] [z e7 1.25 1.2] prend la dame ! [s tag d7 1.5 DAME_GAGNÉE] Abonne-toi pour d'autres fourchettes. [s tag d7 1.4 SURTOUT_DES_FOURCHETTES] Surtout des fourchettes. Alors quand deux dames sont en prise, [p """ + DCA + """] demande-toi"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _Y.items()})
QUESTIONS.update({k: v[1] for k, v in _Y.items()})

# 2/12 (Claude) : EXEMPLE pour Simon, coups et flèches lisibles (chaque flèche calée sur la phrase qui l'explique) ; Qxd8+ Rxd8 Rxd8# vérifié python-chess
EXA = "fen:2rr2k1/5ppp/8/8/8/8/3Q1PPP/3R2K1_w_-_-_0_1"
EXB = "fen:2r1r1k1/5ppp/8/8/8/8/3Q1PPP/3R2K1_b_-_-_0_1"
_EXA_SC = ("""[p """ + EXB + """] [m Red8] [z d4e5 1.06 1.2] [f d8d2] Save the queen, [s tag d2 1.4 QUEEN_HANGS] or take the rook? [h] His king is stuck behind [f f7h7 g8h8] its own pawns. So the queen [m Qxd8+ brillant] [z e8 1.12 1.6] takes the rook, check! [f d8g8] The other rook [m Rxd8] has to take back: his king [f g8f8 g8h8] has no squares. Now your rook [m Rxd8# mat] [x impact] takes, checkmate! [s tag g7 1.5 BACK_RANK] His pawns locked his own king in. Follow for a trap a day: I only sacrifice queens on purpose. So when your queen hangs, [p """ + EXB + """] save the queen, or take the rook?""")
PERSO.update({"exemple_clair_dame_1": {"cote": "blancs", "sous_titres": "phrase", "hook": "Save the queen,|or take the rook?", "script": _EXA_SC, "voix": _lu(_EXA_SC)}})
QUESTIONS.update({"exemple_clair_dame_1": "Save the queen,|or take the rook?"})

# 2/12 (Claude) : 4 EXEMPLES de plus pour Simon, mêmes positions vérifiées que tour_libre / dames_cavalier / sans_pat / badge_promo, réécrites aux règles du jour :
# règle d'or (coup d'installation + zoom doux ensemble en tête, plan large à l'image 0), vrai dilemme binaire, flèches calées sur la voix, Follow drôle, boucle exacte.
BP2 = "fen:3k2K1/5P2/7r/8/8/8/8/7N_w_-_-_1_2"
_EX4 = {
"exemple_clair_tour_1": ("blancs", "Free rook:|take it, or not?",
"""[p """ + TLA + """] [m Rb2] [z d4e5 1.06 1.2] [f b5b2] Free rook: take it, [s tag b2 1.4 FREE_ROOK?] or not? [h] Take it? [m Qxb2 gaffe] His rook [m Rd1# mat] [x impact] [f d4d1] drops to d1, [f d1g1] [s tag g1 1.4 YOU'RE_MATED] and you're mated. [p """ + TLB + """] Don't! Queen [m Qe8# mat] [x impact] to e8: [f e8g8] checkmate! [f f7h7] [s tag g7 1.5 BACK_RANK] His pawns locked his own king in. Follow for more traps: that rook was free, my advice isn't. So, free rook: [p """ + TLA + """] take it, or not?"""),
"exemple_clair_dames_1": ("blancs", "Queen takes,|or knight checks?",
"""[p """ + DCA + """] [m Qd7] [z e6 1.06 1.2] [f h3d7] Queen takes, [f e4f6] or knight checks? [h] Queen takes? [m Qxd7+ gaffe] He [m Kxd7] takes back: [s tag d7 1.4 DRAW] only a draw. [p """ + DCB + """] Knight [m Nf6+] [x impact] to f6 [f f6e8 f6d7] [s tag f6 1.4 FORK] forks his king and his queen. His king [m Ke7] steps aside, and the knight [m Nxd7] [x impact] takes his queen! [s tag d7 1.5 QUEEN_WON] Follow for more forks: I promise they're not all this lucky. So: queen takes, [p """ + DCA + """] or knight checks?"""),
"exemple_clair_pat_1": ("blancs", "Move the queen,|or the knight?",
"""[p """ + SPA + """] [m Ka1] [z c3 1.06 1.2] [f g2c2] Move the queen, [f a3c4] or the knight? [h] Queen [m Qc2 gaffe] to c2? [s tag a1 1.4 STALEMATE] Stalemate. [p """ + SPB + """] Knight [m Nc4 brillant] [x impact] to c4! [f a1b1] He gets one square: [m Kb1] [f g2b2] now the queen [m Qb2# mat] [x impact] to b2: checkmate! [s tag b2 1.5 CHECKMATE] Follow for a tactic a day: stalemate is not included. So: move the queen, [p """ + SPA + """] or the knight?"""),
"exemple_clair_promo_1": ("blancs", "Promote: queen,|or rook?",
"""[p """ + BPA + """] [m Rh6] [z e6 1.06 1.2] [f f7f8] Promote: queen, [s tag f8 1.2 QUEEN?] or rook? [h] Rook? [m f8=R+ gaffe] He [m Kd7] just steps aside: [s tag f8 1.4 NOTHING] nothing. [p """ + BP2 + """] Queen [m f8=Q+ brillant] [x impact] to f8: check, [f f8d8 f8h6] and she eyes the rook on h6. His king [m Kd7] steps aside, and the queen [m Qxh6] [x impact] takes it! [s tag h6 1.5 ROOK_WON] Follow for more promotions: I never ask twice. So: promote the queen, [p """ + BPA + """] or the rook?"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _EX4.items()})
QUESTIONS.update({k: v[1] for k, v in _EX4.items()})

# 2/12 11 h 40 (Claude) : 2 exemples issus de VRAIES positions de pièges (pieges-candidats n° 6 Englund, n° 18 Albin ; Lichess, lignes vérifiées python-chess) après le retour de Simon
# (« le 1er mouvement sort de nulle part », « un bébé trouve la réponse », « pas de flèches ») : le coup d'installation est la vraie gaffe de la partie (Nb5, h3), jamais un coup absurde.
EN0 = "fen:r1b1k2r/ppp2ppp/3p4/2b5/3qPPn1/2NB4/PPP3PP/R1BQ1R1K_w_kq_-_3_11"
ALB0 = "fen:r2qk2r/ppp1bppp/2n4n/4P3/1PPp1Pb1/P4N2/3NP1PP/R1BQKB1R_w_KQkq_-_1_9"
_EX2 = {
"exemple_vrai_englund_1": ("noirs", "Your queen is attacked:|run, or check?",
"""[p """ + EN0 + """] [m Nb5] [z d4e5 1.24 1.2] [f b5d4] Queen attacked: [s tag d4 1.2 QUEEN_ATTACKED] run, [f d4g1] or check? [h] [m Qg1+ brillant] Check! [f g1h1] The king can't move: [f h1g1] only the rook can take. [m Rxg1] [f f2h1] Now the knight [m Nf2# mat] [x impact] jumps in: checkmate! [s tag h1 1.5 SMOTHERED_MATE] Follow for more traps: I sacrifice queens so you don't have to. So when your queen is attacked: [p """ + EN0 + """] run, or check?"""),
"exemple_vrai_albin_1": ("noirs", "Bishop attacked:|retreat, or check?",
"""[p """ + ALB0 + """] [m h3] [z d4e5 1.24 1.2] [f h3g4] Bishop attacked: [s tag g4 1.2 BISHOP_ATTACKED] retreat, [f e7h4] or check? [h] [m Bh4+ brillant] Check! [f h4e1] [m Nxh4] White takes. [m Qxh4+] [f h4e1] Queen takes back: check! [m g3] [f h4g3] He blocks. [m Qxg3#] [x impact] Checkmate! [s tag g3 1.5 CHECKMATE] Follow for more traps: I give away bishops, never followers. So when your bishop is attacked: [p """ + ALB0 + """] retreat, or check?"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _EX2.items()})
QUESTIONS.update({k: v[1] for k, v in _EX2.items()})

# 3/12 (Producteur) : file du 3/12. Petrov (e4 e5 Nf3 Nf6 Nxe5 Nxe4 Qe2 : 4…Nf6?? 5.Nc6+ gagne la dame ; 4…Qe7! 5.Qxe4 d6 6.d4 dxe5 rend la pièce)
# et piège de Rubinstein (GD refusé, 12…f5 13.Nxd5! cxd5 14.Bc7 Qxc7 15.Qxc7, +5) : python-chess + Stockfish 16 vérifiés ; jumeaux FR Englund et Albin.
PRA = "fen:rnbqkb1r/pppp1ppp/8/4N3/4n3/8/PPPP1PPP/RNBQKB1R_w_KQkq_-_0_4"
PRB = "fen:rnbqkb1r/pppp1ppp/8/4N3/4n3/8/PPPPQPPP/RNB1KB1R_b_KQkq_-_1_4"
RUA = "fen:r1bqr1k1/1p1nbppp/p1p5/3p4/3PnB2/2NBPN2/PPQ2PPP/2R2RK1_b_-_-_3_12"
_P3 = {
"petrov_run_block_1": ("noirs", "Knight attacked:|run, or block?",
"""[p """ + PRA + """] [m Qe2] [z d4e5 1.24 1.2] [f e2e4] Knight attacked: [s tag e4 1.2 KNIGHT_ATTACKED] run, [f d8e7] or block? [h] [m Nf6 gaffe] Run? Knight [m Nc6+ brillant] [x impact] to c6: [f e2e8] discovered check, [f c6d8] and it hits your queen. [m Qe7] Forced, [m Nxe7] [s tag e7 1.4 QUEEN_LOST] queen gone. [p """ + PRB + """] Block [m Qe7 brillant] with the queen! He [m Qxe4] takes, [m d6] [f e7e4] d6 pins his knight. He [m d4] defends, [m dxe5] [s tag e5 1.4 PIECE_BACK] piece back! Follow: cheaper than a queen. So when your knight is attacked: [p """ + PRA + """] run, or block?"""),
"rubinstein_dame_c7_1": ("blancs", "Guarded pawn:|take it, or leave it?",
"""[p """ + RUA + """] [m f5] [z d4e5 1.24 1.2] [f c3d5] Guarded pawn: [s tag d5 1.2 GUARDED] take it, [f c6d5] or leave it? [h] [m Nxd5 brillant] [x impact] Take it! He [m cxd5] takes your knight. [s tag d5 1.2 KNIGHT_LOST?] A blunder? Bishop [m Bc7 brillant] [x impact] to c7! [f c7d8] His queen is trapped: [f d8e8 d8e7] her own pieces box her in, [f c2c7] and c7 is protected. She [m Qxc7] takes, you [m Qxc7] [x impact] [s tag c7 1.5 QUEEN_WON] take back. You win the queen! So when you see a guarded pawn: [p """ + RUA + """] take it, or leave it?"""),
"exemple_vrai_englund_1_fr": ("noirs", "Ta dame est attaquée :|fuir, ou échec ?",
"""[p """ + EN0 + """] [m Nb5] [z d4e5 1.24 1.2] [f b5d4] Dame attaquée : [s tag d4 1.2 DAME_ATTAQUÉE] fuir, [f d4g1] ou échec ? [h] [m Qg1+ brillant] Échec ! [f g1h1] Le roi est bloqué : [f h1g1] seule la tour peut prendre. [m Rxg1] [f f2h1] Et le cavalier [m Nf2# mat] [x impact] arrive : échec et mat ! [s tag h1 1.5 MAT_ÉTOUFFÉ] Abonne-toi : je sacrifie mes dames pour que tu n'aies pas à le faire. Alors quand ta dame est attaquée : [p """ + EN0 + """] fuir, ou échec ?"""),
"exemple_vrai_albin_1_fr": ("noirs", "Fou attaqué :|reculer, ou échec ?",
"""[p """ + ALB0 + """] [m h3] [z d4e5 1.24 1.2] [f h3g4] Fou attaqué : [s tag g4 1.2 FOU_ATTAQUÉ] reculer, [f e7h4] ou échec ? [h] [m Bh4+ brillant] Échec ! [f h4e1] [m Nxh4] Les Blancs prennent. [m Qxh4+] [f h4e1] La dame reprend : échec ! [m g3] [f h4g3] Il bloque. [m Qxg3#] [x impact] Échec et mat ! [s tag g3 1.5 ÉCHEC_ET_MAT] Abonne-toi : je donne mes fous, jamais mes abonnés. Alors quand ton fou est attaqué : [p """ + ALB0 + """] reculer, ou échec ?"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P3.items()})
QUESTIONS.update({k: v[1] for k, v in _P3.items()})

# 4/12 (Producteur) : file du 4/12. Fishing Pole (5…h5 6.hxg4?? hxg4 7.Ne1 Qh4 8.f3 g3 9.d4 Qh1#), hollandais (6…Rh6?? 7.Qxh5+! Rxh5 8.Bg6#),
# Dragon (6…Ng4?? 7.Bb5+ Bd7 8.Qxg4 Bxb5 9.Ndxb5, +3,3), arche de Noé EN (8.Qxd4?? c5 9.Qd5 Be6 10.Qc6+ Bd7 11.Qd5 c4, −1,5 ; remplace l'étude de Réti déjà publiée le 4/11),
# Krause FR (7.Bxf6?? Bxf2+ 8.Kd2 Qe3#) : python-chess + Stockfish 16 vérifiés.
FPA = "fen:r1bqkb1r/pppp1ppp/2n5/1B2p3/4P1n1/5N1P/PPPP1PP1/RNBQ1RK1_b_kq_-_0_5"
FPB = "fen:r1bqkb1r/pppp1pp1/2n5/1B2p2p/4P1n1/5N1P/PPPP1PP1/RNBQ1RK1_w_kq_-_0_6"
HOA = "fen:rnbqkbnr/ppppp3/8/6pp/3P1p2/3BP1B1/PPP2PPP/RN1QK1NR_b_KQkq_-_1_6"
DRA = "fen:rnbqkb1r/pp2pp1p/3p1np1/8/3NP3/2N1B3/PPP2PPP/R2QKB1R_b_KQkq_-_1_6"
NOA = "fen:r1bqkbnr/2p2ppp/p2p4/1p6/3pP3/1B6/PPP2PPP/RNBQK2R_w_KQkq_-_0_8"
KRA = "fen:rnb1k2r/pp3ppp/1q2pn2/2bP2B1/8/5N2/PPP2PPP/RN1QKB1R_w_KQkq_-_1_7"
_P4 = {
"canne_en_1": ("blancs", "Free knight:|take it, or leave it?",
"""[p """ + FPA + """] [m h5] [z e4f5 1.24 1.2] [f h3g4] Free knight: take it, [s tag g4 1.2 FREE_KNIGHT?] or leave it? [h] Take it? [m hxg4 gaffe] He [m hxg4] takes back: [f h8h1] the h-file opens. Your knight [m Ne1] runs, [m Qh4] [f h4h2] queen h4. You [m f3] make room, [m g3 brillant] [x impact] pawn g3! [s tag h2 1.2 NO_WAY_OUT] Any [m d4] move, and [m Qh1# mat] [x impact] queen h1: checkmate! [p """ + FPB + """] Leave it! [m c3 meilleur] [f c3d4] Play c3: his attack is a bluff. Follow: my traps come with no free knights. So, [p """ + FPA + """] free knight: take it, or leave it?"""),
"badge_hollandais_h6_1": ("blancs", "He just blundered.|See why?",
"""[p """ + HOA + """] [m Rh6] [z e5f6 1.24 1.2] He just [s tag h6 1.4 BLUNDER_−M2] blundered. See why? [h] [f d1h5] Give your queen! [m Qxh5+ brillant] [x impact] Check! [f h6h5] His rook takes. [m Rxh5] [s tag h5 1.2 QUEEN_GONE?] [f d3g6] But your bishop [m Bg6# mat] [x impact] has one square: checkmate! [s tag e8 1.5 CHECKMATE] His own pieces trapped him. So when a rook steps up: [p """ + HOA + """] he just blundered. See why?"""),
"site_dragon_g4_1": ("blancs", "Knight attacks:|good, or blunder?",
"""[p """ + DRA + """] [m Ng4] [z d4e5 1.24 1.2] [f g4e3] Knight attacks: [s tag e3 1.2 ATTACKED] good, or blunder? [h] [m Bb5+ brillant] [f b5e8] Check first! [m Bd7] He blocks. [f d1g4] Now the queen [m Qxg4 brillant] [x impact] just takes it! [f d7g4] His bishop can't: [f b5e8] [s tag d7 1.4 PINNED] it's pinned. [m Bxb5] [m Ndxb5] [s tag b5 1.4 PIECE_UP] A whole piece. [s tag d4 1.8 BLUNDERCHECK.APP] BlunderCheck finds your blunders, free. So when a knight attacks: [p """ + DRA + """] good, or blunder?"""),
"noe_en_1": ("noirs", "Queen grabs a pawn:|develop, or hit her?",
"""[p """ + NOA + """] [m Qxd4] [z d4e5 1.24 1.2] [f g8f6] Queen grabs a pawn: develop, [f c7c5] or hit her? [h] [m c5 brillant] Hit her! [m Qd5] [f d5a8] She eyes your rook. [m Be6] Block. [m Qc6+] Check! [m Bd7] Block again. [m Qd5] She's back, [m c4 brillant] [x impact] and now c4! [f b3a4 b3c2] [s tag b3 1.5 TRAPPED] His bishop has no squares: Noah's Ark! Follow: this channel has more exits than that bishop. So when his queen grabs a pawn: [p """ + NOA + """] develop, or hit her?"""),
"krause_echec_1_fr": ("noirs", "Cavalier pris :|tu reprends, ou échec ?",
"""[p """ + KRA + """] [m Bxf6] [z d4e5 1.24 1.2] [f g7f6] Cavalier pris : [s tag f6 1.2 REPRENDRE_?] tu reprends, [f c5f2] ou échec ? [h] [m Bxf2+ brillant] [x impact] Échec ! [f b6f2] Son roi ne peut pas prendre : [s tag f2 1.2 PROTÉGÉ] ta dame surveille. [m Kd2] Il file. [f b6e3] Et la dame [m Qe3# mat] [x impact] arrive : échec et mat ! [s tag e3 1.5 ÉCHEC_ET_MAT] Abonne-toi : reprendre, c'est pour les gens polis. Alors quand ton cavalier est pris : [p """ + KRA + """] tu reprends, ou échec ?"""),
"badge_hollandais_h6_1_fr": ("blancs", "Ton fou est attaqué :|tu le sauves, ou tu donnes la dame ?",
"""[p """ + HOA + """] [m Rh6] [z e5f6 1.24 1.2] Ton fou [f f4g3] est attaqué : [s tag g3 1.2 ATTAQUÉ] tu le sauves, [f d1h5] ou tu donnes la dame ? [h] Donne-la ! [m Qxh5+ brillant] [x impact] Échec ! [f h6h5] Sa tour prend. [m Rxh5] [s tag h5 1.2 DAME_PERDUE_?] [f d3g6] Mais ton fou [m Bg6# mat] [x impact] a une case : échec et mat ! [s tag e8 1.5 ÉCHEC_ET_MAT] Ses propres pièces l'enferment. Alors, ton fou est attaqué : [p """ + HOA + """] tu le sauves, ou tu donnes la dame ?"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P4.items()})
QUESTIONS.update({k: v[1] for k, v in _P4.items()})

# 5/12 (Producteur) : file du 5/12. Göring (8.Bxg8 : 8…Kxg8?? 9.Qd5+ Kf8 10.Qf7# ; 8…cxb2! 9.Qf3+ Qf6 10.Bxb2 Qxf3 11.Nxf3 Rxg8, −1,5),
# française échange (7…Nc6?? 8.Na4! Qxd4 9.Nxd4 Nxd4, +5,3), Rossolimo (9…Qb6?? 10.Nd5! Qb7 11.Qxa6!! Qxa6 12.Nc7+ Kd8 13.Nxa6, +4,9),
# percée 3 contre 3 (1…Kg7?? 2.b6!! axb6 3.c6! bxc6 4.a6, +5,1 ; 2.a6? bxa6 −7,1) : python-chess + Stockfish 16 vérifiés.
GOA = "fen:r1bq1knr/pppp2p1/2n4p/2b3N1/2B1P3/2p5/PP3PPP/RNBQK2R_w_KQ_-_0_8"
GOB = "fen:r1bq1kBr/pppp2p1/2n4p/2b3N1/4P3/2p5/PP3PPP/RNBQK2R_b_KQ_-_0_8"
DAA = "fen:rnb1kb1r/ppp2ppp/1q2pn2/8/3P4/2N2N2/PPPB1PPP/1R1QKB1R_b_Kkq_-_7_7"
SDA = "fen:r2qk1nr/p3ppbp/b1pp2p1/8/Q2PP3/2N2N2/PP3PPP/R1B1K2R_b_KQkq_-_3_9"
PCA = "fen:7k/ppp5/8/PPP5/8/8/8/6K1_b_-_-_0_1"
PCB = "fen:8/ppp3k1/8/PPP5/8/8/8/6K1_w_-_-_1_2"
_P5 = {
"goring_reprise_1": ("noirs", "He took your knight:|take back, or push?",
"""[p """ + GOA + """] [m Bxg8] [z d4e5 1.24 1.2] He took your knight: [f f8g8] take back, [f c3b2] or push? [h] Take back? [m Kxg8 gaffe] He [m Qd5+] [x impact] [f d5g8] checks! Your king [m Kf8] runs, [m Qf7# mat] [x impact] and it's mate. [s tag f7 1.5 MATED] [p """ + GOB + """] Push! [m cxb2 brillant] [x impact] [f b2a1] Now your pawn eyes a rook. He [m Qf3+] checks. Block [m Qf6 brillant] with your queen! [f f6f3] He [m Bxb2] takes, you [m Qxf3] trade queens, [m Nxf3] then [m Rxg8] grab the bishop. [s tag g8 1.4 PAWN_UP] A pawn up. Follow: I never take back a good trap. So, he took your knight: [p """ + GOA + """] take back, or push?"""),
"badge_dame_a4_1": ("blancs", "He just blundered.|See why?",
"""[p """ + DAA + """] [m Nc6] [z d4e5 1.24 1.2] He just [s tag c6 1.4 BLUNDER_−5.3] blundered. See why? [h] [f c3a4] Knight to the edge! [m Na4 brillant] [x impact] [f a4b6] His queen [f d2a5 f1b5] has no safe square. [s tag b6 1.4 TRAPPED] So she sells herself [m Qxd4] for a pawn. Take her! [m Nxd4] [s tag d4 1.4 QUEEN_GONE] He gets [m Nxd4] a knight back. You keep the queen. So when a knight comes out too fast: [p """ + DAA + """] he just blundered. See why?"""),
"sicilienne_saut_d5_1": ("blancs", "His queen steps in:|push, or jump?",
"""[p """ + SDA + """] [m Qb6] [z d4e5 1.24 1.2] His queen steps in: [f e4e5] push, [f c3d5] or jump? [h] Jump! [m Nd5 brillant] [x impact] [f d5b6] She [m Qb7] hides on b7. Now [f a4a6] give your queen! [m Qxa6 brillant] [x impact] He [m Qxa6] takes. [s tag a6 1.2 QUEEN_GONE?] And your knight [m Nc7+ brillant] [x impact] [f c7e8 c7a6] checks: king and queen! [s tag c7 1.2 FORK] He [m Kd8] runs, you [m Nxa6] collect. [s tag a6 1.4 PIECE_UP] A whole piece up. So when his queen steps in: [p """ + SDA + """] push, or jump?"""),
"percee_b6_1": ("blancs", "King's coming:|side pawn, or middle?",
"""[p """ + PCA + """] [m Kg7] [z d6 1.24 1.2] King's coming: [f a5a6] side pawn, [f b5b6] or middle? [h] Side? [m a6 gaffe] He [m bxa6] takes, [s tag a6 1.4 BLOCKED] and you're stuck. [p """ + PCB + """] Middle! [m b6 brillant] [x impact] [f a7b6 c7b6] He [m axb6] takes. Now the other [m c6 brillant] [x impact] one, for free! He [m bxc6] takes again. The last pawn [m a6] [f a6a8] walks: [s tag a8 1.4 UNSTOPPABLE] too far for his king. Follow: three pawns, one genius, zero patience. So, king's coming: [p """ + PCA + """] side pawn, or middle?"""),
"percee_b6_1_fr": ("blancs", "Le roi arrive :|pion du bord, ou du milieu ?",
"""[p """ + PCA + """] [m Kg7] [z d6 1.24 1.2] Le roi arrive : [f a5a6] pion du bord, [f b5b6] ou du milieu ? [h] Le bord ? [m a6 gaffe] Il [m bxa6] prend, [s tag a6 1.4 BLOQUÉ] tu es bloqué. [p """ + PCB + """] Le milieu ! [m b6 brillant] [x impact] [f a7b6 c7b6] Il [m axb6] prend. Et l'autre, [m c6 brillant] [x impact] cadeau ! Il [m bxc6] reprend encore. Le dernier pion [m a6] [f a6a8] file : [s tag a8 1.4 INARRÊTABLE] son roi est trop loin. Abonne-toi : trois pions, zéro patience. Alors, le roi arrive : [p """ + PCA + """] pion du bord, ou du milieu ?"""),
"badge_dame_a4_1_fr": ("blancs", "Il vient de gaffer.|Tu vois pourquoi ?",
"""[p """ + DAA + """] [m Nc6] [z d4e5 1.24 1.2] Il vient [s tag c6 1.4 GAFFE_−5,3] de gaffer. Tu vois pourquoi ? [h] [f c3a4] Le cavalier au bord ! [m Na4 brillant] [x impact] [f a4b6] Sa dame [f d2a5 f1b5] n'a plus une case sûre. [s tag b6 1.4 PIÉGÉE] Alors elle se vend [m Qxd4] pour un pion. Prends-la ! [m Nxd4] [s tag d4 1.4 DAME_PERDUE] Il récupère [m Nxd4] un cavalier. Tu gardes la dame. Alors quand un cavalier sort trop vite : [p """ + DAA + """] il vient de gaffer. Tu vois pourquoi ?"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P5.items()})
QUESTIONS.update({k: v[1] for k, v in _P5.items()})

# 6/12 (Producteur) : file du 6/12. Française Milner-Barry (7…Nxd4?? 8.Nxd4 Qxd4 9.Bb5+ Bd7 10.Bxd7+ Kxd7 11.Qxd4, +9 ; 7…Bd7! = 0),
# Horwitz (5…f6?? 6.Qh5+ g6 7.Nxg6 hxg6 8.Qxh8, +8,5 à profondeur 18), Canal 1934 (10…O-O-O 11.axb4 Qxa1+ 12.Kd2 Qxh1 13.Qxc6+ bxc6 14.Ba6#),
# Bernstein – Capablanca 1914 (29…Qb1+ 30.Qf1 Qxa2 = 0 ; 29…Qb2!! −8 ; 30.Qxb2 Rd1#) : python-chess + Stockfish 19 vérifiés.
FRA = "fen:r1b1kbnr/pp3ppp/1qn1p3/3pP3/3p4/2PB1N2/PP3PPP/RNBQK2R_w_KQkq_-_0_7"
FRB = "fen:r1b1kbnr/pp3ppp/1qn1p3/3pP3/3P4/3B1N2/PP3PPP/RNBQK2R_b_KQkq_-_0_7"
HWA = "fen:rn1qk1nr/pbpp1ppp/1p1bp3/4N3/3P1B2/4P3/PPP2PPP/RN1QKB1R_b_KQkq_-_2_5"
CNA = "fen:r3k1nr/pp1n1ppp/2p1p3/q7/1b1P1B2/P1N2Q1P/1PP1BPP1/R3K2R_b_KQkq_-_0_10"
CPA = "fen:3r2k1/p4ppp/1q6/8/8/2r1P3/P3QPPP/2R3K1_w_-_-_0_29"
CPB = "fen:3r2k1/p4ppp/1q6/8/8/2R1P3/P3QPPP/6K1_b_-_-_0_29"
_P6 = {
"francaise_pion_d4_1": ("noirs", "Free pawn:|take it, or develop?",
"""[p """ + FRA + """] [m cxd4] [z d4e5 1.24 1.2] [f c6d4] Free pawn: [s tag d4 1.2 FREE_PAWN?] take it, [f c8d7] or develop? [h] Take it? [m Nxd4 gaffe] Take, [m Nxd4] take, [m Qxd4] [s tag d4 1.2 FREE?] free! [m Bb5+ brillant] [x impact] [f b5e8] Check! [f d1d4] And his queen sees yours. You [m Bd7] block, he [m Bxd7+] trades, [m Kxd7] and [m Qxd4] [x impact] [s tag d4 1.4 QUEEN_LOST] your queen is gone. [p """ + FRB + """] Develop first! [m Bd7 meilleur] [f d7b5] Now his bishop check is covered. My followers never grab too early. Join them. So, free pawn: [p """ + FRA + """] take it, or develop?"""),
"badge_horwitz_f6_1": ("blancs", "He just blundered.|See why?",
"""[p """ + HWA + """] [m f6] [z e5f6 1.24 1.2] He just [s tag f6 1.4 BLUNDER_−8.4] blundered. See why? [h] [f f6e5] Don't move your knight! [m Qh5+ brillant] [x impact] [f h5e8] Check on h5! [m g6] [f g6h5] He blocks. [f e5g6] Now your knight [m Nxg6 brillant] [x impact] jumps in anyway! [f g6h8] [m hxg6] He takes it. [f h5h8] And the [m Qxh8] [x impact] [s tag h8 1.4 ROOK_WON] corner rook is yours. So when a pawn kicks your knight: [p """ + HWA + """] he just blundered. See why?"""),
"peruvienne_1934_1": ("blancs", "Free bishop:|take it, or leave it?",
"""[p """ + CNA + """] [m O-O-O] [z c4d4 1.24 1.2] [f a3b4] Free bishop: [s tag b4 1.2 FREE_BISHOP?] take it, [f a5a1] or leave it? [h] Take it! [m axb4 brillant] [x impact] One rook [m Qxa1+] [s tag a1 1.2 ROOK_1] gone, with check. Step [m Kd2] up. He grabs [m Qxh1] [s tag h1 1.2 ROOK_2] the other one. Two rooks down... [f f3c6] now give your queen! [m Qxc6+ brillant] [x impact] [f b7c6] He has to take. [m bxc6] [f e2a6] Bishop: [m Ba6# mat] [x impact] checkmate! [s tag c8 1.5 CHECKMATE] Subscribe, it's cheaper than two rooks. So, free bishop: [p """ + CNA + """] take it, or leave it?"""),
"capablanca_db2_1": ("noirs", "Weak back rank:|check, or sneak in?",
"""[p """ + CPA + """] [m Rxc3] [z c3d4 1.24 1.2] Weak back rank: [f b6b1] check, [f b6b2] or sneak in? [h] Check? [m Qb1+] He [m Qf1] blocks, you [m Qxa2] win a pawn. [s tag a2 1.2 ONLY_EQUAL] That's all. [p """ + CPB + """] Sneak in! [m Qb2 brillant] [x impact] No check, [f b2c3 b2e2] but she hits rook and queen. [f e2b2] He takes her? [m Qxb2] [f d8d1] Rook down: [m Rd1# mat] [x impact] checkmate! [s tag d1 1.5 CHECKMATE] Capablanca played this in 1914. So, weak back rank: [p """ + CPA + """] check, or sneak in?"""),
"peruvienne_1934_1_fr": ("blancs", "Fou gratuit :|tu prends, ou tu laisses ?",
"""[p """ + CNA + """] [m O-O-O] [z c4d4 1.24 1.2] [f a3b4] Fou gratuit : [s tag b4 1.2 GRATUIT_?] tu prends, [f a5a1] ou tu laisses ? [h] Prends ! [m axb4 brillant] [x impact] Une tour [m Qxa1+] [s tag a1 1.2 TOUR_1] tombe, avec échec. Monte [m Kd2] ton roi. Il mange [m Qxh1] [s tag h1 1.2 TOUR_2] l'autre. Deux tours de moins... [f f3c6] maintenant donne ta dame ! [m Qxc6+ brillant] [x impact] [f b7c6] Il doit prendre. [m bxc6] [f e2a6] Le fou : [m Ba6# mat] [x impact] échec et mat ! [s tag c8 1.5 ÉCHEC_ET_MAT] Abonne-toi, ça coûte moins cher que deux tours. Alors, fou gratuit : [p """ + CNA + """] tu prends, ou tu laisses ?"""),
"badge_horwitz_f6_1_fr": ("blancs", "Il vient de gaffer.|Tu vois pourquoi ?",
"""[p """ + HWA + """] [m f6] [z e5f6 1.24 1.2] Il vient [s tag f6 1.4 GAFFE_−8,4] de gaffer. Tu vois pourquoi ? [h] [f f6e5] Ne bouge pas ton cavalier ! [m Qh5+ brillant] [x impact] [f h5e8] Échec en h5 ! [m g6] [f g6h5] Il bloque. [f e5g6] Ton cavalier [m Nxg6 brillant] [x impact] saute quand même ! [f g6h8] [m hxg6] Il le prend. [f h5h8] Et la tour [m Qxh8] [x impact] [s tag h8 1.4 TOUR_GAGNÉE] du coin est à toi. Alors quand un pion chasse ton cavalier : [p """ + HWA + """] il vient de gaffer. Tu vois pourquoi ?"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P6.items()})
QUESTIONS.update({k: v[1] for k, v in _P6.items()})

# 7/12 (Producteur) : file du 7/12. Française 4.Bg5 (4…Nxe4?? 5.Bxd8 Kxd8 +5,5 ; 4…dxe4 +0,4), pat roi + dame (Qc7 et Kc7 pat, Qb7#),
# piège sibérien (9.h3?? −2,8 ; 9…Nd4! 10.Nxd4?? Qh2#), Opéra Morphy 1858 (16.Qxe6+ fxe6 −1,2 ; 16.Qb8+!! Nxb8 17.Rd8#) : python-chess + Stockfish 18 vérifiés.
BRA0 = "fen:rnbqkb1r/ppp2ppp/4pn2/3p4/3PP3/2N5/PPP2PPP/R1BQKBNR_w_KQkq_-_2_4"
BRB = "fen:rnbqkb1r/ppp2ppp/4pn2/3p2B1/3PP3/2N5/PPP2PPP/R2QKBNR_b_KQkq_-_3_4"
PTA0 = "fen:8/k7/1QK5/8/8/8/8/8_b_-_-_0_1"
PTA = "fen:k7/8/1QK5/8/8/8/8/8_w_-_-_1_2"
SBA = "fen:r1b1kb1r/ppqp1ppp/2n1p3/8/2B1P1n1/2N2N2/PP2QPPP/R1B2RK1_w_kq_-_6_9"
OPA0 = "fen:4kb1r/p2B1ppp/4qn2/4p1B1/4P3/1Q6/PPP2PPP/2KR4_b_k_-_0_15"
OPA = "fen:4kb1r/p2n1ppp/4q3/4p1B1/4P3/1Q6/PPP2PPP/2KR4_w_k_-_0_16"
_P7 = {
"francaise_burn_e4_1": ("noirs", "Take on e4:|knight, or pawn?",
"""[p """ + BRA0 + """] [m Bg5] [z e4f6 1.24 1.2] [f f6e4] Take on e4: knight, [f d5e4] or pawn? [h] Knight? [m Nxe4 gaffe] [f g5d8] [s tag f6 1.2 PINNED] It was pinned! The bishop [m Bxd8] [x impact] takes your queen, your king [m Kxd8] takes back: [s tag d8 1.4 QUEEN_LOST] a queen for a bishop. [p """ + BRB + """] Pawn takes! [m dxe4 meilleur] [f f8e7] Next, your bishop breaks the pin. Subscribe: the one free thing here that isn't a trap. So, take on e4: [p """ + BRA0 + """] knight, or pawn?"""),
"sans_pat_b6_1": ("blancs", "One slip is stalemate:|which move wins?",
"""[p """ + PTA0 + """] [m Ka8] [z b7 1.24 1.2] [f b6c7] One slip is stalemate: [f c6c7] which move wins? [h] Queen to c7? [m Qc7 gaffe] [s tag a8 1.2 STALEMATE] Stalemate. [p """ + PTA + """] King up? [m Kc7 gaffe] [s tag a8 1.2 STALEMATE_TOO] Stalemate too. [p """ + PTA + """] [f b6b7] Queen to b7: [m Qb7# mat] [x impact] [s tag b7 1.5 CHECKMATE] checkmate! Before you move, look at his squares. So, one slip is stalemate: [p """ + PTA0 + """] which move wins?"""),
"siberien_badge_h3_1": ("noirs", "He just blundered.|See why?",
"""[p """ + SBA + """] [m h3] [z g4h3 1.24 1.2] He just [s tag h3 1.4 BLUNDER_−2.8] blundered. See why? [h] [f h3g4] He kicks your knight. Don't retreat! [m Nd4 brillant] [x impact] [f d4e2] Knight to d4 hits his queen. He grabs [m Nxd4] the knight... [f c7h2] queen to h2: [m Qh2# mat] [x impact] [s tag h2 1.5 CHECKMATE] checkmate! So when a pawn kicks your knight: [p """ + SBA + """] he just blundered. See why?"""),
"opera_dame_b8_1": ("blancs", "Trade queens,|or sacrifice yours?",
"""[p """ + OPA0 + """] [m Nxd7] [z c7d6 1.24 1.2] [f b3e6] Trade queens, [f b3b8] or sacrifice yours? [h] Trade? [m Qxe6+] He takes [m fxe6] back, [s tag e6 1.2 WIN_GONE] and the win is gone. [p """ + OPA + """] Sacrifice! [m Qb8+ brillant] [x impact] Queen to b8: [f b8e8] check! He has to take. [m Nxb8] [f d1d8] Rook to d8: [m Rd8# mat] [x impact] [s tag d8 1.5 CHECKMATE] checkmate! Subscribe: Morphy did it at the opera, I do it on my couch. So, trade queens, [p """ + OPA0 + """] or sacrifice yours?"""),
"sans_pat_b6_1_fr": ("blancs", "Une erreur et c'est pat :|quel coup gagne ?",
"""[p """ + PTA0 + """] [m Ka8] [z b7 1.24 1.2] [f b6c7] Une erreur et c'est pat : [f c6c7] quel coup gagne ? [h] Dame en c7 ? [m Qc7 gaffe] [s tag a8 1.2 PAT] Pat. [p """ + PTA + """] Le roi avance ? [m Kc7 gaffe] [s tag a8 1.2 PAT_AUSSI] Pat aussi. [p """ + PTA + """] [f b6b7] Dame en b7 : [m Qb7# mat] [x impact] [s tag b7 1.5 ÉCHEC_ET_MAT] échec et mat ! Abonne-toi : c'est gratuit, et ce n'est pas un pat. Alors, une erreur et c'est pat : [p """ + PTA0 + """] quel coup gagne ?"""),
"francaise_burn_e4_1_fr": ("noirs", "Prends en e4 :|cavalier, ou pion ?",
"""[p """ + BRA0 + """] [m Bg5] [z e4f6 1.24 1.2] [f f6e4] Prends en e4 : cavalier, [f d5e4] ou pion ? [h] Le cavalier ? [m Nxe4 gaffe] [f g5d8] [s tag f6 1.2 CLOUÉ] Il était cloué ! Le fou [m Bxd8] [x impact] prend ta dame, ton roi [m Kxd8] reprend : [s tag d8 1.4 DAME_PERDUE] une dame pour un fou. [p """ + BRB + """] Le pion prend ! [m dxe4 meilleur] [f f8e7] Ensuite, ton fou casse le clouage. Alors, prends en e4 : [p """ + BRA0 + """] cavalier, ou pion ?"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P7.items()})
QUESTIONS.update({k: v[1] for k, v in _P7.items()})

# 7/12 après-midi (Claude, test demandé par Simon) : cahier des charges collé par Simon (réponse Studio) appliqué à une position
# déjà vérifiée et déjà publiée (decouverte_cavalier_1, réserve n° 11, Écossaise, 4 parties Lichess, ~1401 Elo : 10.O-O?? (−4,1)
# Nxd5 11.Qxd5 Bxg5 12.Nxg5 Qxg5 ; aucune ligne rejouée, aucun coup inventé). Ajouts du cahier des charges : badge BLUNDER chiffré
# dès le coup fautif, badge sur la pièce qui dévoile l'attaque, badge du gain matériel final, durée visée ≤ 18 s, AUCUN CTA parlé
# (ni Follow ni Subscribe) nulle part dans le script — pour isoler cette variable-là, contrairement à francaise_burn_e4_1 et
# opera_dame_b8_1 (file du 7/12, 22 s, CTA juste avant la boucle : exactement ce que Studio vient de pointer comme cause de la chute).
TEST_POS = "fen:r1bqk2r/pp2bppp/3p1n2/3Bp1B1/4P3/5N2/PPP2PPP/R2QK2R_w_KQkq_-_1_10"
_TEST_7_12 = {
"test_cahier_7_12_1": ("noirs", "He just castled.|Free piece?",
"""[p """ + TEST_POS + """] [m O-O gaffe] [z d5g5 1.24 1.2] He just [s tag g1 1.4 BLUNDER_-4.1] castled. Free piece? [h] [m Nxd5 brillant] [x impact] Knight takes! [f e7g5] [s tag g5 1.2 HIDDEN] That knight was hiding a bishop. [m Qxd5] He takes back. [m Bxg5] Bishop takes bishop. [m Nxg5] He grabs it. [m Qxg5 brillant] [x impact] The queen [s tag g5 1.6 +1_PIECE] takes it: a piece up! So when a knight blocks a bishop: [p """ + TEST_POS + """] would you have seen it?"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _TEST_7_12.items()})
QUESTIONS.update({k: v[1] for k, v in _TEST_7_12.items()})

# 7/12 après-midi, v3 (Claude, test demandé par Simon, script d'exécution seconde par seconde collé par Simon) : EXACTEMENT le
# même script que test_cahier_7_12_1 (même position déjà vérifiée, même texte, même coups), pour isoler à elle seule les 2
# nouvelles règles de rendu du §4 : glissement de pièce 0,25 s pile (au lieu de 0,28 s) et sous-titres resserrés à 2-3 mots
# max par bloc (au lieu de 2 à 5 mots). Comparaison directe avec test_cahier_7_12_1 : seuls ces 2 réglages changent.
_TEST_7_12_V3 = {
"test_cahier_7_12_3": _TEST_7_12["test_cahier_7_12_1"],
}
PERSO.update({"test_cahier_7_12_3": PERSO["test_cahier_7_12_1"]})
QUESTIONS.update({"test_cahier_7_12_3": QUESTIONS["test_cahier_7_12_1"]})

# 7/12 après-midi, v4 (Claude, corrections demandées par Studio sur test_cahier_7_12_3, collées par Simon) : MÊMES coups,
# même position déjà vérifiée (TEST_POS, decouverte_cavalier_1), texte corrigé selon 3 retours précis de Studio :
# 1) hook plus direct ("Free piece?" -> "...and lost a piece.", suscite un mystère immédiat sur le COMMENT au lieu d'annoncer
#    juste un "coup gratuit" qui prêtait à confusion avec le roque lui-même) ;
# 2) la série de 4 reprises ("He takes back. Bishop takes bishop. He grabs it. The queen takes it...") condensée en une seule
#    phrase fluide ("If he takes back, the bishops trade, and the queen cleans up...") pour accélérer le rythme perçu ;
# 3) boucle rendue invisible : fin ouverte ("...and...") qui s'enchaîne directement avec "He just castled" du début, au lieu
#    d'une question fermée ("would you have seen it?") qui marquait une coupure nette.
# Non repris : la cadence exacte "toutes les 0,8 s" suggérée par Studio pour les reprises demanderait de descendre sous
# l'écart minimum de 1 s entre deux coups (ECART_COUPS, outils/coach2.py) que Simon a lui-même fixé le 1/12 ("la tour part
# hyper vite, on n'a pas le temps de voir") : on ne touche pas à ce réglage global sans le lui demander d'abord.
_TEST_7_12_V4 = {
"test_cahier_7_12_4": ("noirs", "He just castled|and lost a piece.",
"""[p """ + TEST_POS + """] [m O-O gaffe] [z d5g5 1.24 1.2] He just [s tag g1 1.4 BLUNDER_-4.1] castled, and lost a piece. [h] [m Nxd5 brillant] [x impact] Knight takes! [f e7g5] [s tag g5 1.2 HIDDEN] That knight was hiding a bishop. If [m Qxd5] he takes back, the bishops [m Bxg5] trade, and the queen [m Nxg5] cleans [m Qxg5 brillant] [x impact] up: a full piece [s tag g5 1.6 +1_PIECE] up! So when a knight blocks a bishop, [p """ + TEST_POS + """] and..."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _TEST_7_12_V4.items()})
QUESTIONS.update({k: v[1] for k, v in _TEST_7_12_V4.items()})

# 7/12 après-midi, v2 (Claude, test demandé par Simon, cahier des charges technique Studio plus précis) : même position déjà vérifiée
# et déjà publiée que francaise_pion_d4_1 (française échange, Milner-Barry ; python-chess + Stockfish déjà confirmés), avec :
# flèche ROUGE (nouveau : préfixe "!" devant la paire de cases, voir outils/coach.py) sur la case du piège (c6d4, le pion gratuit
# qui ne l'est pas), flèche orange sur le coup sûr (développer), zoom explicite à 1.22 (plafond du cahier des charges : jamais plus
# de 1.30), et retrait de la phrase "My followers never grab too early. Join them." (CTA déguisé) pour une boucle plus nette.
FRA2 = "fen:r1b1kbnr/pp3ppp/1qn1p3/3pP3/3p4/2PB1N2/PP3PPP/RNBQK2R_w_KQkq_-_0_7"
FRB2 = "fen:r1b1kbnr/pp3ppp/1qn1p3/3pP3/3P4/3B1N2/PP3PPP/RNBQK2R_b_KQkq_-_0_7"
_TEST_7_12_V2 = {
"test_cahier_7_12_2": ("noirs", "Free pawn:|take it, or develop?",
"""[p """ + FRA2 + """] [m cxd4] [z d4e5 1.22 1.2] [f !c6d4] Free pawn: [s tag d4 1.2 FREE_PAWN?] take it, [f c8d7] or develop? [h] Take it? [m Nxd4 gaffe] Take, [m Nxd4] take, [m Qxd4] free! [m Bb5+ brillant] [x impact] Check! And his queen sees yours. You [m Bd7] block, he [m Bxd7+] trades, [m Kxd7] and [m Qxd4] [x impact] [s tag d4 1.4 QUEEN_LOST] your queen is gone. [p """ + FRB2 + """] Develop first! [m Bd7 meilleur] [f d7b5] Now his bishop check is covered. So, free pawn: [p """ + FRA2 + """] take it, or develop?"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _TEST_7_12_V2.items()})
QUESTIONS.update({k: v[1] for k, v in _TEST_7_12_V2.items()})

# 7/12 après-midi, v5 (Claude, corrections demandées par Studio sur test_cahier_7_12_2, collées par Simon) : MÊMES coups,
# même position, même hook, même flèche rouge/orange, même cadence de punition (jugée "excellente" par Studio) ; seule la
# fin est corrigée, pour 2 raisons précises :
# 1) la fin était 1 s trop lente (3,4 s pour dire "So, free pawn: take it, or develop?") : le spectateur a le temps de
#    comprendre que c'est fini et de swiper avant la boucle -> raccourci, la vidéo passe de 20,0 s à ~18,5 s visées ;
# 2) la phrase de fin répétait mot pour mot la phrase de début ("free pawn: take it, or develop?" des 2 côtés), ce qui fait
#    "bégayer" l'audio au rebouclage -> remplacée par une phrase OUVERTE ("Before you grab that...") qui se complète à
#    l'oreille avec "Free pawn: take it, or develop?" du tout début, sans jamais répéter les mêmes mots.
# Orientation du plateau (Studio demandait à vérifier "Noirs en bas") : déjà correcte, rien à changer -- "cote":"noirs" met
# coach.FLIP = True, et bxy()/xy() (outils/coach.py) retournent les pièces ET les flèches dans le même repère retourné,
# donc la flèche rouge c6-d4 tombe bien sur le mauvais coup du spectateur qui joue les Noirs.
_TEST_7_12_V5 = {
"test_cahier_7_12_5": ("noirs", "Free pawn:|take it, or develop?",
"""[p """ + FRA2 + """] [m cxd4] [z d4e5 1.22 1.2] [f !c6d4] Free pawn: [s tag d4 1.2 FREE_PAWN?] take it, [f c8d7] or develop? [h] Take it? [m Nxd4 gaffe] Take, [m Nxd4] take, [m Qxd4] free! [m Bb5+ brillant] [x impact] Check! And his queen sees yours. You [m Bd7] block, he [m Bxd7+] trades, [m Kxd7] and [m Qxd4] [x impact] [s tag d4 1.4 QUEEN_LOST] your queen is gone. [p """ + FRB2 + """] Develop first! [m Bd7 meilleur] [f d7b5] Now his bishop check is covered. Before you grab [p """ + FRA2 + """] that..."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _TEST_7_12_V5.items()})
QUESTIONS.update({k: v[1] for k, v in _TEST_7_12_V5.items()})


# 7/12 après-midi, v6 (Claude, corrections détaillées de Studio sur les 5 scripts "précision" envoyés sans vidéo) : 4 des 5
# scripts corrigés et rendus (ordre de publication conseillé par Studio) ; le 5e (Marshall, sacrifice grec) laissé en réserve
# sur conseil de Studio lui-même ("le moins percutant du lot", finit sur une menace plutôt qu'un mat net).
# Corrections communes aux 4 : durée totale resserrée (reset du plateau dès la fin du dernier coup, pas de temps mort) ;
# boucle OUVERTE (plus de question fermée répétée) ; évite de nommer les cases à l'oral (gardé seulement quand le mot sert
# la phrase, ex. "en passant" est le nom du coup, pas une case).
# Script 3 (Petrov) : Studio proposait de faire jouer O-O?? en direct à 0:00.5 puis Ng3+ à 0:03.0. Vérifié : la position de
# départ (roi en h1, tour en f1) ne vient PAS d'un petit roque standard (qui donnerait Kg1/Rf1, pas Kh1/Rf1) -- on ignore
# d'où vient exactement cette position dans la partie Lichess réelle (réserve n° 16), donc JOUER un "O-O??" inventé
# afficherait un coup qui n'a probablement pas eu lieu tel quel dans la vraie partie (principe Q : jamais un coup inventé).
# À la place : on garde le mécanisme de pause "trouve le coup" déjà présent dans le script original (compte à rebours),
# qui donne le même temps de recherche au spectateur sans fabriquer d'historique.

STANLEY_V = STANLEY
KRAUSE_V = KRAUSE
PASSANT_V = PASSANT
PETROV_V = "fen:rnb1k2r/ppp2ppp/5q2/2bpN3/4nP2/3B4/PPPP2PP/RNBQ1R1K_b_kq_-_2_7"

_V6 = {
"test_vienne_stanley_v2": ("blancs", "Free rook.|Take it?",
"""[p """ + STANLEY_V + """] [f g7h8] A rook in the corner has no defender. Free rook—take it? [h] [m Qxh8 gaffe] He does, and walks straight into a trap. [m Qg4+ brillant] [z g4 1.2 1.2] Queen checks! [m Ke1] The king runs, [m Nxc2+ brillant] [f c2e1 c2a1] the knight forks, [m Kf1] and [m Qd1# mat] [x impact] [z d1 1.2 1.2] the queen delivers checkmate. When a rook looks this [p """ + STANLEY_V + """] free..."""),

"test_krause_bxf6_v2": ("blancs", "Free knight?|Think again.",
"""[p """ + KRAUSE_V + """] [f g5f6] White's bishop sees a free knight. Should he grab it? [h] [m Bxf6 gaffe] He takes—and walks into check! [m Bxf2+ brillant] [z f2 1.2 1.2] [f !e1f2 b6f2] The king can't capture because the queen covers it. [m Kd2] He steps up, [m Qe3# mat] [x impact] [z e3 1.2 1.2] and the queen slides in for checkmate. So before you grab a [p """ + KRAUSE_V + """] free knight..."""),

"test_petrov_mat3_v2": ("noirs", "King in the corner.|Mate in 3!",
"""[p """ + PETROV_V + """] [s tag h1 1.4 SAFE?] White tucks his king into the corner. [h] Looks safe? Black has mate in three. Can you find it? [q 2 Find_it?] [m Ng3+ brillant] [z g3 1.2 1.2] The knight jumps in, check! [m hxg3] The pawn must take: [f c5g1] the bishop blocks the escape. [m Qh6+ brillant] The queen slides over, check again. [m Qh5] White can only block, [m Qxh5# mat] [x impact] [z h5 1.2 1.2] and she takes for checkmate. Next time a king [p """ + PETROV_V + """] tucks..."""),

"test_passant_decouverte_v2": ("blancs", "King in check.|Watch this.",
"""[p """ + PASSANT_V + """] [s tag f7 1.0 CHECK] Black's king is in check. The corner looks safe. [h] [m Kg8 gaffe] He flees there— [m Qb3+ brillant] [z b3 1.2 1.2] the queen cuts across the long diagonal. [m d5] Only one shield left: the pawn jumps two squares. [m exd6+ brillant] [z d6 1.2 1.2] Then the magic move: en passant, check is back! [m Be6] The last defender falls: [m Qxe6# mat] [x impact] [z e6 1.2 1.2] checkmate. That's why when [p """ + PASSANT_V + """] Black's..."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V6.items()})
QUESTIONS.update({k: v[1] for k, v in _V6.items()})

# 7/12 soir, v7 (Claude, Master Prompt verrouillé de Studio, marketing/master-prompt-scripts-7-12.md) : Vienne et Krause
# corrigés -- dialogue après le mat raccourci à ≤ 3 s (plus de "temps mort de fin"), et pour Krause la flèche qui comble le
# trou du milieu déplacée sur un mot PLUS TARD dans l'explication (plus au même instant que le coup, qui ne comblait rien).
# Petrov (Script 3 du Master Prompt) mis en réserve : voir marketing/master-prompt-scripts-7-12.md, faille non corrigible
# sans fabriquer un coup d'ouverture qui n'a probablement pas eu lieu dans la vraie partie.
_V7 = {
"test_vienne_stanley_v3": ("blancs", "Free rook.|Take it?",
"""[p """ + STANLEY_V + """] [f g7h8] A rook in the corner has no defender. Free rook—take it? [h] [m Qxh8 gaffe] He does, and walks straight into a trap. [m Qg4+ brillant] [z g4 1.2 1.2] Queen checks! [m Ke1] The king runs, [m Nxc2+ brillant] [f c2e1 c2a1] the knight forks, [m Kf1] and [m Qd1# mat] [x impact] [z d1 1.2 1.2] checkmate. [p """ + STANLEY_V + """] Free rook, look twice..."""),

"test_krause_bxf6_v3": ("blancs", "Free knight?|Think again.",
"""[p """ + KRAUSE_V + """] [f g5f6] White's bishop sees a free knight. Should he grab it? [h] [m Bxf6 gaffe] He takes—and walks into check! [m Bxf2+ brillant] [z f2 1.2 1.2] The king can't [f !e1f2 b6f2] capture: the queen covers it. [m Kd2] He steps up, [m Qe3# mat] [x impact] [z e3 1.2 1.2] checkmate. [p """ + KRAUSE_V + """] Free knight? Think twice..."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V7.items()})
QUESTIONS.update({k: v[1] for k, v in _V7.items()})

# 7/12 soir, v7 bis (Claude) : prise en passant resserrée (21,6 s réels -> trop long, Master Prompt veut 12,5-16,5 s max) ;
# narration raccourcie, mêmes coups, même position, même sticker CHECK au départ.
_V7B = {
"test_passant_decouverte_v3": ("blancs", "King in check.|Watch this.",
"""[p """ + PASSANT_V + """] [s tag f7 1.0 CHECK] Black's king is in check. The corner looks safe. [h] [m Kg8 gaffe] He flees there— [m Qb3+ brillant] [z b3 1.2 1.2] the queen cuts the long diagonal. [m d5] One shield left: a pawn jumps two squares. [m exd6+ brillant] [z d6 1.2 1.2] Then the magic move: en passant, check is back! [m Be6] The last shield falls— [m Qxe6# mat] [x impact] [z e6 1.2 1.2] checkmate. [p """ + PASSANT_V + """] Black's king, in check..."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V7B.items()})
QUESTIONS.update({k: v[1] for k, v in _V7B.items()})

# 7/12 soir, v8 (Claude) : prise en passant encore resserrée (v3 = 20,8 s réels, la voix tient ~0,48 s/mot) -> ~32 mots visés.
_V8 = {
"test_passant_decouverte_v4": ("blancs", "King in check.|Watch this.",
"""[p """ + PASSANT_V + """] [s tag f7 1.0 CHECK] Black's king is in check. The corner looks safe. [h] [m Kg8 gaffe] He flees— [m Qb3+ brillant] [z b3 1.2 1.2] the queen cuts across. [m d5] One shield: a pawn leaps. [m exd6+ brillant] [z d6 1.2 1.2] En passant—check is back! [m Be6] The last shield falls— [m Qxe6# mat] [x impact] [z e6 1.2 1.2] checkmate. [p """ + PASSANT_V + """] Black's king, in check..."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V8.items()})
QUESTIONS.update({k: v[1] for k, v in _V8.items()})

# 7/12 16 h 30 (Claude, feu vert de Simon : « fais-en 1 pour commencer ») : Englund en format COURT (script 5 de
# marketing/scripts-precision-7-12.md). Nb5?? à 0,5 s, Qg1+ ~3,0 s, mat étouffé ~6 s, fin ~9 s, boucle ouverte.
EN_C = "fen:r1b1k2r/ppp2ppp/3p4/2b5/3qPPn1/2NB4/PPP3PP/R1BQ1R1K_w_kq_-_3_11"
_V9 = {
"test_englund_court_v1": ("noirs", "His knight attacks|your queen.",
"""[p """ + EN_C + """] [m Nb5 gaffe] [z d4e5 1.24 1.2] His knight [f b5d4] attacks your queen. [s tag d4 1.2 QUEEN_ATTACKED] Run? [h] No: [m Qg1+ brillant] check! [f g1h1] Rook [m Rxg1] takes. [f f2h1] Now the knight [m Nf2# mat] [x impact] mates. [s tag h1 1.5 SMOTHERED_MATE] So when your queen's attacked, [p """ + EN_C + """] and..."""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V9.items()})
QUESTIONS.update({k: v[1] for k, v in _V9.items()})

# 7/12 17 h 20 (Claude) : Englund court v2, retour Studio sur v1 (Qg1+ à 4,08 s au lieu de ~3 s, trou de 3,6 s) :
# on supprime « His knight attacks » (le cavalier est déjà à l'écran), boucle « So when your | queen's attacked. »
_V10 = {
"test_englund_court_v2": ("noirs", "Queen's attacked:|run, or check?",
"""[p """ + EN_C + """] [m Nb5 gaffe] [z d4e5 1.24 1.2] [f b5d4] Queen's attacked. [s tag d4 1.2 QUEEN_ATTACKED] Run? [h] No: [m Qg1+ brillant] check! [f g1h1] The rook [m Rxg1] must take. [f f2h1] And the knight [m Nf2# mat] [x impact] mates. [s tag h1 1.5 SMOTHERED_MATE] So when [p """ + EN_C + """] your"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V10.items()})
QUESTIONS.update({k: v[1] for k, v in _V10.items()})

# 7/12 17 h 30 (Claude) : Englund court v3. v2 = 8,2 s (sous le plancher de 9 s ; Qg1+ bien à 3,02 s, mat à 5,96 s) -> on rallonge APRÈS Qg1+
# (« jumps in: mate. ») pour que le mat tombe vers 6,3 s et la fin vers 9,2 s (dernier coup ≤ 3,2 s avant la fin).
_V11 = {
"test_englund_court_v3": ("noirs", "Queen's attacked:|run, or check?",
"""[p """ + EN_C + """] [m Nb5 gaffe] [z d4e5 1.24 1.2] [f b5d4] Queen's attacked. [s tag d4 1.2 QUEEN_ATTACKED] Run? [h] No: [m Qg1+ brillant] check! [f g1h1] The rook [m Rxg1] must take. [f f2h1] And the knight jumps [m Nf2# mat] [x impact] in: mate. [s tag h1 1.5 SMOTHERED_MATE] So when [p """ + EN_C + """] your"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V11.items()})
QUESTIONS.update({k: v[1] for k, v in _V11.items()})

# 7/12 18 h 20 (Claude) : Englund court v4 = même texte que v3 ; sert à valider les nouveaux réglages moteur (2-3 zooms minimum, whoosh sur flèches/zooms, micro-secousse + flash sur !! et mat).
_V12 = {"test_englund_court_v4": _V11["test_englund_court_v3"]}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V12.items()})
QUESTIONS.update({k: v[1] for k, v in _V12.items()})

# 7/12 18 h 40 (Claude, Simon : « fais les 3 en ajustant avec tous les mark up ») : batch 1, scripts 3, 9 et A de marketing/scripts-precision-7-12.md
# avec les corrections de Studio (début/fin de boucle), le Master Prompt (gaffe à 0,5 s, solution ~3 s, zéro case dite, zéro CTA, fin ≤ 3,2 s après le dernier coup)
# et les règles du 7/12 soir (flèche ~0,6 s avant le coup). Lignes vérifiées python-chess.
MORRA_C = "fen:r1bqkbnr/pp1p1ppp/2n1p3/1N6/4PB2/8/PP3PPP/R2QKBNR_b_KQkq_-_3_6"
_V13 = {
"test_vienne_v4": ("blancs", "Free rook:|take it?",
"""[p """ + STANLEY + """] [m Qxh8 gaffe] [z g7h8 1.24 1.2] [f g7h8] Rook in the corner has [f h4g4] no defender. [s tag h8 1.2 FREE_ROOK] [h] [m Qg4+ brillant] Queen checks! The king must [m Ke1] run. The [f d4c2] knight jumps [m Nxc2+ brillant] in and [f c2e1 c2a1] forks. He [m Kf1] steps aside, [f g4d1] and the queen [m Qd1# mat] [x impact] mates. [s tag d1 1.5 CHECKMATE] So before you grab [p """ + STANLEY + """] that"""),
"test_fishing_pole_v1": ("blancs", "Free knight:|take it?",
"""[p """ + FPB + """] [m hxg4 gaffe] [z g4 1.24 1.2] [f h5g4] Free knight on the edge. [s tag g4 1.2 FREE_KNIGHT] [h] He takes it, and [m hxg4 brillant] opens the door. [m Ne1] Knight runs, the [f d8h4] queen swings [m Qh4] in, a pawn [m f3] pushes, [f g4g3] another [m g3 brillant] [x impact] lands. [s tag h2 1.2 NO_WAY_OUT] [m d4] Then the [f h4h1] queen [m Qh1# mat] [x impact] mates. [s tag h1 1.5 CHECKMATE] So before you grab [p """ + FPB + """] a"""),
"test_smith_morra_court_v1": ("noirs", "Kick the knight,|or hold the center?",
"""[p """ + MORRA_C + """] [m a6 gaffe] [z b5c7 1.24 1.2] [f a6b5] You kick the knight away. [s tag c7 1.2 HOLE_ON_C7] Huge mistake. [h] [f b5c7] [m Nc7+ brillant] Check, [f c7e8 c7a8] and a fork. The queen must [m Qxc7] take. The [f f4c7] bishop [m Bxc7 brillant] [x impact] takes her. [s tag c7 1.5 QUEEN_WON] That's what happens [p """ + MORRA_C + """] when"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V13.items()})
QUESTIONS.update({k: v[1] for k, v in _V13.items()})

# 7/12 19 h 30 (Claude, Simon : feu vert pour les 7 scripts restants après le contrôle visuel des 3 premiers) : Écossaise, Albin, Dragon Ng4, Petrov,
# Hollandaise, Russe, Dragon dame piégée = scripts 1, 2, 4, 6, 7, 8, 10 de marketing/scripts-precision-7-12.md avec les corrections de Studio.
RUSSE_C = "e4 e5 Nf3 Nf6 Nxe5 d6 Nf3 Nxe4 c3"
DRAGON_Q = DRAGON_AVANT
_V14 = {
"test_ecossaise_v1": ("noirs", "He just castled|and lost a piece.",
"""[p """ + TEST_POS + """] [m O-O gaffe] [z d5g5 1.24 1.2] [f d5f6] He just castled, [s tag g1 1.4 BLUNDER] and lost a piece. [h] [f e7g5] [m Nxd5 brillant] [x impact] Knight takes! [m Qxd5] A hidden bishop. He takes back, [m Bxg5] bishops trade, [m Nxg5] the queen cleans [m Qxg5 brillant] up. [s tag g5 1.6 +1_PIECE] So when a knight blocks, [p """ + TEST_POS + """] and"""),
"test_albin_v1": ("noirs", "Bishop attacked:|retreat, or check?",
"""[p """ + ALB0 + """] [m h3 gaffe] [z h3g4 1.24 1.2] [f h3g4] His pawn attacks your bishop. [s tag g4 1.2 BISHOP_ATTACKED] Run? [h] [f e7h4] No: [m Bh4+ brillant] check! He [m Nxh4] takes the bishop, the queen [m Qxh4+] takes back with check, [f h4g3] he [m g3] blocks, and the [f h4g3] queen [m Qxg3#] [x impact] mates. [s tag g3 1.5 CHECKMATE] So watch out [p """ + ALB0 + """] when"""),
"test_dragon_ng4_v1": ("blancs", "Knight out:|take, or check?",
"""[p """ + DRA + """] [m Ng4 gaffe] [z g4 1.24 1.2] [f f1b5] He jumps the knight out. [s tag g4 1.2 KNIGHT_OUT] [h] [m Bb5+ brillant] Check! [m Bd7] He blocks. [f d1g4] The queen [m Qxg4] grabs the knight, [m Bxb5] he takes the bishop, [m Ndxb5] and I take back. [s tag b5 1.5 +3_PIECE] So when a knight goes hunting, [p """ + DRA + """] and"""),
"test_petrov_court_v1": ("blancs", "Knight attacked:|run, or block?",
"""[p """ + PRB + """] [m Nf6 gaffe] [z e4f6 1.24 1.2] [f e5c6] He runs, and the trap springs. [s tag e8 1.2 TRAP] [h] [m Nc6+ brillant] [x impact] Discovered check, and it hits the queen. [m Qe7] She runs, [m Nxe7] and she's gone. [s tag e7 1.5 QUEEN_LOST] That's what happens [p """ + PRB + """] when"""),
"test_hollandaise_court_v1": ("blancs", "Rook attacked:|run, or sacrifice?",
"""[p """ + HOA + """] [m Rh6 gaffe] [z h6h5 1.24 1.2] [f d1h5] He moves the rook, and loses everything. [s tag h6 1.2 ROOK_MOVED] [h] The queen [m Qxh5+ brillant] [x impact] sacrifices, the rook [m Rxh5] takes, and the bishop [m Bg6#] [x impact] mates. [s tag g6 1.5 CHECKMATE] So when a rook runs, [p """ + HOA + """] and"""),
"test_russe_court_v1": ("blancs", "Quiet pawn move:|what does it threaten?",
"""[p """ + RUSSE_C + """] [m c5 gaffe] [z c5a4 1.24 1.2] [f a4e8] He pushes a pawn, and the diagonal opens. [s tag e8 1.2 OPEN_DIAGONAL] [h] [m Qa4+ brillant] Check, [f a4e4] and a fork. [m Nc6] The queen takes the [m Qxe4+ brillant] [x impact] knight. [s tag e4 1.5 +1_PIECE] So watch out [p """ + RUSSE_C + """] when"""),
"test_dragon_dame_court_v1": ("blancs", "His queen wandered:|can you trap her?",
"""[p """ + DRAGON_Q + """] [m d5 gaffe] [z b4 1.24 1.2] [f e3c5] His queen wandered far from home. [s tag b4 1.2 QUEEN_OUT] [h] One bishop [m Bc5 brillant] move traps her. [s tag b4 1.5 TRAPPED] She [m Qxc3+] takes a knight, and you take [m bxc3 brillant] [x impact] her. So when a queen wanders, [p """ + DRAGON_Q + """] and"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V14.items()})
QUESTIONS.update({k: v[1] for k, v in _V14.items()})

# 7/12 20 h (Claude) : v2 des 6 scripts dont le minutage mesuré sortait des repères (Bb5+ à 1,5 s, Bh4+ à 4,3 s, fin > 3,2 s, Russe 8,5 s) ;
# boucles resserrées (« Watch out when / he … ») pour que le dernier coup tombe ≤ 3,2 s avant la fin.
_V15 = {
"test_dragon_ng4_v2": ("blancs", "Knight out:|take, or check?",
"""[p """ + DRA + """] [m Ng4 gaffe] [z g4 1.24 1.2] [f f1b5] He jumps the knight out. [s tag g4 1.2 KNIGHT_OUT] Looks safe? Not quite. [h] [m Bb5+ brillant] Check! [m Bd7] He blocks. [f d1g4] The queen [m Qxg4] grabs the knight, [m Bxb5] he takes the bishop, [m Ndxb5] and I take back. [s tag b5 1.5 +3_PIECE] Think twice [p """ + DRA + """] when"""),
"test_hollandaise_court_v2": ("blancs", "Rook attacked:|run, or sacrifice?",
"""[p """ + HOA + """] [m Rh6 gaffe] [z h6h5 1.24 1.2] [f d1h5] He moves the rook, and loses it all. [s tag h6 1.2 ROOK_MOVED] [h] The [m Qxh5+ brillant] [x impact] queen sacrifices, the rook [m Rxh5] takes, and the bishop [m Bg6#] [x impact] mates. [s tag g6 1.5 CHECKMATE] Be careful [p """ + HOA + """] when"""),
"test_russe_court_v2": ("blancs", "Quiet pawn move:|what does it threaten?",
"""[p """ + RUSSE_C + """] [m c5 gaffe] [z c5a4 1.24 1.2] [f a4e8] He pushes a pawn, and the long diagonal opens. [s tag e8 1.2 OPEN_DIAGONAL] [h] [m Qa4+ brillant] Check, [f a4e4] and a fork. [m Nc6] The queen turns and takes the [m Qxe4+ brillant] [x impact] knight. [s tag e4 1.5 +1_PIECE] So watch out [p """ + RUSSE_C + """] when"""),
"test_albin_v2": ("noirs", "Bishop attacked:|retreat, or check?",
"""[p """ + ALB0 + """] [m h3 gaffe] [z h3g4 1.24 1.2] [f h3g4] Pawn hits your bishop. [s tag g4 1.2 BISHOP_ATTACKED] Run? [h] [f e7h4] No: [m Bh4+ brillant] check! He [m Nxh4] takes the bishop, the queen [m Qxh4+] takes back with check, [f h4g3] he [m g3] blocks the check, and the [f h4g3] queen [m Qxg3#] [x impact] mates. [s tag g3 1.5 CHECKMATE] So when [p """ + ALB0 + """] a"""),
"test_dragon_dame_court_v2": ("blancs", "His queen wandered:|can you trap her?",
"""[p """ + DRAGON_Q + """] [m d5 gaffe] [z b4 1.24 1.2] [f e3c5] His queen wanders far from home. [s tag b4 1.2 QUEEN_OUT] [h] One bishop [m Bc5 brillant] move traps her. [s tag b4 1.5 TRAPPED] She [m Qxc3+] takes a knight, and you take [m bxc3 brillant] [x impact] her. Watch out [p """ + DRAGON_Q + """] when"""),
"test_petrov_court_v2": ("blancs", "Knight attacked:|run, or block?",
"""[p """ + PRB + """] [m Nf6 gaffe] [z e4f6 1.24 1.2] [f e5c6] He runs, and the trap springs. [s tag e8 1.2 TRAP] [h] [m Nc6+ brillant] [x impact] Discovered check, and it hits the queen. [m Qe7] She runs, [m Nxe7] and she's gone. [s tag e7 1.5 QUEEN_LOST] Beware [p """ + PRB + """] when"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _V15.items()})
QUESTIONS.update({k: v[1] for k, v in _V15.items()})

# 8/12 (Producteur) : file du 8/12 (marketing/concepts.md). Vraies parties Lichess ; python-chess + Stockfish 19 vérifiés cette nuit :
# française 8.Na4?? Bf2+ 9.Kd2 Qe3# ; moderne 7…Ba6?? (+7,6) 8.Bxa6 Nxa6 9.Qa4+ Qd7 10.Qxa6 (+6,9) ;
# italienne 10.Na4?? (−6,5) Nxf3+ 11.Qxf3 Bxe3 12.Qxe3 b5 13.Nc3 bxc4 (−6,0) ; grec 11…Nf6?? 12.Bxh7+ Nxh7 13.Qxf7+ Kh8 14.Ng6#.
# Règles du 7/12 : gaffe 1er coup, aucun CTA parlé, aucune case dite, boucle ouverte, flèches ~0,6 s avant le coup.
F8A = "fen:rnb1k2r/pp1n1ppp/1q2p3/2bpP3/5P2/2N5/PPP1N1PP/R1BQKB1R_w_KQkq_-_2_8"
M8A = "fen:rnbqk2r/p1p1npbp/1p2p1p1/3p4/3P1P2/2PBPN2/PP4PP/RNBQ1RK1_b_kq_-_0_7"
I8A = "fen:r1bq1rk1/1pp2pp1/p2p1n1p/2b1p3/2BnP3/2NPBN1P/PPP2PP1/R2QR1K1_w_-_-_2_10"
G8A = "fen:r1bqr1k1/pppn1ppp/3b4/3pN2Q/3P1P2/2PB4/P1P3PP/R1B2RK1_b_-_-_2_11"
_P8 = {
"francaise_f2_mat_1": ("noirs", "Two pieces attacked:|run, or strike?",
"""[p """ + F8A + """] [m Na4 gaffe] [z c4d4 1.24 1.2] Two of yours are attacked. [f !a4b6 !a4c5] Run, or strike back? [h] Strike: [f c5f2] [m Bf2+ brillant] [x impact] check! His king has [m Kd2] only one square to go. [s tag d2 1.2 ONE_SQUARE] And your [f b6e3] queen slides right [m Qe3# mat] [x impact] next to him: mate. [s tag e3 1.5 CHECKMATE] Remember this trick [p """ + F8A + """] whenever"""),
"moderne_badge_a6_1": ("blancs", "He just blundered:|take, or avoid?",
"""[p """ + M8A + """] [m Ba6 gaffe] [z b5c5 1.24 1.2] He just [s tag a6 1.4 BLUNDER_−7.5] blundered. [f d3a6] Take, or avoid? [h] Take [m Bxa6 bon] it! His knight [m Nxa6] takes back, [s tag a6 1.2 LOOSE_KNIGHT] all alone on the edge. Now your [f d1a4] queen gives [m Qa4+ brillant] [x impact] check, [f a4e8 a4a6] and sees that knight too. [s tag a4 1.2 FORK] He [m Qd7] blocks the check, [f a4a6] you grab the [m Qxa6] [x impact] knight: [s tag a6 1.5 +1_PIECE] a whole piece. So check every trade, [p """ + M8A + """] because"""),
"italienne_fourchette_b5_1": ("noirs", "Bishop attacked:|retreat, or trade?",
"""[p """ + I8A + """] [m Na4 gaffe] [z b5c5 1.24 1.2] He attacks your bishop. [f !a4c5] Retreat? [h] No, [f d4f3] trade! [m Nxf3+ brillant] [x impact] Knight takes, with check. He [m Qxf3] takes back. Bishop [m Bxe3] takes, queen [m Qxe3] takes. Now [f b7b5] push the little [m b5 brillant] [x impact] pawn: [f b5a4 b5c4] two pieces [s tag b5 1.2 FORK] forked. He can only [m Nc3] save one, [f b5c4] and you take [m bxc4] [x impact] the other. [s tag c4 1.5 BISHOP_WON] So watch out [p """ + I8A + """] when"""),
"grec_mat_g6_1": ("blancs", "Queen attacked:|retreat, or sacrifice?",
"""[p """ + G8A + """] [m Nf6 gaffe] [z f6h5 1.24 1.2] His knight attacks your queen. [f !f6h5] Retreat? [h] No! [f d3h7] Give the [m Bxh7+ brillant] [x impact] bishop, with check. His knight [m Nxh7] leaves its post to grab it. Now the [f h5f7] queen storms [m Qxf7+] in, check! He hides [m Kh8] in the corner, [s tag h8 1.2 TRAPPED] [f e5g6] and your knight [m Ng6# mat] [x impact] finishes: mate. [s tag g6 1.5 CHECKMATE] So never relax [p """ + G8A + """] when"""),
"francaise_f2_mat_1_fr": ("noirs", "Deux pièces attaquées :|fuir, ou frapper ?",
"""[p """ + F8A + """] [m Na4 gaffe] [z c4d4 1.24 1.2] Deux de tes pièces sont attaquées. [f !a4b6 !a4c5] Fuir ? [h] Non : [f c5f2] [m Bf2+ brillant] [x impact] échec ! Son roi n'a [m Kd2] qu'une seule case. [s tag d2 1.2 UNE_SEULE_CASE] Et ta [f b6e3] dame se colle [m Qe3# mat] [x impact] à lui : échec et mat. [s tag e3 1.5 ÉCHEC_ET_MAT] Alors méfie-toi [p """ + F8A + """] quand"""),
"moderne_badge_a6_1_fr": ("blancs", "Il vient de gaffer :|tu prends, ou tu évites ?",
"""[p """ + M8A + """] [m Ba6 gaffe] [z b5c5 1.24 1.2] Il vient [s tag a6 1.4 GAFFE_−7,5] de gaffer. [f d3a6] Tu prends, ou tu évites ? [h] Prends [m Bxa6 bon] ! Son cavalier [m Nxa6] reprend, [s tag a6 1.2 CAVALIER_SEUL] tout seul au bord. Ta [f d1a4] dame fait [m Qa4+ brillant] [x impact] échec, [f a4e8 a4a6] et vise aussi ce cavalier. [s tag a4 1.2 FOURCHETTE] Il [m Qd7] pare l'échec, [f a4a6] tu prends le [m Qxa6] [x impact] cavalier. [s tag a6 1.5 +1_PIÈCE] Vérifie chaque échange, [p """ + M8A + """] car"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P8.items()})
QUESTIONS.update({k: v[1] for k, v in _P8.items()})

# 9/12 (Producteur) : file du Scénariste du 8/12 (vraies gaffes Lichess, vérifiées python-chess + Stockfish 19)
I9A = "fen:rnb1kr2/pppp1pQp/4p2B/4P3/1b1Pn2q/P7/1PP2PPP/R3KBNR_w_KQq_-_1_9"
N9A = "fen:r1bqk2r/1p1n1pp1/p2Q1n2/4P1p1/4P3/2N5/PPP3PP/R3KB1R_b_KQkq_-_0_11"
E9A = "fen:r1b1kbnr/ppBp1ppp/8/8/8/2N2P2/PqP1PP1P/R2QKB1R_w_KQkq_-_0_8"
D9A = "fen:r1b1k2r/pppp1ppp/6q1/2bBP3/4nP2/8/PPP3PP/RNBQ1RK1_w_kq_-_1_10"
_P9 = {
"indienne_mat_f1_1": ("noirs", "Take the bishop,|or the pawn?",
"""[p """ + I9A + """] [m axb4 gaffe] [z e4 1.24 1.2] He takes your bishop. [f !h4h6 !g7h6] Grab his? [h] No! [f h4f2] Take the [m Qxf2+ brillant] [x impact] pawn, with check! His king has [m Kd1] just one square. [s tag d1 1.2 ONE_SQUARE] Now your [f f2f1] queen slides over, [m Qxf1# mat] [x impact] takes the last guard: mate. [s tag f1 1.5 CHECKMATE] So don't panic [p """ + I9A + """] when"""),
"najdorf_badge_d5_1": ("blancs", "He just blundered:|push, or jump?",
"""[p """ + N9A + """] [m Nh5 gaffe] [z f6 1.24 1.2] He just [s tag h5 1.4 BLUNDER_−4.4] blundered. [f !e5e6] Push, [f c3d5] or jump? [h] Jump! [m Nd5 brillant] [x impact] Right into the middle. He [m Nf4] attacks it. Ignore [f d5c7] him: [m Nc7+ brillant] [x impact] check! [f c7e8 c7a8] King and rook, forked. [s tag c7 1.2 FORK] Only his queen [m Qxc7] can take, [f d6c7] and your queen [m Qxc7] [x impact] takes her. [s tag c7 1.5 QUEEN_WON] Now look twice, [p """ + N9A + """] because"""),
"englund_tour_a1_1": ("noirs", "Rook in the corner:|grab it, or check first?",
"""[p """ + E9A + """] [m Nd5 gaffe] [z c3d3 1.24 1.2] His knight leaves home. [f !b2a1 !d1a1] Grab the rook? [h] Not yet! [f f8b4] First, a [m Bb4+ brillant] [x impact] bishop check. His knight [m Nxb4] takes it. Now your [f b2c3] queen [m Qc3+] checks, [f c3e1 c3a1] and stares at the corner. [s tag c3 1.2 FORK] Only his queen [m Qd2] can block. [f c3a1] Now grab that [m Qxa1+] [x impact] rook, with check! [s tag a1 1.5 ROOK_WON] So don't rush [p """ + E9A + """] when"""),
"deux_cavaliers_mat_h5_1": ("noirs", "Knight check:|fork the queen, or sacrifice?",
"""[p """ + D9A + """] [m Kh1 gaffe] [z f4g4 1.24 1.2] His king hides in the corner. [f !e4f2 !f1f2] Fork? [h] No! [f e4g3] Give your knight [m Ng3+ brillant] [x impact] away, with check! His pawn [m hxg3] must take. [s tag g3 1.2 FORCED] [f g6h6] The side file opens: [m Qh6+] check! Only his queen [m Qh5] can block. [f h6h5] Take her: [m Qxh5# mat] [x impact] checkmate. [s tag h5 1.5 CHECKMATE] So never feel safe [p """ + D9A + """] just because"""),
"indienne_mat_f1_1_fr": ("noirs", "Tu prends le fou,|ou le pion ?",
"""[p """ + I9A + """] [m axb4 gaffe] [z e4 1.24 1.2] Il prend ton fou. [f !h4h6 !g7h6] Le sien ? [h] Non ! [f h4f2] Le [m Qxf2+ brillant] [x impact] pion, échec ! Son roi n'a [m Kd1] qu'une case. [s tag d1 1.2 UNE_SEULE_CASE] Ta [f f2f1] dame glisse, [m Qxf1# mat] [x impact] et c'est mat. [s tag f1 1.5 ÉCHEC_ET_MAT] Pas de panique [p """ + I9A + """] quand"""),
"najdorf_badge_d5_1_fr": ("blancs", "Il vient de gaffer :|tu pousses, ou tu sautes ?",
"""[p """ + N9A + """] [m Nh5 gaffe] [z f6 1.24 1.2] Il vient [s tag h5 1.4 GAFFE_−4,4] de gaffer. [f !e5e6] Pousser, [f c3d5] ou sauter ? [h] Saute ! [m Nd5 brillant] [x impact] Plein centre. Il [m Nf4] l'attaque. Ignore-le : [f d5c7] [m Nc7+ brillant] [x impact] échec ! [f c7e8 c7a8] Roi et tour en fourchette. [s tag c7 1.2 FOURCHETTE] Seule sa dame [m Qxc7] peut prendre, [f d6c7] et la tienne [m Qxc7] [x impact] la croque. [s tag c7 1.5 DAME_GAGNÉE] Regarde deux fois, [p """ + N9A + """] car"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P9.items()})
QUESTIONS.update({k: v[1] for k, v in _P9.items()})

# 10/12 (Producteur) : file du Scénariste du 9/12 (pièges connus From, Magnus Smith, Éléphant, Fajarowicz ; vérifiés python-chess + Stockfish 17.1)
F10 = "fen:rnbqk1nr/ppp2ppp/3b4/8/8/8/PPPPP1PP/RNBQKBNR_w_KQkq_-_0_4"
M10 = "fen:r1bqkb1r/p3pp1p/2pp1np1/4P3/2B5/2N5/PPP2PPP/R1BQK2R_b_KQkq_-_0_8"
L10 = "fen:r1bqkb1r/pppn1ppp/5n2/3p2B1/3P4/2N5/PP2PPPP/R2QKBNR_w_KQkq_-_0_6"
J10 = "fen:rnbqk2r/ppp2ppp/3b4/8/2P1n3/P7/1P2PPPP/RNBQKBNR_w_KQkq_-_0_6"
_P10 = {
"gambit_from_mat_g3_1": ("noirs", "He develops a knight:|develop too, or check?",
"""[p """ + F10 + """] [m Nc3 gaffe] [z e3 1.24 1.2] He develops a knight. [f !g8f6] Develop too? [h] No! [f d8h4] Queen [m Qh4+] check! He has one move: [m g3] that pawn. [s tag g3 1.2 FORCED] [f h4g3] Now give her [m Qxg3+ brillant] [x impact] away! His pawn [m hxg3] must take. [f d6g3] And your bishop [m Bxg3# mat] [x impact] mates him, all alone. [s tag g3 1.5 CHECKMATE] So wake up [p """ + F10 + """] when"""),
"magnus_smith_fou_f7_1": ("blancs", "He takes your pawn:|recapture, or sacrifice?",
"""[p """ + M10 + """] [m dxe5 gaffe] [z e6 1.24 1.2] He takes your pawn. [f !d1d8] Take back? [h] No! [f c4f7] Your bishop [m Bxf7+ brillant] [x impact] smashes in next to his king. [z f7 1.18 1.0] Check! Only the king [m Kxf7] can grab it. [s tag f7 1.2 FORCED] And look: [f d1d8] his queen is all alone. Take [m Qxd8] [x impact] her! [s tag d8 1.5 QUEEN_WON] So smile [p """ + M10 + """] when"""),
"elephant_fou_b4_1": ("noirs", "Knight pinned:|stay, or take?",
"""[p """ + L10 + """] [m Nxd5 gaffe] [z e5 1.24 1.2] He grabs a pawn. [f !g5d8] Your knight's pinned. [s tag f6 1.0 PINNED] [f f6d5] Take? [h] Yes! [m Nxd5 brillant] [x impact] Give him your queen. He [m Bxd8] takes her. [f f8b4] Now your bishop [m Bb4+] checks! Only his queen [m Qd2] can block. [s tag d2 1.0 FORCED] Eat [m Bxd2+] her. His king [m Kxd2] takes back. [f e8d8] And yours grabs [m Kxd8] [x impact] that bishop. [s tag d8 1.5 PIECE_UP] So never trust a pin [p """ + L10 + """] when"""),
"fajarowicz_dame_d1_1": ("noirs", "Pawn pushed:|develop, or sacrifice?",
"""[p """ + J10 + """] [m g3 gaffe] [z f3 1.24 1.2] He pushes one pawn. [f !b8c6] Develop? [h] No! [f e4f2] Throw your knight [m Nxf2 brillant] [x impact] in, right by his king. He [m Kxf2] takes it. [f d6g3] Now your bishop dives [m Bxg3+ brillant] [x impact] in too: check! [f !d8d1] Two pieces gone? His king [m Kxg3] grabs that one. And your queen [m Qxd1] [x impact] takes his queen! [s tag d1 1.5 QUEEN_WON] So watch out [p """ + J10 + """] when"""),
"gambit_from_mat_g3_1_fr": ("noirs", "Il sort un cavalier :|tu développes, ou échec ?",
"""[p """ + F10 + """] [m Nc3 gaffe] [z e3 1.24 1.2] Il sort un cavalier. [f !g8f6] Toi aussi ? [h] [f d8h4] Non ! [m Qh4+] Échec avec la dame ! [s tag e1 1.0 ÉCHEC] Il n'a qu'un coup : [m g3] ce pion. [s tag g3 1.2 FORCÉ] [f h4g3] Donne-la, [m Qxg3+ brillant] [x impact] cadeau ! Son pion [m hxg3] doit prendre. [f d6g3] Et ton fou [m Bxg3# mat] [x impact] le mate, tout seul. [s tag g3 1.5 ÉCHEC_ET_MAT] Alors réveille-toi [p """ + F10 + """] quand"""),
"fajarowicz_dame_d1_1_fr": ("noirs", "Il pousse un pion :|tu développes, ou tu sacrifies ?",
"""[p """ + J10 + """] [m g3 gaffe] [z f3 1.24 1.2] Il pousse un seul pion. [f !b8c6] Tu développes ? [f e4f2] [h] Non ! [m Nxf2 brillant] [x impact] Jette ton cavalier près de son roi. Il le [m Kxf2] croque. [f d6g3] Ton fou plonge [m Bxg3+ brillant] [x impact] aussi : échec ! [f !d8d1] Deux pièces données ? [z g3 1.18 1.0] Son roi [m Kxg3] le prend. Et ta dame prend [m Qxd1] [x impact] la sienne ! [s tag d1 1.5 DAME_GAGNÉE] Alors méfie-toi [p """ + J10 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P10.items()})
QUESTIONS.update({k: v[1] for k, v in _P10.items()})

# 11/12 (Producteur) : file du Scénariste du 10/12 (Busch-Gass, Londres, Caro-Kann, Evans ; vraies parties Lichess, vérifiés python-chess + Stockfish 17.1)
A11 = "fen:rnbq1rk1/pp3ppp/2p5/3NN3/2B1n3/8/PPPP2PP/R1BQ2KR_w_-_-_0_9"
B11 = "fen:r1bqr1k1/pppnppbp/3p1np1/8/2BP1B2/2P1PN2/PP1N1PPP/R2Q1RK1_b_-_-_2_8"
C11 = "fen:r2qkb1r/pp3ppp/2n1pn2/3p3b/8/2NP1N1P/PPP1BPP1/R1BQ1RK1_w_kq_-_0_9"
D11 = "fen:r1b1k1nr/ppp1qppp/1b6/4p3/2B1P3/BQP5/P4PPP/RN1R2K1_b_kq_-_3_12"
_P11 = {
"site_busch_mat_f2_1": ("noirs", "His knight runs away:|chase it, or check?",
"""[p """ + A11 + """] [m Nf4 gaffe] [z e6 1.24 1.2] His knight runs away. [f !g7g5] Chase it? [f d8d4] [h] No! [m Qd4+] Check! He just opened the road. [m Kf1] One square left. [s tag f1 1.0 FORCED] [f d4f2] Your queen slides in: [m Qf2# mat] [x impact] mate. [s tag f2 1.5 CHECKMATE] BlunderCheck spots these. So don't relax [p """ + A11 + """] when"""),
"londres_dame_piegee_d8_1": ("blancs", "A quiet pawn move:|wait, or sacrifice?",
"""[p """ + B11 + """] [m a6 gaffe] [z d6 1.24 1.2] He nudges a tiny pawn. [f !h2h3] Wait? [f c4f7] [h] No! [m Bxf7+ brillant] [x impact] Your bishop smashes in beside his king. He [m Kxf7] takes it. [f f3g5] Now your knight [m Ng5+] jumps in: check! He [m Kg8] steps back. [f g5e6] The knight [m Ne6] lands next to his queen. [s tag d8 1.2 TRAPPED] She can't move! He [m Nf8] can only watch. [f e6d8] Take [m Nxd8] [x impact] her. [s tag d8 1.5 QUEEN_WON] So stay sharp [p """ + B11 + """] when"""),
"caro_fourchette_pion_d4_1": ("noirs", "He develops a bishop:|develop too, or take his knight?",
"""[p """ + C11 + """] [m Be3 gaffe] [z e4 1.24 1.2] He develops a bishop. [f !f8d6] Develop too? [f h5f3] [h] No! [m Bxf3] Take his knight first. His bishop [m Bxf3] takes back. [f d5d4] Now push [m d4] one pawn. [f !d4e3] [f !d4c3] [s tag d4 1.2 FORK] Two pieces attacked! He saves one: [m Bd2] his bishop. And your little pawn [m dxc3] [x impact] eats the knight. [s tag c3 1.5 PIECE_WON] So look twice [p """ + C11 + """] when"""),
"evans_double_sacrifice_d8_1": ("blancs", "His queen steps out:|develop, or sacrifice?",
"""[p """ + D11 + """] [m Qf6 gaffe] [z e6 1.24 1.2] His queen steps out. [f !c1g5] Develop? [f c4f7] [h] No! [m Bxf7+ brillant] [x impact] Your bishop crashes in: check! His queen [m Qxf7] must take. [s tag f7 1.0 FORCED] [f d1d8] Now your rook [m Rd8+ brillant] [x impact] flies in: check! Two pieces gone? [s tag e8 1.0 FORCED] His king [m Kxd8] grabs it. [f b3f7] And your queen [m Qxf7] [x impact] takes his queen! [s tag f7 1.5 QUEEN_WON] So pounce [p """ + D11 + """] when"""),
"londres_dame_piegee_d8_1_fr": ("blancs", "Un petit coup de pion :|tu attends, ou tu sacrifies ?",
"""[p """ + B11 + """] [m a6 gaffe] [z d6 1.24 1.2] Il pousse un pion. [f !h2h3] Tu attends ? [f c4f7] [h] Non ! [m Bxf7+ brillant] [x impact] Ton fou fonce sur son roi. Il le [m Kxf7] prend. [f f3g5] Ton cavalier [m Ng5+] bondit : échec ! Il [m Kg8] recule. [f g5e6] Le cavalier [m Ne6] se colle à sa dame. [s tag d8 1.2 PIÉGÉE] Plus une case ! Il [m Nf8] regarde. [f e6d8] Tu la [m Nxd8] [x impact] prends. [s tag d8 1.5 DAME_GAGNÉE] Alors reste aux aguets [p """ + B11 + """] quand"""),
"busch_mat_f2_1_fr": ("noirs", "Son cavalier s'enfuit :|tu le chasses, ou échec ?",
"""[p """ + A11 + """] [m Nf4 gaffe] [z e6 1.24 1.2] Son cavalier s'enfuit. [f !g7g5] Tu le chasses ? [f d8d4] [h] Non ! [m Qd4+] Échec ! La route est ouverte. [m Kf1] Une seule case. [s tag f1 1.0 FORCÉ] Ta dame [f d4f2] se colle à lui : [m Qf2# mat] [x impact] échec et mat. [s tag f2 1.5 ÉCHEC_ET_MAT] Alors reste concentré [p """ + A11 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P11.items()})
QUESTIONS.update({k: v[1] for k, v in _P11.items()})

# 12/12 (Producteur) : file du Scénariste du 11/12 (Petrov, Stafford, Halosar ; E3 Mafia remplacé par Tennison EN : « Nf3 attaque la dame » faux et Qxf3+ perdait la dame) ; vérifiés python-chess + Stockfish 17.1
P12 = "fen:rnbq1b1r/ppp1k1pp/8/3B3Q/4n3/8/PPPP1PPP/RNB1K2R_b_KQ_-_0_10"
S12 = "fen:r1bqk2r/ppp2ppp/2p2n2/2b5/4P3/3P4/PPP2PPP/RNBQKB1R_w_KQkq_-_1_6"
T12 = "fen:rnbqkb1r/ppp1pppp/5n2/6N1/8/3B4/PPP2PPP/RNBQK2R_b_KQkq_-_0_5"
H12 = "fen:rnb1kb1r/ppp1pppp/5n2/8/1q6/2N1BQ2/PPP3PP/2KR1BNR_b_kq_-_3_7"
_P12 = {
"petrov_fourchette_e5_1": ("blancs", "Queen and bishop forked:|run, or check?",
"""[p """ + P12 + """] [m Nf6 gaffe] [z f6 1.24 1.2] His knight forks [f !f6h5 !f6d5] your queen and your bishop. Run with the queen? [h] [f h5e5] No! [m Qe5+ brillant] [x impact] Check, right in the middle! He [m Be6] blocks with his bishop. [f e5e6] You just take it: [m Qxe6# mat] [x impact] checkmate! [s tag e6 1.5 CHECKMATE] So stay calm [p """ + P12 + """] when"""),
"stafford_dame_e4_1": ("noirs", "Knight pinned:|save your queen, or grab a pawn?",
"""[p """ + S12 + """] [m Bg5 gaffe] [z f6 1.24 1.2] His bishop pins [f !g5d8] your knight. [s tag f6 1.0 PINNED] Save your queen? [h] No! [f f6e4] Take a [m Nxe4 brillant] [x impact] pawn! He grabs [m Bxd8] your queen. Greedy! [f c5f2] Your bishop takes, [m Bxf2+] with check. His king [m Ke2] steps up. [f c8g4] Your other bishop: [m Bg4# mat] [x impact] checkmate! [s tag g4 1.5 CHECKMATE] So never panic [p """ + S12 + """] when"""),
"tennison_dame_d8_1": ("blancs", "Knight kicked:|retreat, or sacrifice?",
"""[p """ + T12 + """] [m h6 gaffe] [z f6 1.24 1.2] He kicks [f !h6g5] your knight. Retreat? [h] No! [f g5f7] Crash [m Nxf7 brillant] [x impact] in, next to his king. He [m Kxf7] grabs it. [f d3g6] Now your bishop [m Bg6+ brillant] [x impact] checks, [f d1d8] and uncovers your queen! His king [m Kxg6] takes. Take [m Qxd8] [x impact] his queen! [s tag d8 1.5 QUEEN_WON] So never rush [p """ + T12 + """] when"""),
"halosar_cavalier_c7_1": ("blancs", "His bishop attacks your queen:|run, or jump?",
"""[p """ + H12 + """] [m Bg4 gaffe] [z e4 1.24 1.2] His bishop attacks [f !g4f3] your queen. Run? [h] No! [f c3b5] Your knight [m Nb5 brillant] [x impact] jumps to the side. [f !b5c7] Mate is coming! [s tag c7 1.2 MATE_THREAT] He takes [m Bxf3] your queen anyway. Greedy! [f b5c7] Knight takes: [m Nxc7# mat] [x impact] checkmate! [s tag c7 1.5 CHECKMATE] So never worry [p """ + H12 + """] when"""),
"grec_mat_g6_1_fr": ("blancs", "Dame attaquée :|tu recules, ou tu sacrifies ?",
"""[p """ + G8A + """] [m Nf6 gaffe] [z f6h5 1.24 1.2] Son cavalier attaque ta dame. [f !f6h5] Tu recules ? [h] [f d3h7] Non ! [m Bxh7+ brillant] [x impact] Ton fou se sacrifie : [s tag h7 1.2 CADEAU] échec ! Son cavalier [m Nxh7] le prend. [f h5f7] Ta dame [m Qxf7+] fonce : échec ! Il file [m Kh8] dans le coin, [s tag h8 1.2 PIÉGÉ] [f e5g6] et ton cavalier [m Ng6# mat] [x impact] mate. [s tag g6 1.5 ÉCHEC_ET_MAT] Alors ne te relâche jamais [p """ + G8A + """] quand"""),
"deux_cavaliers_mat_h5_1_fr": ("noirs", "Échec du cavalier :|tu fourches la dame, ou tu sacrifies ?",
"""[p """ + D9A + """] [m Kh1 gaffe] [z f4g4 1.24 1.2] Son roi se cache dans le coin. [f !e4f2 !f1f2] Fourchette ? [h] [f e4g3] Non ! [m Ng3+ brillant] [x impact] Ton cavalier se sacrifie : [s tag g3 1.2 CADEAU] échec ! Son pion [m hxg3] prend. [s tag g3 1.2 FORCÉ] [f g6h6] La colonne s'ouvre : [m Qh6+] échec ! Seule sa dame [m Qh5] bloque. [f h6h5] Prends-la : [m Qxh5# mat] [x impact] mat. [s tag h5 1.5 ÉCHEC_ET_MAT] Alors méfie-toi [p """ + D9A + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P12.items()})
QUESTIONS.update({k: v[1] for k, v in _P12.items()})

# 13/12 (Producteur) : file du Scénariste du 12/12 (réserve n° 48, 56, 47, 53 ; FR jumeaux Magnus Smith et Éléphant) ; vérifiés python-chess + Stockfish 17.1
A13 = "fen:r1b1kb1r/pp3ppp/4pn2/3q4/3N4/3B4/PP3PPP/RNBQ1RK1_b_kq_-_0_9"
C13 = "fen:rnbq1rk1/pp3ppp/4pn2/2bP4/8/6P1/PP2PPBP/RNBQK1NR_w_KQ_-_1_7"
K13 = "fen:rnbqkbnr/1p2pppp/8/p2p4/8/1B6/PPPP1PPP/RNBQK1NR_w_KQkq_-_0_5"
D13 = "fen:r1b2rk1/p1p3pp/2pb4/3p1p2/3Pn2q/3B4/PPPN1PPP/R1BQR1K1_w_-_-_2_11"
_P13 = {
"site_dame_decouverte_d4_1": ("blancs", "His queen grabs your knight:|develop, or check?",
"""[p """ + A13 + """] [m Qxd4 gaffe] [z d5 1.24 1.2] His queen grabs your knight. Gone for free? [f d3b5] [h] No! [m Bb5+] [x impact] Check with your bishop! He [m Bd7] blocks. [f d1d4] [s tag d4 1.0 DISCOVERED] But look behind it: your queen! Take [m Qxd4] [x impact] hers! [s tag d4 1.5 QUEEN_WON] BlunderCheck spots these. So don't panic [p """ + A13 + """] when"""),
"catalane_fou_f2_1": ("noirs", "He takes your pawn:|take back, or sacrifice?",
"""[p """ + C13 + """] [m dxe6 gaffe] [z e4 1.24 1.2] He takes your pawn. [f !f7e6] Take back? [f c5f2] [h] No! [m Bxf2+ brillant] [x impact] Check, right by his king! [s tag f2 1.0 SACRIFICE] His king [m Kxf2] grabs it. [f d8d1] And now his queen is all alone. Take [m Qxd1] [x impact] her! [s tag d1 1.5 QUEEN_WON] Queen for a bishop! So stay sharp [p """ + C13 + """] when"""),
"carokann_fou_enferme_a4_1": ("noirs", "His bishop looks safe:|develop, or push?",
"""[p """ + K13 + """] [m d3 gaffe] [z c4 1.24 1.2] His bishop looks safe. [f !g8f6] Develop? [f a5a4] [h] No! [m a4] [x impact] Push your side pawn. [f !a4b3 !d5c4] Now it has nowhere to run. [s tag b3 1.2 TRAPPED] He grabs [m Bxa4+] the pawn, with check! [f a8a4] Your rook [m Rxa4] [x impact] takes him. [s tag a4 1.5 PIECE_WON] A whole bishop! So think twice [p """ + K13 + """] when"""),
"deux_cavaliers_mat_g3_1": ("noirs", "Queen attacked:|run, or sacrifice?",
"""[p """ + D13 + """] [m Nf3 gaffe] [z g3 1.24 1.2] His knight attacks [f !f3h4] your queen. Run? [f d6h2] [h] No! [m Bxh2+ brillant] [x impact] Your bishop crashes in: check! His knight [m Nxh2] takes it. [f h4f2] Now your queen strikes: [m Qxf2+ brillant] [x impact] check! He has one [m Kh1] square left. [s tag h1 1.0 ONE_SQUARE] [f e4g3] Your knight finishes: [m Ng3# mat] [x impact] checkmate! [s tag g3 1.5 CHECKMATE] So never panic [p """ + D13 + """] when"""),
"magnus_smith_fou_f7_1_fr": ("blancs", "Il prend ton pion :|tu reprends, ou tu sacrifies ?",
"""[p """ + M10 + """] [m dxe5 gaffe] [z e6 1.24 1.2] Il prend ton pion. [f !d1d8] Tu reprends ? [h] Non ! [f c4f7] Ton [m Bxf7+ brillant] [x impact] fou fonce : échec ! [z f7 1.18 1.0] Seul le roi [m Kxf7] le prend. [s tag f7 1.2 FORCÉ] Et regarde : [f d1d8] sa dame est toute seule. Tu la [m Qxd8] [x impact] prends ! [s tag d8 1.5 DAME_GAGNÉE] Alors garde l'œil ouvert [p """ + M10 + """] quand"""),
"elephant_fou_b4_1_fr": ("noirs", "Cavalier cloué :|tu restes, ou tu prends ?",
"""[p """ + L10 + """] [m Nxd5 gaffe] [z e5 1.24 1.2] Il croque un pion. [f !g5d8] Cloué ? [s tag f6 1.0 CLOUÉ] [f f6d5] [h] Prends quand même ! [m Nxd5 brillant] [x impact] Donne-lui ta dame. Il la [m Bxd8] prend. [f f8b4] Ton fou [m Bb4+] donne échec ! Seule sa dame [m Qd2] peut bloquer. [s tag d2 1.0 FORCÉ] Tu la [m Bxd2+] manges. Son roi [m Kxd2] reprend. [f e8d8] Le tien [m Kxd8] [x impact] aussi ! [s tag d8 1.5 PIÈCE_GAGNÉE] Alors méfie-toi du clouage [p """ + L10 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P13.items()})
QUESTIONS.update({k: v[1] for k, v in _P13.items()})

# 14/12 (Producteur) : file du Scénariste du 13/12 (Philidor, Alapin réserve n° 52, Gambit dame, Stafford dxe4 ; FR jumeaux Halosar et Petrov) ; vérifiés python-chess + Stockfish 16
PH14 = "fen:r1bqkb1r/pppn1ppp/3p1n2/4P3/2B1P3/5N2/PPP2PPP/RNBQK2R_b_KQkq_-_0_5"
AL14 = "fen:r2qkb1r/pp2pppp/1n1p4/3Pn3/B5b1/5N2/PP3PPP/RNBQK2R_b_KQkq_-_1_10"
GD14 = "fen:rnbqkbnr/p3pppp/2p5/1P6/2pP4/4P3/1P3PPP/RNBQKBNR_b_KQkq_-_0_5"
SF14 = "fen:r1bqk2r/ppp2ppp/2p5/2b1P3/4n3/3P4/PPP2PPP/RNBQKB1R_w_KQkq_-_1_7"
_P14 = {
"philidor_mat_f7_1": ("blancs", "He grabs your pawn:|chase his knight, or aim at his king?",
"""[p """ + PH14 + """] [m Nxe4 gaffe] [z e6 1.24 1.2] He grabs your pawn. [f !d1e2] Chase the knight away? [h] [f d1d5] No! Your queen [m Qd5 brillant] [x impact] steps up, right in the middle. [f !d5f7 !d5e4] [z e6 1.18 1.0] [s tag f7 1.2 TWO_THREATS] Two threats at once! He brings [m Ndc5] a knight back to help. [f d5f7] Too late: [m Qxf7# mat] [x impact] checkmate! [s tag f7 1.5 CHECKMATE] So look twice [p """ + PH14 + """] when"""),
"alapin_clouage_d7_1": ("blancs", "Knight pinned:|protect your queen, or jump?",
"""[p """ + AL14 + """] [m Nbd7 gaffe] [z d4d5 1.24 1.2] Your knight is pinned. [f !g4d1] [s tag f3 1.0 PINNED] Stay put? [h] [f f3e5] No! Jump [m Nxe5 brillant] [x impact] into the middle. He takes [m Bxd1] your queen. Greedy! [f a4d7] Your bishop strikes: [m Bxd7+] check! Only his queen [m Qxd7] can take it. [s tag d7 1.0 FORCED] [f e5d7] Your knight [m Nxd7] [x impact] takes her. His king [m Kxd7] takes back. [f e1d1] And your king [m Kxd1] [x impact] grabs that bishop. [s tag d1 1.5 +1_PIECE] A piece up! So never fear a pin [p """ + AL14 + """] when"""),
"gambit_dame_coin_f3_1": ("blancs", "He grabs back a pawn:|recapture, or aim at the corner?",
"""[p """ + GD14 + """] [m cxb5 gaffe] [z d5 1.24 1.2] He grabs your pawn back. [f !f1c4] Recapture too? [h] [f d1f3] No! Your queen [m Qf3 brillant] [x impact] jumps out. [f !f3a8] His corner rook is hit! [s tag a8 1.0 HANGING] He blocks [m Nc6] with his knight. [f f3c6] Take it, [m Qxc6+] [x impact] with check! His bishop [m Bd7] covers. [f c6a6] Your queen [m Qa6] slips away. [s tag a6 1.5 +1_PIECE] You won a whole knight! So think twice [p """ + GD14 + """] when"""),
"stafford_dame_d1_1": ("noirs", "He takes your knight:|trade queens, or sacrifice?",
"""[p """ + SF14 + """] [m dxe4 gaffe] [z e4 1.24 1.2] He takes your knight. [f !d8d1] Trade queens? [h] [f c5f2] No! Your bishop [m Bxf2+ brillant] [x impact] crashes in: check! His king [m Ke2] steps aside. [f c8g4] Your other bishop: [m Bg4+] check again! Now he must take [m Kxf2] the first one. [s tag f2 1.0 FORCED] [f d8d1] His queen is all alone. Take [m Qxd1] [x impact] her! [s tag d1 1.5 QUEEN_WON] So don't rush [p """ + SF14 + """] when"""),
"halosar_cavalier_c7_1_fr": ("blancs", "Son fou attaque ta dame :|tu fuis, ou tu sautes ?",
"""[p """ + H12 + """] [m Bg4 gaffe] [z e4 1.24 1.2] Son fou attaque [f !g4f3] ta dame. Tu fuis ? [h] Non ! [f c3b5] Ton cavalier [m Nb5 brillant] [x impact] saute sur le côté. [f !b5c7] Mat en vue ! [s tag c7 1.2 MENACE_DE_MAT] Il prend [m Bxf3] quand même ta dame. Gourmand ! [f b5c7] Le cavalier prend : [m Nxc7# mat] [x impact] échec et mat ! [s tag c7 1.5 ÉCHEC_ET_MAT] Alors ne panique jamais [p """ + H12 + """] quand"""),
"petrov_fourchette_e5_1_fr": ("blancs", "Dame et fou en fourchette :|tu fuis, ou échec ?",
"""[p """ + P12 + """] [m Nf6 gaffe] [z f6 1.24 1.2] Son cavalier fourche [f !f6h5 !f6d5] ta dame et ton fou. Tu fuis ? [h] [f h5e5] Non ! [m Qe5+ brillant] [x impact] [z e6 1.18 1.0] Échec en plein centre ! Il [m Be6] bloque avec son fou. [f e5e6] Prends-le : [m Qxe6# mat] [x impact] échec et mat ! [s tag e6 1.5 ÉCHEC_ET_MAT] Alors reste calme [p """ + P12 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P14.items()})
QUESTIONS.update({k: v[1] for k, v in _P14.items()})

# 15/12 (Producteur) : file du Scénariste du 14/12 (Sicilienne deux fous, Philidor intermédiaire, Mortimer, Russe fourchette de pion ; FR jumeaux deux cavaliers g3 et Englund) ; vérifiés python-chess + Stockfish 16
SI15 = "fen:r1b2b1r/pp1nq2p/4QnPk/2p5/2BP4/8/PPP2PP1/RNB1K2R_b_KQ_-_0_12"
PH15 = "fen:r2q1rk1/ppp1bppp/2np1nb1/4p3/2B1P1PN/2NPB2P/PPP2P2/R2Q1RK1_b_-_-_8_10"
MO15 = "fen:r1bqkb1r/ppppnppp/5n2/1B2p3/4P3/3P1N2/PPP2PPP/RNBQK2R_w_KQkq_-_1_5"
RU15 = "fen:r1bq1rk1/1pp2pp1/p2p1n1p/2b1p3/2BnP3/P1NPBN1P/1PP2PP1/R2Q1RK1_w_-_-_1_10"
_P15 = {
"sicilienne_deux_fous_d3_1": ("blancs", "Queen attacked:|trade queens, or ignore it?",
"""[p """ + SI15 + """] [m Kg7] [z e6 1.24 1.2] Your queen is attacked. [f !e7e6] Trade queens? [h] [f c1h6] No! Leave her there. [m Bh6+ brillant] [x impact] Bishop check! [z g6 1.18 1.0] His king has to [m Kxg6] take the pawn. [s tag g6 1.0 FORCED] [f c4d3] Now your other bishop: [m Bd3# mat] [x impact] checkmate! [s tag d3 1.5 CHECKMATE] Queen still hanging! So look twice [p """ + SI15 + """] when"""),
"philidor_intermediaire_e7_1": ("blancs", "His knight takes your pawn:|take back, or grab his bishop?",
"""[p """ + PH15 + """] [m Nxe4 gaffe] [z e4 1.24 1.2] His knight jumps into the center. [f !d3e4] Take it? [h] [f h4g6] No! Grab [m Nxg6 brillant] [x impact] his bishop first. Now he [m Nxc3] hits your queen. [f !c3d1] Save her? [f g6e7] No, [m Nxe7+ brillant] [x impact] check! His other knight [m Nxe7] takes. [f b2c3] Then your pawn [m bxc3] [x impact] takes his knight. [s tag c3 1.5 +1_PIECE] A piece up! So keep calm [p """ + PH15 + """] when"""),
"mortimer_fourchette_e5_1": ("noirs", "He takes your pawn:|attack his knight, or his bishop?",
"""[p """ + MO15 + """] [m Nxe5 gaffe] [z d4 1.24 1.2] He takes your pawn. [f !e7g6] Chase his knight? [h] [f c7c6] No! Poke [m c6 brillant] [x impact] his bishop first. His bishop [m Bc4] backs off. [f d8a5] Now your queen [m Qa5+] steps out: check! [f !a5e1 !a5e5] [s tag a5 1.2 FORK] And she eyes the knight. He [m Nc3] blocks. [f a5e5] Take [m Qxe5] [x impact] it! [s tag e5 1.5 +1_PIECE] A whole knight! So stay sharp [p """ + MO15 + """] when"""),
"russe_fourchette_pion_b5_1": ("noirs", "His knight hits your bishop:|retreat, or strike?",
"""[p """ + RU15 + """] [m Na4 gaffe] [z d4 1.24 1.2] His knight attacks [f !a4c5] your bishop. Retreat? [h] [f d4f3] No! Take [m Nxf3+ brillant] [x impact] a knight, with check! His queen [m Qxf3] takes back. [f c5e3] Trade [m Bxe3] bishops too. His pawn [m fxe3] takes back. [f b7b5] Now push [m b5 brillant] [x impact] your pawn: [f !b5a4 !b5c4] [s tag b5 1.2 FORK] a fork! His bishop [m Bb3] runs. [f b5a4] Grab [m bxa4] [x impact] the knight! [s tag a4 1.5 +1_PIECE] A piece up! So strike first [p """ + RU15 + """] when"""),
"deux_cavaliers_mat_g3_1_fr": ("noirs", "Dame attaquée :|tu fuis, ou tu sacrifies ?",
"""[p """ + D13 + """] [m Nf3 gaffe] [z g3 1.24 1.2] Son cavalier attaque [f !f3h4] ta dame. Tu fuis ? [f d6h2] [h] Non ! [m Bxh2+ brillant] [x impact] Ton fou fonce : échec ! [z h2 1.18 1.0] [m Nxh2] Son cavalier le prend. [f h4f2] Ta dame frappe : [m Qxf2+ brillant] [x impact] échec ! Il n'a plus [m Kh1] qu'une case. [s tag h1 1.0 UNE_CASE] [f e4g3] Ton cavalier termine : [m Ng3# mat] [x impact] échec et mat ! [s tag g3 1.5 ÉCHEC_ET_MAT] Alors ne panique jamais [p """ + D13 + """] quand"""),
"englund_tour_a1_1_fr": ("noirs", "Tour dans le coin :|tu prends, ou échec d'abord ?",
"""[p """ + E9A + """] [m Nd5 gaffe] [z c3d3 1.24 1.2] Son cavalier sort. [f !b2a1 !d1a1] Tu prends la tour ? [h] [f f8b4] Pas encore ! [m Bb4+ brillant] [x impact] Échec du fou ! Son cavalier [m Nxb4] le prend. [f b2c3] Ta dame [m Qc3+] donne échec, [f c3e1 c3a1] et vise le coin. [s tag c3 1.2 FOURCHETTE] Seule sa dame [m Qd2] peut bloquer. [f c3a1] Prends la tour, [m Qxa1+] [x impact] avec échec ! [s tag a1 1.5 TOUR_GAGNÉE] Alors pas si vite [p """ + E9A + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P15.items()})
QUESTIONS.update({k: v[1] for k, v in _P15.items()})

# 16/12 (Producteur) : file du Scénariste du 15/12 (Englund mat, Zukertort dame enfermée, Italienne fourchette de pion, Blackmar dame donnée ; FR jumeaux gambit dame coin et Philidor mat) ; vérifiés python-chess + Stockfish 16
EN16 = "fen:rnb1k1nr/pp1p1ppp/1qp5/2b1P3/8/2N2N2/PPP1PPPP/R1BQKB1R_w_KQkq_-_4_5"
MU16 = "fen:r1bq1rk1/ppp2ppp/2n1pn2/2bp4/8/3P1NP1/PPPNPPBP/R1BQ1RK1_w_-_-_4_7"
IT16 = "fen:r2qk2r/ppp2pp1/2npbn1p/2bNp3/2B1P3/P2P1N1P/1PP2PP1/R1BQK2R_b_KQkq_-_0_8"
BL16 = "fen:r1bqkb1r/ppp1p1pp/2n2n2/1N6/3PpB2/8/PPP3PP/R2QKBNR_b_KQkq_-_1_7"
_P16 = {
"englund_mat_e3_1": ("noirs", "His knight attacks your queen:|run, or strike?",
"""[p """ + EN16 + """] [m Na4 gaffe] [z c3 1.24 1.2] His knight attacks [f !a4b6] your queen. Run away? [h] [f c5f2] No! Your bishop [m Bxf2+ brillant] [x impact] strikes first: check! His king [m Kd2] has one square. [z c3 1.18 1.0] [s tag d2 1.0 FORCED] [f b6e3] Now your queen drops in: [m Qe3# mat] [x impact] mate! [s tag e3 1.5 CHECKMATE] So take a breath [p """ + EN16 + """] when"""),
"mustang_dame_d1_1": ("noirs", "He moves his rook:|push your pawn, or sacrifice?",
"""[p """ + MU16 + """] [m Re1 gaffe] [z e3 1.24 1.2] He moves his rook away. [f !e6e5] Push your pawn? [h] [f c5f2] No! Give [m Bxf2+ brillant] [x impact] your bishop: check! His king [m Kxf2] takes it. [f f6g4] Your knight [m Ng4+] jumps in: check! He steps [m Kg1] back. [f g4e3] Jump again: [m Ne3 brillant] [x impact] [f !e3d1] his queen is stuck! [s tag d1 1.2 TRAPPED] She has [m c4] no square. [f e3d1] Grab [m Nxd1] [x impact] her! [s tag d1 1.5 QUEEN_WON] So look at his king [p """ + MU16 + """] when"""),
"italienne_fourchette_pion_b4_1": ("blancs", "Save your bishop,|or trade first?",
"""[p """ + IT16 + """] [m Na5 gaffe] [z c5 1.24 1.2] His knight attacks [f !a5c4] your bishop. Save it? [h] [f d5f6] No! Take [m Nxf6+ brillant] [x impact] a knight first, with check! His queen [m Qxf6] takes back. [f c4e6] Trade [m Bxe6] bishops. His queen [m Qxe6] takes. [f b2b4] Now one pawn [m b4 brillant] [x impact] hits [f !b4a5 !b4c5] two pieces! [s tag b4 1.2 FORK] His knight [m Nc6] runs. [f b4c5] Grab [m bxc5] [x impact] the bishop! [s tag c5 1.5 +1_PIECE] So trade first [p """ + IT16 + """] when"""),
"blackmar_dame_donnee_d5_1": ("blancs", "Retreat your bishop,|or give your queen?",
"""[p """ + BL16 + """] [m Nd5 gaffe] [z e5 1.24 1.2] Your bishop is under [f !d5f4] attack. Retreat? [h] [f d1h5] No! Check [m Qh5+] [x impact] with your queen. He [m g6] blocks. [f h5d5] Now take the knight, [m Qxd5 brillant] [x impact] with your queen! He grabs [m Qxd5] her. [f b5c7] But your knight [m Nxc7+ brillant] [x impact] jumps: check! [f !c7e8 !c7d5] [s tag c7 1.2 FORK] It forks them! [m Kf7] [f c7d5] Take her [m Nxd5] [x impact] back. [s tag d5 1.5 QUEEN_BACK] So go big [p """ + BL16 + """] when"""),
"gambit_dame_coin_f3_1_fr": ("blancs", "Il reprend un pion :|tu reprends, ou tu vises le coin ?",
"""[p """ + GD14 + """] [m cxb5 gaffe] [z d5 1.24 1.2] Il reprend ton pion. [f !f1c4] Tu reprends ? [h] [f d1f3] Non ! [m Qf3 brillant] [x impact] Ta dame bondit. [f !f3a8] Elle vise le coin ! [s tag a8 1.0 EN_PRISE] [m Nc6] Son cavalier bloque. [f f3c6] Prends-le : [m Qxc6+] [x impact] échec ! Son fou [m Bd7] couvre. [f c6a6] Ta dame [m Qa6] file. [s tag a6 1.5 +1_PIÈCE] Un cavalier gagné ! Attention [p """ + GD14 + """] quand"""),
"philidor_mat_f7_1_fr": ("blancs", "Il prend ton pion :|tu chasses son cavalier, ou tu vises son roi ?",
"""[p """ + PH14 + """] [m Nxe4 gaffe] [z e6 1.24 1.2] Il prend ton pion. [f !d1e2] Tu le chasses ? [h] [f d1d5] Non ! [m Qd5 brillant] [x impact] Ta dame monte au centre. [f !d5f7 !d5e4] [z e6 1.18 1.0] [s tag f7 1.2 DEUX_MENACES] Deux menaces d'un coup ! Il ramène [m Ndc5] un cavalier pour aider. [f d5f7] Trop tard : [m Qxf7# mat] [x impact] échec et mat ! [s tag f7 1.5 ÉCHEC_ET_MAT] Alors regarde bien [p """ + PH14 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P16.items()})
QUESTIONS.update({k: v[1] for k, v in _P16.items()})

# 17/12 (Producteur) : file du Scénariste du 16/12 (Scandinave dame piégée, Sicilienne clouage-saut, Quatre cavaliers fourchette de dame, Winawer dame qui prend ; FR jumeaux deux fous et Alapin) ; vérifiés python-chess + Stockfish 16
SC17 = "fen:2kr1b1r/ppp1pppp/2n2n2/q7/3P2b1/2N2N2/PPPBBPPP/R2Q1RK1_b_-_-_2_8"
CL17 = "fen:r2qkb1r/pp2pppp/3p1n2/1Bp1n3/4P1b1/P1PP1N2/1P3PPP/RNBQK2R_b_KQkq_-_4_7"
CA17 = "fen:r2qkb1r/ppp2pp1/2n2n1p/4p3/2B1P1b1/2N2N2/PPPP2PP/R1BQ1RK1_w_kq_-_4_8"
WI17 = "fen:rn2k1nr/pp3ppp/4b3/q7/1b1p4/P1NB4/1PP2PPP/R1BQK1NR_w_KQkq_-_0_8"
_P17 = {
"scandinave_dame_piegee_a4_1": ("blancs", "His queen eyes your pawn:|defend it, or hunt her?",
"""[p """ + SC17 + """] [m Qb6 gaffe] [z c6 1.24 1.2] His queen eyes [f !b6d4] your pawn. Defend it? [h] [f c3a4] No! Hit [m Na4] [x impact] her with your knight! [s tag b6 1.2 TRAPPED] She has no way out. She grabs [m Qxd4] the pawn anyway. [f f3d4] Your other knight [m Nxd4] [x impact] takes her. [s tag d4 1.5 QUEEN_WON] Queen gone! So never feel safe [p """ + SC17 + """] when"""),
"sicilienne_clouage_saut_d7_1": ("blancs", "Your knight is pinned:|play it safe, or jump?",
"""[p """ + CL17 + """] [m Nfd7 gaffe] [z d6 1.24 1.2] He blocks your check. [f !g4d1] [s tag f3 1.0 PINNED] Your knight is pinned! Play safe? [h] [f f3e5] No! Jump [m Nxe5 brillant] [x impact] and take his knight! He grabs [m Bxd1] your queen. Greedy! [f b5d7] Your bishop strikes: [m Bxd7+] check! Only his queen [m Qxd7] can take. [s tag d7 1.0 FORCED] [f e5d7] Your knight [m Nxd7] [x impact] takes her! [s tag d7 1.5 +1_PIECE] A piece up! So don't fear a pin [p """ + CL17 + """] when"""),
"cavaliers_fourchette_dame_c4_1": ("noirs", "Retreat your bishop,|or take his knight?",
"""[p """ + CA17 + """] [m h3 gaffe] [z f3 1.24 1.2] His pawn attacks [f !h3g4] your bishop. Retreat? [h] [f g4f3] No! Take [m Bxf3] [x impact] his knight! His queen [m Qxf3] takes back. [f d8d4] Now yours jumps [m Qd4+] [x impact] to the center: check! [f !d4g1 !d4c4] [s tag d4 1.2 FORK] It hits two things at once. He [m Qf2] covers. [f d4c4] Grab [m Qxc4] [x impact] his bishop! [s tag c4 1.5 +1_PIECE] A piece up! So think twice [p """ + CA17 + """] when"""),
"winawer_dame_prend_b5_1": ("noirs", "Bishop check:|block it, or take it with your queen?",
"""[p """ + WI17 + """] [m Bb5+ gaffe] [z d6 1.24 1.2] His bishop gives check. Just block? [h] [f a5b5] No! Take it [m Qxb5 brillant] [x impact] with your queen! [f !b4e1] His knight can't touch her: [s tag c3 1.2 PINNED] it's pinned! His pawn [m axb4] takes your bishop. [f d4c3] Your pawn [m dxc3] [x impact] takes his knight. [s tag c3 1.5 +1_PIECE] A piece up! So look again [p """ + WI17 + """] when"""),
"sicilienne_deux_fous_d3_1_fr": ("blancs", "Dame attaquée :|tu échanges, ou tu l'ignores ?",
"""[p """ + SI15 + """] [m Kg7] [z e6 1.24 1.2] Ta dame est attaquée. [f !e7e6] Tu échanges ? [h] [f c1h6] Non ! [m Bh6+ brillant] [x impact] Laisse-la : échec du fou ! [z g6 1.18 1.0] Son roi doit [m Kxg6] prendre le pion. [s tag g6 1.0 FORCÉ] [f c4d3] L'autre fou : [m Bd3# mat] [x impact] échec et mat ! [s tag d3 1.5 ÉCHEC_ET_MAT] La dame est toujours là ! Alors regarde deux fois [p """ + SI15 + """] quand"""),
"alapin_clouage_d7_1_fr": ("blancs", "Cavalier cloué :|tu protèges ta dame, ou tu sautes ?",
"""[p """ + AL14 + """] [m Nbd7 gaffe] [z d4d5 1.24 1.2] Ton cavalier est cloué. [f !g4d1] [s tag f3 1.0 CLOUÉ] Tu restes sage ? [h] [f f3e5] Non ! Saute [m Nxe5 brillant] [x impact] au centre ! Il prend [m Bxd1] ta dame. Gourmand ! [f a4d7] Ton fou frappe : [m Bxd7+] échec ! Seule sa dame [m Qxd7] peut prendre. [s tag d7 1.0 FORCÉ] [f e5d7] Ton cavalier [m Nxd7] [x impact] la croque. Le roi [m Kxd7] reprend. [f e1d1] Ton roi [m Kxd1] [x impact] prend le fou. [s tag d1 1.5 +1_PIÈCE] Une pièce de plus ! Alors n'aie pas peur [p """ + AL14 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P17.items()})
QUESTIONS.update({k: v[1] for k, v in _P17.items()})

# 18/12 (Producteur) : file du Scénariste du 17/12 (Française mat grec site=oui, pion dame fourchette a5 ; FR jumeaux Mustang et Italienne) ;
# E2 (même finale que site_dame_decouverte_d4_1) et E4 (pigeon_en_19) étaient des doublons EN → remplacés par les n° 43 et 72 de la réserve ; vérifiés python-chess + Stockfish 16
FR18 = "fen:r1bqr1k1/pppn1ppp/2nb4/3pN2Q/3P1P2/2PB4/PP4PP/RNB2RK1_b_-_-_2_10"
IT18 = "fen:r2q1rk1/ppp1bppp/2np1nb1/4p3/2B1P2N/2PP2NP/PP3PP1/R1BQK2R_b_KQ_-_8_10"
PD18 = "fen:rnbqk1nr/ppp1ppbp/3p2p1/6B1/3P4/4P3/PPP2PPP/RN1QKBNR_w_KQkq_-_1_4"
AV18 = "fen:2rqkb1r/pp1bnppp/4p3/3pP3/1n1P4/3B1N2/PP3PPP/RNBQR1K1_w_k_-_3_10"
_P18 = {
"francaise_grec_mat_h7_1": ("blancs", "His knight hits your queen:|run, or sacrifice?",
"""[p """ + FR18 + """] [m Nf6 gaffe] [z g6 1.24 1.2] His knight hits [f !f6h5] your queen. Run? [h] [f d3h7] No! Give [m Bxh7+ brillant] [x impact] your bishop! He [m Nxh7] takes it. [f h5f7] Your queen [m Qxf7+] takes, with check. His king [m Kh8] steps aside. [f e5g6] Knight jumps: [m Ng6# mat] [x impact] mate! [s tag g6 1.5 CHECKMATE] BlunderCheck finds these. So don't run [p """ + FR18 + """] when"""),
"italienne_echec_intermediaire_e7_1": ("blancs", "He grabs your pawn:|take his knight, or his bishop?",
"""[p """ + IT18 + """] [m Nxe4 gaffe] [z f5 1.24 1.2] He grabs your pawn. [f !d3e4] Take his knight? [h] [f h4g6] No! Take [m Nxg6] [x impact] his bishop! He grabs [m Nxg3] your other knight. [f !f2g3] Take back now? [f g6e7] Not yet! [m Nxe7+] [x impact] Check first! [s tag e7 1.2 IN_BETWEEN] His queen [m Qxe7] takes. [f f2g3] Now take [m fxg3] [x impact] his knight! [s tag g3 1.5 +1_PIECE] A piece up! So look twice [p """ + IT18 + """] when"""),
"queens_pawn_fourchette_dame_a5_1": ("noirs", "Bishop check:|block with a pawn, or a knight?",
"""[p """ + PD18 + """] [m Bb5+ gaffe] [z c5 1.24 1.2] Bishop check. [f !b5e8] Block with a pawn? [h] [f c7c6] [m c6] Yes! He [m Be2] retreats. [f d8a5] Now your queen [m Qa5+] [x impact] checks! [f !a5e1 !a5g5] [s tag a5 1.2 FORK] King and bishop, forked! He [m Qd2] blocks. [f a5g5] Take [m Qxg5] [x impact] the bishop! [s tag g5 1.5 +1_PIECE] A piece up! So never fear [p """ + PD18 + """] a"""),
"francaise_tour_donnee_c1_1": ("noirs", "His pawn hits your knight:|retreat, or give your rook?",
"""[p """ + AV18 + """] [m a3 gaffe] [z c3 1.24 1.2] His pawn hits [f !a3b4] your knight. Retreat? [h] [f c8c1] No! Give [m Rxc1 brillant] [x impact] your rook! His queen [m Qxc1] takes it. [f b4d3] Now your knight [m Nxd3] [x impact] jumps in! [f !d3c1 !d3e1] [s tag d3 1.2 FORK] Queen and rook, forked! She [m Qd2] runs. [f d3e1] Take [m Nxe1] [x impact] the rook! [s tag e1 1.5 +1_PIECE] A piece up! So look deeper [p """ + AV18 + """] when"""),
"mustang_dame_d1_1_fr": ("noirs", "Il bouge sa tour :|tu pousses ton pion, ou tu sacrifies ?",
"""[p """ + MU16 + """] [m Re1 gaffe] [z e3 1.24 1.2] Il bouge sa tour. [f !e6e5] Tu pousses ton pion ? [h] [f c5f2] Non ! [m Bxf2+ brillant] [x impact] Donne ton fou : [f !f2g1] échec ! [m Kxf2] Son roi le prend. [f f6g4] Ton cavalier [m Ng4+] saute : échec ! Il [m Kg1] recule. [f g4e3] Saute encore : [m Ne3] [x impact] [f !e3d1] sa dame est coincée ! [s tag d1 1.2 COINCÉE] Elle n'a [m c4] aucune case. [f e3d1] Prends-la ! [m Nxd1] [x impact] [s tag d1 1.5 DAME_GAGNÉE] Alors regarde son roi [p """ + MU16 + """] quand"""),
"italienne_fourchette_b5_1_fr": ("noirs", "Fou attaqué :|tu recules, ou tu échanges ?",
"""[p """ + I8A + """] [m Na4 gaffe] [z b5c5 1.24 1.2] Il attaque ton fou. [f !a4c5] Tu recules ? [h] [f d4f3] Non, [m Nxf3+] [x impact] échange ! Le cavalier prend, [f !f3g1] avec échec. [m Qxf3] Il reprend. Fou [m Bxe3] prend, dame [m Qxe3] prend. [f b7b5] Pousse [m b5] [x impact] le petit pion : [f !b5a4 !b5c4] deux pièces [s tag b5 1.2 FOURCHETTE] fourchées. Il n'en sauve [m Nc3] qu'une, [f b5c4] et tu prends [m bxc4] [x impact] l'autre. [s tag c4 1.5 +1_PIÈCE] Alors fais attention [p """ + I8A + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P18.items()})
QUESTIONS.update({k: v[1] for k, v in _P18.items()})

# 19/12 (Producteur) : file du Scénariste du 18/12 (Schliemann dame, Est-indienne clouage ; FR jumeaux Scandinave et Evans) ; 16 h et 19 h EN laissés vides
# → vrais pièges de théorie (Vienne, découverte sur la dame ; Caro-Kann, chasse au roi), vérifiés python-chess + Stockfish 16, deja_fait.py = NOUVEAU
SL19 = "fen:r1bq1rk1/ppp3pp/2pb1n2/4Np2/4P3/2N5/PPPPQPPP/R1B2RK1_w_-_-_3_9"
KI19 = "fen:rnbqk2r/ppp1ppbp/3p1np1/6B1/2PPP3/2N5/PP3PPP/R2QKBNR_b_KQkq_-_2_5"
VI19 = "fen:rnb1kbnr/ppppqppp/8/4P3/5p2/2N2N2/PPPPQ1PP/R1B1KB1R_b_KQkq_-_4_6"
CK19 = "fen:r1bqkb1r/pp1n1ppp/2p1pn2/6N1/2BP4/8/PPP1QPPP/R1B1K1NR_b_KQkq_-_1_7"
_P19 = {
"schliemann_dame_h2_1": ("noirs", "His knight steps back:|take a pawn, or sacrifice?",
"""[p """ + SL19 + """] [m Nc4 gaffe] [z e4 1.24 1.2] His knight steps back. [f !f5e4] Take a pawn? [h] [f d6h2] No! Give [m Bxh2+ brillant] [x impact] your bishop, with check! His king [m Kxh2] takes. [f f6g4] Jump in, [m Ng4+] with check! The king [m Kg1] steps aside. [f d8h4] Now your queen [m Qh4] [x impact] swings over: [f !h4h2] [s tag h2 1.2 MATE_THREAT] mate is coming! He [m Qxg4] gives his queen. [f f5g4] Take [m fxg4] [x impact] it! [s tag g4 1.5 QUEEN_WON] So never relax [p """ + SL19 + """] when"""),
"kid_averbakh_pin_f6_1": ("blancs", "He pushes a pawn:|push past it, or take?",
"""[p """ + KI19 + """] [m e5 gaffe] [z e5 1.24 1.2] He pushes a pawn. [f !d4d5] Push past it? [h] [f d4e5] No! Take [m dxe5] it! He [m dxe5] takes back. [f d1d8] Now trade queens, [m Qxd8+] [x impact] with check! His king [m Kxd8] must take. [s tag d8 1.0 FORCED] [f c3d5] Jump [m Nd5] [x impact] in! [f !d5f6 !g5f6] His knight is pinned, [s tag f6 1.2 PINNED] and hit twice! He [m h6] kicks your bishop. [f g5f6] Take, [m Bxf6+] with check! He [m Bxf6] takes back. [f d5f6] Take [m Nxf6] [x impact] again! [s tag f6 1.5 +1_PIECE] A piece up! So look twice [p """ + KI19 + """] when"""),
"vienne_decouverte_dame_e7_1": ("blancs", "His pawn hits yours:|take it, or jump?",
"""[p """ + VI19 + """] [m d6 gaffe] [z d5 1.24 1.2] His pawn hits yours. [f !e5d6] Take it? [h] [f c3d5] No! Jump [m Nd5] [x impact] at his queen! [f !d5e7 !d5c7] She [m Qd7] slides over. [f d5c7] Now give [m Nxc7+ brillant] [x impact] your knight, with check! His queen [m Qxc7] takes it. [f e5d6] Your pawn [m exd6+ brillant] [x impact] takes, [f e2e8 !d6c7] and your queen gives check! [s tag c7 1.2 TRAPPED] She can only [m Qe7] block. [f d6e7] Grab [m dxe7] [x impact] her! [s tag e7 1.5 QUEEN_WON] So look deeper [p """ + VI19 + """] when"""),
"caro_chasse_roi_h3_1": ("blancs", "Your knight gets kicked:|go home, or sacrifice it?",
"""[p """ + CK19 + """] [m h6 gaffe] [z f5 1.24 1.2] Your knight gets kicked. [f !g5f3] Go home? [h] [f g5f7] No! Jump [m Nxf7 brillant] [x impact] right at his king! He [m Kxf7] takes it. [f e2e6] Your queen [m Qxe6+] [x impact] crashes in: check! His king [m Kg6] has one square. [s tag g6 1.0 FORCED] [f c4d3] Your bishop [m Bd3+] joins: check! One square [m Kh5] again. [f e6h3] Your queen [m Qh3# mat] [x impact] drops back: mate! [s tag h3 1.5 CHECKMATE] So stay brave [p """ + CK19 + """] when"""),
"scandinave_dame_piegee_a4_1_fr": ("blancs", "Sa dame vise ton pion :|tu le défends, ou tu la chasses ?",
"""[p """ + SC17 + """] [m Qb6 gaffe] [z c6 1.24 1.2] Sa dame vise [f !b6d4] ton pion. Tu le défends ? [h] [f c3a4] Non ! Attaque-la [m Na4] [x impact] avec ton cavalier ! [s tag b6 1.2 DAME_PIÉGÉE] Elle n'a plus d'issue. Elle prend [m Qxd4] quand même le pion. [f f3d4] Ton autre cavalier [m Nxd4] [x impact] la croque. [s tag d4 1.5 DAME_GAGNÉE] Alors méfie-toi [p """ + SC17 + """] quand"""),
"evans_double_sacrifice_d8_1_fr": ("blancs", "Sa dame sort :|tu développes, ou tu sacrifies ?",
"""[p """ + D11 + """] [m Qf6 gaffe] [z e6 1.24 1.2] Sa dame sort. [f !c1g5] Tu développes ? [f c4f7] [h] Non ! [m Bxf7+ brillant] [x impact] Donne ton fou : échec ! Sa dame [m Qxf7] doit le prendre. [s tag f7 1.0 FORCÉ] [f d1d8] Donne aussi [m Rd8+ brillant] [x impact] ta tour : échec ! Son roi [m Kxd8] la prend. [s tag d8 1.0 FORCÉ] [f b3f7] Et ta dame [m Qxf7] [x impact] croque la sienne ! [s tag f7 1.5 DAME_GAGNÉE] Alors regarde bien [p """ + D11 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P19.items()})
QUESTIONS.update({k: v[1] for k, v in _P19.items()})

# 20/12 (Producteur) : file du Scénariste du 19/12 (Moderne mat, Levenfish dame, Dragon accéléré dame ; FR jumeaux Tennison et Mortimer) ; 16 h EN laissé vide
# → vrai piège de théorie (Espagnole, Berlin : découverte de la tour), vérifiés python-chess + Stockfish 16, deja_fait.py = NOUVEAU
MF20 = "fen:rnbqk1nr/ppp1ppbp/3p2p1/8/2BPP3/5N2/PPP2PPP/RNBQK2R_b_KQkq_-_1_4"
LV20 = "fen:rnbqk2r/pp2ppbp/6p1/1B2P3/3N2n1/2N5/PPP3PP/R1BQK2R_b_KQkq_-_2_9"
BE20 = "fen:r1bqkb1r/pppp1ppp/2nn4/1B2N3/8/8/PPPP1PPP/RNBQR1K1_b_kq_-_0_6"
DA20 = "fen:r1bq1rk1/pp1pppbp/5np1/n3P3/3N4/1BN1B3/PPP2PPP/R2QK2R_b_KQ_-_0_9"
_P20 = {
"moderne_fou_f7_mat_1": ("blancs", "He develops a knight:|develop too, or sacrifice?",
"""[p """ + MF20 + """] [m Nd7 gaffe] [z e6 1.24 1.2] He develops a knight. [f !b1c3] Develop too? [h] [f c4f7] No! Give [m Bxf7+ brillant] [x impact] your bishop, with check! His king [m Kxf7] takes it. [f f3g5] Now jump in, [m Ng5+] [x impact] with check! The king steps up, [m Kf6] hoping to run. [s tag f6 1.0 TRAPPED] [f d1f3] But your queen drops in [m Qf3# mat] [x impact] right behind: mate! [s tag f3 1.5 CHECKMATE] So don't relax [p """ + MF20 + """] when"""),
"levenfish_roi_f8_1": ("blancs", "His king steps aside:|take the knight, or sacrifice?",
"""[p """ + LV20 + """] [m Kf8 gaffe] [z e6 1.24 1.2] His king steps aside. [f !d1g4] Take the knight? [h] [f d4e6] No! Jump [m Ne6+ brillant] [x impact] in, with check! He [m fxe6] takes it. [s tag e6 1.0 GIFT] But look: [f d1d8] the file is open! Your queen takes [m Qxd8+] [x impact] his queen! [s tag d8 1.5 QUEEN_WON] So never grab a free piece too fast [p """ + LV20 + """] when"""),
"berlin_decouverte_dame_d8_1": ("blancs", "He takes your bishop:|chase his knight, or jump?",
"""[p """ + BE20 + """] [m Nxb5 gaffe] [z d6 1.24 1.2] He takes your bishop. [f !a2a4] Chase his knight? [h] [f e5c6] No! Jump [m Nxc6+ brillant] [x impact] away: [f e1e8] your rook gives check! [f !d7c6] [s tag c6 1.2 CAN'T_TAKE] So his pawn can't take you. He [m Be7] has to block. [f c6d8] And your knight [m Nxd8] [x impact] grabs his queen! [s tag d8 1.5 QUEEN_WON] So look twice [p """ + BE20 + """] when"""),
"dragon_acc_fou_f7_1": ("blancs", "Your bishop is attacked:|save it, or sacrifice?",
"""[p """ + DA20 + """] [m Ne8 gaffe] [z d6 1.24 1.2] His knight retreats. [f !a5b3] Save your bishop? [h] [f b3f7] No! Give [m Bxf7+ brillant] [x impact] it, with check! His king [m Kxf7] takes it. [f d4e6] Now give [m Ne6 brillant] [x impact] your knight too! [s tag e6 1.0 GIFT] He [m dxe6] takes it, [f d1d8] and your queen [m Qxd8] [x impact] takes his queen! [s tag d8 1.5 QUEEN_WON] So don't hurry [p """ + DA20 + """] when"""),
"tennison_dame_d8_1_fr": ("blancs", "Son pion chasse ton cavalier :|tu recules, ou tu sacrifies ?",
"""[p """ + T12 + """] [m h6 gaffe] [z f6 1.24 1.2] Son pion chasse [f !h6g5] ton cavalier. Tu recules ? [h] [f g5f7] Non ! Saute [m Nxf7 brillant] [x impact] à côté de son roi. Il [m Kxf7] le prend. [f d3g6] Ton fou [m Bg6+ brillant] [x impact] donne échec, [f d1d8] et découvre ta dame ! Son roi [m Kxg6] le prend. Prends [m Qxd8] [x impact] sa dame ! [s tag d8 1.5 DAME_GAGNÉE] Alors ne te précipite jamais [p """ + T12 + """] quand"""),
"mortimer_fourchette_e5_1_fr": ("noirs", "Il prend ton pion :|tu attaques son cavalier, ou son fou ?",
"""[p """ + MO15 + """] [m Nxe5 gaffe] [z d4 1.24 1.2] Il prend ton pion. [f !e7g6] Tu chasses son cavalier ? [h] [f c7c6] Non ! Attaque [m c6 brillant] [x impact] d'abord son fou. Il [m Bc4] recule. [f d8a5] Ta dame [m Qa5+] sort, et fait échec ! [f !a5e1 !a5e5] [s tag a5 1.2 FOURCHETTE] Elle vise aussi le cavalier. Il [m Nc3] bloque. [f a5e5] Prends-le [m Qxe5] [x impact] ! [s tag e5 1.5 +1_PIÈCE] Alors reste vigilant [p """ + MO15 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P20.items()})
QUESTIONS.update({k: v[1] for k, v in _P20.items()})

# 21/12 (Producteur) : file du Scénariste du 20/12 (Gambit du roi refusé, Benko ; FR jumeaux KID et Vienne) ; 16 h EN laissé vide
# → vrai piège de théorie (Gambit dame refusé, Cambridge Springs : 8.O-O?? Nxg5 9.Nxg5 dxc4!), vérifié python-chess + Stockfish 19 (−2,8 à la gaffe, −5,9 à la fin), deja_fait.py = NOUVEAU ; 19 h EN laissé vide
KG21 = "fen:rnbqk1nr/pppp1ppp/8/2b1p3/4PP2/8/PPPP2PP/RNBQKBNR_w_KQkq_-_1_3"
BK21 = "fen:rnbqkb1r/3ppppp/5n2/1NpP4/1p2P3/8/PP3PPP/R1BQKBNR_b_KQkq_-_1_7"
CS21 = "fen:r1b1kb1r/pp1n1ppp/2p1p3/q2p2B1/2PPn3/2NBPN2/PP3PPP/R2QK2R_w_KQkq_-_4_8"
_P21 = {
"kgd_fourchette_tour_h1_1": ("noirs", "His pawn takes yours:|take his knight, or check?",
"""[p """ + KG21 + """] [m fxe5 gaffe] [z f3 1.24 1.2] His pawn takes yours. [f !c5g1] Take his knight? [h] [f d8h4] No! Check, [m Qh4+] [x impact] with your queen! His pawn [m g3] hits her. [f h4e4] Run, [m Qxe4+] [x impact] taking a pawn, with check! [s tag e4 1.2 FORK] He [m Qe2] blocks. [f e4h1] Grab [m Qxh1] [x impact] the rook in the corner! [s tag h1 1.5 ROOK_WON] That's what happens [p """ + KG21 + """] when"""),
"benko_pin_cavalier_d6_1": ("blancs", "He grabs your pawn:|hit his knight, or pin his pawn?",
"""[p """ + BK21 + """] [m Nxe4 gaffe] [z e5 1.24 1.2] He grabs your pawn. [f !f2f3] Hit his knight? [h] [f d1e2] No! Bring [m Qe2] [x impact] your queen! He [m Nf6] runs back, to be safe. [f !e2e7] [s tag e7 1.2 PINNED] [z e6 1.18 1.0] Now his pawn is pinned to his king! [f b5d6] Jump [m Nd6# mat] [x impact] in: mate! [s tag d6 1.5 CHECKMATE] Always look for a trap [p """ + BK21 + """] when"""),
"cambridge_fourchette_c4_1": ("noirs", "He castles:|develop, or strike?",
"""[p """ + CS21 + """] [m O-O gaffe] [z f3 1.24 1.2] He castles. [f !f8e7] Develop calmly? [h] [f e4g5] No! Take [m Nxg5] [x impact] his bishop! He [m Nxg5] takes back. [f d5c4] Now one pawn [m dxc4 brillant] [x impact] does two jobs! [f !c4d3 !a5g5] [s tag c4 1.2 FORK] It hits his bishop, and opens your queen! He [m Bxc4] saves the bishop. [f a5g5] Your queen [m Qxg5] [x impact] grabs the knight! [s tag g5 1.5 +1_PIECE] So stay sharp [p """ + CS21 + """] when"""),
"kid_averbakh_pin_f6_1_fr": ("blancs", "Il avance un pion :|tu l'évites, ou tu le prends ?",
"""[p """ + KI19 + """] [m e5 gaffe] [z e5 1.24 1.2] Il avance un pion. [f !d4d5] Tu l'évites ? [h] [f d4e5] Non ! Prends [m dxe5] ce pion ! Il [m dxe5] reprend. [f d1d8] Échange les dames, [m Qxd8+] [x impact] avec échec ! Son roi [m Kxd8] doit prendre. [s tag d8 1.0 FORCÉ] [f c3d5] Saute [m Nd5] [x impact] au centre ! [f !d5f6 !g5f6] Son cavalier est cloué, [s tag f6 1.2 CLOUÉ] et attaqué deux fois ! Il [m h6] chasse ton fou. [f g5f6] Prends, [m Bxf6+] avec échec ! Il [m Bxf6] reprend. [f d5f6] Reprends [m Nxf6] [x impact] encore ! [s tag f6 1.5 +1_PIÈCE] Une pièce de plus ! Alors regarde bien [p """ + KI19 + """] quand"""),
"vienne_decouverte_dame_e7_1_fr": ("blancs", "Son pion attaque le tien :|tu le prends, ou tu sautes ?",
"""[p """ + VI19 + """] [m d6 gaffe] [z d5 1.24 1.2] Son pion attaque le tien. [f !e5d6] Tu le prends ? [h] [f c3d5] Non ! Saute [m Nd5] [x impact] sur sa dame ! [f !d5e7 !d5c7] Elle [m Qd7] glisse. [f d5c7] Donne [m Nxc7+ brillant] [x impact] ton cavalier, avec échec ! Sa dame [m Qxc7] le prend. [f e5d6] Ton pion [m exd6+ brillant] [x impact] prend, [f e2e8 !d6c7] et ta dame donne échec ! [s tag c7 1.2 PIÉGÉE] Elle ne peut que [m Qe7] bloquer. [f d6e7] Prends-la [m dxe7] [x impact] ! [s tag e7 1.5 DAME_GAGNÉE] Alors regarde plus loin [p """ + VI19 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P21.items()})
QUESTIONS.update({k: v[1] for k, v in _P21.items()})

# 23/12 (Producteur) : file du Scénariste du 22/12 (Française classique mat du fou, Tarrasch sacrifice de tour, Française d'avance = site n° 6 ;
# FR jumeaux Levenfish et Gambit du roi refusé) ; 19 h EN laissé vide. Vérifiés python-chess + Stockfish 16 (WASM, prof. 14) : #-2 ; +7,3 ; +6,7 ; deja_fait.py = NOUVEAU
FC23 = "fen:rnb1k2r/pp3ppp/1q2p3/2bpP3/5P2/2N2N2/PPP3PP/R2QKB1R_w_KQkq_-_2_10"
TR23 = "fen:r2q1rk1/2p1bppp/p1n1b3/1p1pP3/3Nn3/1BP5/PP3PPP/RNBQR1K1_b_-_-_4_11"
FA23 = "fen:r1b1kbnr/pp3ppp/1q2p3/3pP3/3N4/3B4/PP3PPP/RNBQK2R_b_KQkq_-_0_8"
_P23 = {
"francaise_classique_na4_1": ("noirs", "His knight forks your queen:|run, or check?",
"""[p """ + FC23 + """] [m Na4 gaffe] [z c4 1.24 1.2] His knight [f !a4b6 !a4c5] forks your queen. Run? [h] [f c5f2] No! Check, [m Bf2+ brillant] [x impact] with your bishop! [s tag f2 1.2 PROTECTED] The king can't take: [f b6f2] [z e2 1.18 1.0] your queen guards it! He [m Kd2] runs away, [f b6e3] and your queen [m Qe3# mat] [x impact] lands: mate! [s tag e3 1.5 CHECKMATE] So never panic [p """ + FC23 + """] when"""),
"ruy_tarrasch_tour_e4_1": ("blancs", "His queen guards both pieces:|take one, or sacrifice?",
"""[p """ + TR23 + """] [m Qd7 gaffe] [z e6 1.24 1.2] His queen guards both. [f !d4c6] Take one? [h] [f d4e6] Yes, the bishop! [m Nxe6] [x impact] He [m fxe6] takes back. [f e1e4] Now give [m Rxe4 brillant] [x impact] your rook! [f !d5e4] It looks free: he [m dxe4] takes it. [f d1d7] The file opens: your queen [m Qxd7] [x impact] takes his queen! [s tag d7 1.5 QUEEN_WON] So don't rush [p """ + TR23 + """] when"""),
"francaise_avance_fou_b5_1": ("blancs", "His queen grabs your knight:|castle, or check?",
"""[p """ + FA23 + """] [m Qxd4 gaffe] [z d5 1.24 1.2] His queen grabs your knight. [f !e1g1] Castle? [h] [f d3b5] No! Check, [m Bb5+ brillant] [x impact] with your bishop! [f !d1d4] [s tag d4 1.2 ATTACKED] He [m Bd7] blocks. Trade, [m Bxd7+] with check! His king [m Kxd7] takes. [f d1d4] Now grab [m Qxd4] [x impact] his queen! [s tag d4 1.5 QUEEN_WON] BlunderCheck finds these. So don't grab [p """ + FA23 + """] when"""),
"levenfish_roi_f8_1_fr": ("blancs", "Son roi s'écarte :|tu prends le cavalier, ou tu sacrifies ?",
"""[p """ + LV20 + """] [m Kf8 gaffe] [z e6 1.24 1.2] Son roi s'écarte. [f !d1g4] Tu prends le cavalier ? [h] [f d4e6] Non ! Saute, [m Ne6+ brillant] [x impact] avec échec ! Il [m fxe6] le prend. [s tag e6 1.0 CADEAU] Mais regarde : [f d1d8] la colonne est ouverte ! Ta dame prend [m Qxd8+] [x impact] sa dame ! [s tag d8 1.5 DAME_GAGNÉE] Alors ne prends jamais trop vite [p """ + LV20 + """] quand"""),
"kgd_fourchette_tour_h1_1_fr": ("noirs", "Son pion prend le tien :|tu prends son cavalier, ou tu fais échec ?",
"""[p """ + KG21 + """] [m fxe5 gaffe] [z f3 1.24 1.2] Son pion prend le tien. [f !c5g1] Tu prends son cavalier ? [h] [f d8h4] Non ! Échec, [m Qh4+] [x impact] avec ta dame ! Son pion [m g3] la chasse. [f h4e4] Fuis en prenant un pion, [m Qxe4+] [x impact] avec échec ! [s tag e4 1.2 FOURCHETTE] Il [m Qe2] bloque. [f e4h1] Prends [m Qxh1] [x impact] la tour dans le coin ! [s tag h1 1.5 TOUR_GAGNÉE] Voilà ce qui arrive [p """ + KG21 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P23.items()})
QUESTIONS.update({k: v[1] for k, v in _P23.items()})

# 24/12 (Producteur) : file du Scénariste du 23/12 (Winawer, sacrifice grec ; FR jumeaux Berlin et Caro-Kann) ; 13/16/19 h EN vides à la file.
# Vérifiés python-chess + Stockfish 19 (WASM, 2 s/coup) : 8…Nbc6?? +6,1 (h6 +0,9) puis 11…f6?? Qh7# ; deja_fait.py = NOUVEAU / jumeaux FR permis
WI24 = "fen:rnbq1rk1/pp2nppp/4p3/2ppP3/3P4/P1PB1N2/2P2PPP/R1BQK2R_b_KQ_-_4_8"
_P24 = {
"francaise_winawer_grec_h7_1": ("blancs", "His knight steps out:|develop, or sacrifice your bishop?",
"""[p """ + WI24 + """] [m Nbc6 gaffe] [z f6 1.24 1.2] His knight steps out. [s tag h7 1.2 WEAK_SPOT] Sacrifice? [h] [f d3h7] Yes! Your bishop [m Bxh7+ brillant] [x impact] takes, with check! He [m Kxh7] takes back. [f f3g5] Your knight jumps, [m Ng5+] [x impact] check! His king [m Kg8] steps back. [f d1h5] Now your queen [m Qh5] swings in. [f !h5h7] He attacks your knight, [m f6] and the queen [m Qh7# mat] [x impact] mates! [s tag h7 1.5 CHECKMATE] So watch out [p """ + WI24 + """] when"""),
"berlin_decouverte_dame_d8_1_fr": ("blancs", "Il prend ton fou :|tu chasses son cavalier, ou tu sautes ?",
"""[p """ + BE20 + """] [m Nxb5 gaffe] [z d6 1.24 1.2] Il prend ton fou. [f !a2a4] Tu chasses son cavalier ? [h] [f e5c6] Non ! Saute [m Nxc6+ brillant] [x impact] de côté : [f e1e8] ta tour donne échec ! [f !d7c6] [s tag c6 1.2 INTOUCHABLE] Son pion ne peut pas te prendre. Il [m Be7] doit bloquer. [f c6d8] Et ton cavalier [m Nxd8] [x impact] croque sa dame ! [s tag d8 1.5 DAME_GAGNÉE] Alors regarde bien [p """ + BE20 + """] quand"""),
"caro_chasse_roi_h3_1_fr": ("blancs", "Ton cavalier est chassé :|tu rentres, ou tu le sacrifies ?",
"""[p """ + CK19 + """] [m h6 gaffe] [z f5 1.24 1.2] Ton cavalier est chassé. [f !g5f3] Tu rentres ? [h] [f g5f7] Non ! Saute [m Nxf7 brillant] [x impact] sur son roi ! Il [m Kxf7] le prend. [f e2e6] Ta dame [m Qxe6+] [x impact] déboule : échec ! Son roi [m Kg6] n'a qu'une case. [s tag g6 1.0 FORCÉ] [f c4d3] Ton fou [m Bd3+] arrive : échec ! Une case [m Kh5] encore. [f e6h3] Ta dame redescend : [m Qh3# mat] [x impact] mat ! [s tag h3 1.0 ÉCHEC_ET_MAT] Reste audacieux [p """ + CK19 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P24.items()})
QUESTIONS.update({k: v[1] for k, v in _P24.items()})

# 24/12 (Producteur) : 13/16/19 h EN vides à la file → recherche Lichess relancée cette nuit (GitHub Actions, +8 pièges) :
# Défense Marshall (puzzle réel, −7,9), Berlin dame piégée (−6,3), Bowdler (+6,2) ; Stockfish 19 WASM, deja_fait.py = NOUVEAU
MA24 = "fen:rnbqk2r/pp3ppp/4pn2/2bP4/8/6P1/PP2PP1P/RNBQKBNR_w_KQkq_-_0_6"
BL24 = "fen:r1bqr1k1/ppp2ppp/2p2n2/2b1N3/4P3/8/PPPP1PPP/RNBQR1K1_w_-_-_5_8"
BO24 = "fen:r2qkb1r/pp2pppp/3p1n2/1Bp1n3/4P1b1/2PP1N2/PP1N1PPP/R1BQK2R_b_KQkq_-_2_7"
_P24b = {
"marshall_def_colonne_d1_1": ("noirs", "He takes your pawn:|take back, or sacrifice?",
"""[p """ + MA24 + """] [m dxe6 gaffe] [z d4 1.24 1.2] He takes your pawn. [f !f7e6] Take back? [h] [f c5f2] No! Give [m Bxf2+ brillant] [x impact] your bishop, with check! His king [m Kxf2] takes it. [s tag f2 1.0 GIFT] But look: [f d8d1] the file is open! Your queen [m Qxd1] [x impact] takes his queen, for free! [s tag d1 1.5 QUEEN_WON] So look twice [p """ + MA24 + """] when"""),
"berlin_dame_piegee_g4_1": ("noirs", "His knight hits your bishop:|save it, or attack?",
"""[p """ + BL24 + """] [m Nd3 gaffe] [z e4 1.24 1.2] His knight hits your bishop. [f !d3c5] Save it? [h] [f c8g4] No! Hit [m Bg4 brillant] [x impact] his queen! [f !d1e2 !d1f3] [s tag d1 1.2 TRAPPED] She can't escape, and your knight guards the bishop. He [m Nxc5] grabs yours anyway. [f g4d1] Take [m Bxd1] [x impact] his queen! [s tag d1 1.5 QUEEN_WON] So think again [p """ + BL24 + """] when"""),
"bowdler_clouage_d7_1": ("blancs", "Your knight is pinned:|stay put, or take anyway?",
"""[p """ + BO24 + """] [m Nfd7 gaffe] [z e5 1.24 1.2] His knight backs up. [f !g4d1] [s tag f3 1.2 PINNED] Your knight is pinned. Stay put? [h] [f f3e5] No! Take [m Nxe5 brillant] [x impact] anyway! He [m Bxd1] grabs your queen. [f b5d7] Now check, [m Bxd7+] [x impact] with your bishop! His queen [m Qxd7] takes. [f e5d7] Take [m Nxd7] [x impact] her back! [s tag d7 1.5 +1_PIECE] A piece up! So ignore the pin [p """ + BO24 + """] when"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P24b.items()})
QUESTIONS.update({k: v[1] for k, v in _P24b.items()})

# 25/12 (Producteur) : file du Scénariste du 24/12 (Mikenas mat, Française fourchette Qa4+ ; jumeaux FR) ; 16 h / 19 h EN remplis
# par la recherche relancée le 24/12 22 h 40 (n° 88 Zukertort, n° 83 London ; vraies parties, Stockfish 19 : +7,4 / +7,0 ; deja_fait.py = NOUVEAU)
MK25 = "fen:r1bqkb1r/ppp1p3/2n4p/3pNpp1/3Pn3/4P1B1/PPP1BPPP/RN1QK2R_b_KQkq_-_4_8"
FF25 = "fen:rn1qk1nr/pbp2ppp/1p6/3P4/1bB5/2N2N2/PP3PPP/R1BQK2R_b_KQkq_-_2_9"
ZK25 = "fen:r1bqkb1r/pp2pppp/5n2/2pn4/2B5/P1N1PN2/1P3PPP/R1BQK2R_b_KQkq_-_1_9"
LD25 = "fen:r1bq1rk1/pppnppbp/3p1np1/8/2BP1B2/2N1PN1P/PPP2PP1/R2QK2R_b_KQ_-_2_7"
_P25 = {
"mikenas_fou_h5_1": ("blancs", "He takes your bishop:|take back, or sacrifice?",
"""[p """ + MK25 + """] [m Nxg3 gaffe] [z f4 1.24 1.2] He takes your bishop. [f !f2g3] [s tag g3 1.2 TAKE_BACK?] Take back with a pawn? [h] [f e2h5] No! Check! [m Bh5+ brillant] [x impact] [z h5e8 1.2 1.2] His knight [m Nxh5] must take. [s tag e8 1.2 BOXED_IN] Now his own pieces box in his king. [f d1h5] Your queen [m Qxh5# mat] [x impact] takes: mate! [s tag h5 1.5 CHECKMATE] So never rush [p """ + MK25 + """] when"""),
"francaise_fourchette_a4_1": ("blancs", "His knight attacks your pawn:|defend it, or check?",
"""[p """ + FF25 + """] [m Nf6 gaffe] [z e6 1.24 1.2] His knight hits your pawn. [f !f6d5] [s tag d5 1.2 DEFEND?] Defend it? [h] [f d1a4] No! Check! [m Qa4+ brillant] [x impact] [f a4b4 a4e8] [s tag b4 1.2 FORK] Your queen forks his king and his bishop. He just [m Nbd7] blocks, [f a4b4] and you [m Qxb4] [x impact] take the bishop. He [m Qe7+] offers a trade: [f b4e7] you [m Qxe7+] accept. [m Kxe7] [s tag e7 1.5 +1_PIECE] A piece up! So never defend [p """ + FF25 + """] when"""),
"zukertort_deviation_f7_1": ("blancs", "His knight grabs yours:|take back, or check?",
"""[p """ + ZK25 + """] [m Nxc3 gaffe] [z d5 1.24 1.2] His knight grabs yours. [f !b2c3] [s tag c3 1.2 TAKE_BACK?] Take back? [h] [f c4f7] No! Check, [m Bxf7+ brillant] [x impact] with your bishop! His king [m Kxf7] must take. [s tag d8 1.2 ALONE] But look: the file is open! [f d1d8] Your queen [m Qxd8] [x impact] takes his queen, for free! [s tag d8 1.5 QUEEN_WON] So check first [p """ + ZK25 + """] when"""),
"london_dame_piegee_e6_1": ("blancs", "His rook moves over:|castle, or sacrifice?",
"""[p """ + LD25 + """] [m Re8 gaffe] [z f6 1.24 1.2] His rook moves over. [f !e1g1] Castle? [h] [f c4f7] No! Give [m Bxf7+ brillant] [x impact] your bishop, with check! His king [m Kxf7] takes. [f f3g5] Your knight [m Ng5+] [x impact] jumps in: check! He [m Kg8] steps back. [f g5e6] Now the knight lands [m Ne6] [x impact] on his queen. [f !d8e7 !d8c8] [s tag d8 1.2 TRAPPED] She can't move at all! He [m Nb6] tries something, [f e6d8] and you [m Nxd8] [x impact] take the queen! [s tag d8 1.5 QUEEN_WON] So never castle [p """ + LD25 + """] when"""),
"mikenas_fou_h5_1_fr": ("blancs", "Il prend ton fou :|tu reprends, ou tu sacrifies ?",
"""[p """ + MK25 + """] [m Nxg3 gaffe] [z f4 1.24 1.2] Il prend ton fou. [f !f2g3] [s tag g3 1.2 REPRISE_?] Tu reprends du pion ? [h] [f e2h5] Non ! Échec ! [m Bh5+ brillant] [x impact] [z h5e8 1.2 1.2] Son cavalier [m Nxh5] doit prendre. [s tag e8 1.2 ENFERMÉ] Maintenant ses propres pièces enferment son roi. [f d1h5] Ta dame [m Qxh5# mat] [x impact] prend : mat ! [s tag h5 1.5 ÉCHEC_ET_MAT] Alors ne te précipite jamais [p """ + MK25 + """] quand"""),
"francaise_fourchette_a4_1_fr": ("blancs", "Son cavalier attaque ton pion :|tu défends, ou échec ?",
"""[p """ + FF25 + """] [m Nf6 gaffe] [z e6 1.24 1.2] Son cavalier attaque ton pion. [f !f6d5] [s tag d5 1.2 DÉFENDRE_?] Tu défends ? [h] [f d1a4] Non ! Échec ! [m Qa4+ brillant] [x impact] [f a4b4 a4e8] [s tag b4 1.2 FOURCHETTE] Ta dame fourche son roi et son fou. Il [m Nbd7] bloque, [f a4b4] et tu [m Qxb4] [x impact] prends le fou. Il [m Qe7+] propose l'échange : [f b4e7] tu [m Qxe7+] acceptes. [m Kxe7] [s tag e7 1.5 +1_PIÈCE] Une pièce de plus ! Alors ne défends jamais trop vite [p """ + FF25 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P25.items()})
QUESTIONS.update({k: v[1] for k, v in _P25.items()})
# 26/12 (Producteur) : file du Scénariste (E1, E2, F1, F2) + 16 h / 19 h EN remplis par la recherche reserve_7 (n° 92 Italienne, n° 90 St George), vérifiés Stockfish 19
BO26 = "fen:r1bq1bnr/pppp2pp/2k5/nN2Q3/4P3/8/PPPP1PPP/R1B1K1NR_b_KQ_-_0_8"
AL26 = "fen:r2qkb1r/pp2pppp/3p1n2/2p1n3/B3P1b1/2P2N2/PP1P1PPP/RNBQ1RK1_b_kq_-_7_7"
IT26 = "fen:r2q1rk1/1pp2pp1/p1npbn1p/2bNp3/2B1P3/P2P1N1P/1PP1QPP1/R1B2RK1_b_-_-_3_10"
SG26 = "fen:rnbqkbnr/1pppppp1/p6p/8/2B1P3/5N2/PPPP1PPP/RNBQK2R_b_KQkq_-_1_3"
_P26 = {
"bishops_pion_dame_d6_1": ("blancs", "His pawn hits your queen:|run, or check?",
"""[p """ + BO26 + """] [m d6 gaffe] [z d6 1.24 1.2] His pawn hits your queen. [f !d6e5] [s tag e5 1.2 RUN?] Run away? [h] [f b5d4] No: check! [m Nd4+ brillant] [x impact] [z d4c6 1.2 1.2] His king [m Kd7] must step aside. [f !d6e5] [s tag e5 1.2 STILL_HANGING] Your queen is still attacked, but who cares? [f e5e6] She steps up, [m Qe6# mat] [x impact] and it's mate! [s tag e6 1.5 CHECKMATE] So never run away [p """ + BO26 + """] when"""),
"alapin_clouage_cavalier_e5_1": ("blancs", "Your knight is pinned:|take anyway, or stay put?",
"""[p """ + AL26 + """] [m Nfd7 gaffe] [z d5 1.24 1.2] His knight steps aside. [f !g4d1] [s tag f3 1.2 PINNED] Yours is pinned. Take anyway? [h] [f f3e5] Yes! [m Nxe5 brillant] [x impact] He [m Bxd1] just takes your queen. [f a4d7] Your bishop [m Bxd7+] [x impact] takes, with check! [z d7e8 1.2 1.2] His queen [m Qxd7] takes back, [f e5d7] and your knight [m Nxd7] [x impact] takes his queen: [s tag d7 1.5 +1_PIECE] a piece up! So never fear a pin [p """ + AL26 + """] when"""),
"italienne_fourchette_pion_b4_1": ("blancs", "His knight hits your bishop:|retreat, or check?",
"""[p """ + IT26 + """] [m Na5 gaffe] [z d5 1.24 1.2] His knight hits your bishop. [f !a5c4] [s tag c4 1.2 RETREAT?] Retreat? [h] [f d5f6] No: check! [m Nxf6+ brillant] [x impact] His queen [m Qxf6] takes back. [f c4e6] Now trade [m Bxe6] your bishop. He [m fxe6] takes, [f b2b4] and one little pawn [m b4] [x impact] [f b4a5 b4c5] [s tag b4 1.5 FORK] hits both pieces: a piece up! So never retreat [p """ + IT26 + """] when"""),
"stgeorge_mat_g6_1": ("blancs", "He plays slow:|develop, or sacrifice?",
"""[p """ + SG26 + """] [m c6 gaffe] [z e6 1.24 1.2] He plays slow. [f !b1c3] [s tag c3 1.2 DEVELOP?] Develop? [h] [f c4f7] No: sacrifice! [m Bxf7+ brillant] [x impact] His king [m Kxf7] takes. [f f3e5] Your knight [m Ne5+] [x impact] [z e5e8 1.2 1.2] jumps in: check! He [m Ke8] runs home. [f d1h5] Your queen [m Qh5+] [x impact] checks. He [m g6] blocks, [f h5g6] and the queen [m Qxg6# mat] [x impact] takes: mate! [s tag g6 1.5 CHECKMATE] So punish him [p """ + SG26 + """] when"""),
"bishops_pion_dame_d6_1_fr": ("blancs", "Son pion attaque ta dame :|tu fuis, ou échec ?",
"""[p """ + BO26 + """] [m d6 gaffe] [z d6 1.24 1.2] Son pion attaque ta dame. [f !d6e5] [s tag e5 1.2 FUIR_?] Tu fuis ? [h] [f b5d4] Non : [m Nd4+ brillant] [x impact] échec ! [z d4c6 1.2 1.2] Son roi [m Kd7] doit s'écarter. [f e5e6] Et ta dame [m Qe6# mat] [x impact] arrive : mat ! [s tag e6 1.5 ÉCHEC_ET_MAT] Alors ne fuis jamais [p """ + BO26 + """] quand"""),
"alapin_clouage_cavalier_e5_1_fr": ("blancs", "Ton cavalier est cloué :|tu prends quand même, ou tu restes ?",
"""[p """ + AL26 + """] [m Nfd7 gaffe] [z d5 1.24 1.2] Son cavalier s'écarte. [f !g4d1] [s tag f3 1.2 CLOUÉ] Le tien est cloué. [f f3e5] Tu prends ? [h] [m Nxe5 brillant] [x impact] Oui ! Il [m Bxd1] prend ta dame. [f a4d7] Ton fou [m Bxd7+] [x impact] prend, échec ! [z d7e8 1.2 1.2] Sa dame [m Qxd7] reprend, [f e5d7] et ton cavalier [m Nxd7] [x impact] prend sa dame ! [s tag d7 1.5 +1_PIÈCE] Alors n'aie pas peur du clouage [p """ + AL26 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P26.items()})
QUESTIONS.update({k: v[1] for k, v in _P26.items()})
# 27/12 (Producteur) : file du Scénariste (E1-E4, F1, F2), puzzles Lichess reserve_8 (n° 96, 99, 98, 95), vérifiés python-chess + Stockfish 19
MU27 = "fen:r1bqk2r/1pp2ppp/p1np1n2/2b1p3/8/3P1NP1/PPPNPPBP/R1BQ1RK1_w_kq_-_0_7"
QG27 = "fen:rnb1k2r/ppp2ppp/4p3/3q4/1b1Pn3/2N1PN2/PP3PPP/R1BQKB1R_w_KQkq_-_1_7"
TN27 = "fen:rnbqkb1r/ppp1pp1p/5np1/6N1/8/2NB4/PPP2PPP/R1BQK2R_b_KQkq_-_1_6"
ZB27 = "fen:rnbqk2r/pp4pp/2pbpn2/3p1p2/2PP4/1P1BPN2/P4PPP/RNBQK2R_w_KQkq_-_0_7"
_P27 = {
"zukertort_mustang_f2_1": ("noirs", "His rook steps up:|pin his knight, or sacrifice?",
"""[p """ + MU27 + """] [m Re1 gaffe] [z e3 1.24 1.2] His rook steps up. [f !c8g4] Pin, [s tag f2 1.2 SACRIFICE?] or sacrifice? [h] [f c5f2] Sacrifice! [m Bxf2+ brillant] [x impact] Bishop takes with check, and his king [m Kxf2] takes back. [f f6g4] Knight [m Ng4+] [x impact] check! He [m Kf1] steps aside. [f g4e3] Knight jumps in: [m Ne3+] [x impact] [s tag e3 1.5 FORK] [z e3d1 1.2 1.2] check, and it hits the queen! He [m Kg1] steps back, [f e3d1] and the queen [m Nxd1] [x impact] [s tag d1 1.5 QUEEN_WON] is gone, just like that. So always look [p """ + MU27 + """] when"""),
"qgd_clouage_dame_b3_1": ("noirs", "Your queen is attacked:|take his queen, or check?",
"""[p """ + QG27 + """] [m Qb3 gaffe] [z c3 1.24 1.2] His queen hits yours. [f !b4c3] Take it, [s tag c3 1.2 PINNED] or check? [h] [f d5b3] Take it! [m Qxb3] [x impact] His pawn [m axb3] takes back. [f e4c3] Now your knight [m Nxc3] [x impact] [z c3 1.2 1.2] takes his: it's pinned! [s tag c3 1.5 +1_PIECE] A whole piece up. He [m Bd2] attacks, and it hops away, [m Nd5] safe and sound. So always take first [p """ + QG27 + """] when"""),
"tennison_double_sacrifice_f7_1": ("blancs", "He plays a quiet pawn move:|push yours, or sacrifice your knight?",
"""[p """ + TN27 + """] [m c6 gaffe] [z f6 1.24 1.2] He plays a quiet move. [f !h2h4] Push, [s tag f7 1.2 WEAK] or sacrifice? [h] [f g5f7] Sacrifice! [m Nxf7 brillant] [x impact] His king [m Kxf7] takes. [f d3g6] Bishop [m Bxg6+ brillant] [x impact] check! The pawn [m hxg6] takes back, [f d1d8] and your queen [m Qxd8] [x impact] [s tag d8 1.5 QUEEN_WON] takes the queen, for free! So never relax [p """ + TN27 + """] when"""),
"zukertort_fourchette_a5_1": ("noirs", "Your bishop is attacked:|take his bishop, or check?",
"""[p """ + ZB27 + """] [m Ba3 gaffe] [z c3 1.24 1.2] His bishop hits yours. [f !d8a5] Take it, [s tag d6 1.2 ATTACKED] or check? [h] [f d6a3] Take it! [m Bxa3] [x impact] His knight [m Nxa3] takes back. [f d8a5] Now check! [m Qa5+] [x impact] [s tag a5 1.5 FORK] [z b4 1.2 1.2] King and knight both hang. He [m Qd2] blocks, and your queen [f a5a3] grabs the knight: [m Qxa3] [x impact] [z b3 1.2 1.2] [s tag a3 1.5 +1_PIECE] a whole piece up! So always trade first [p """ + ZB27 + """] when"""),
"zukertort_mustang_f2_1_fr": ("noirs", "Sa tour monte :|tu cloues son cavalier, ou tu sacrifies ?",
"""[p """ + MU27 + """] [m Re1 gaffe] [z e3 1.24 1.2] Sa tour monte. [f !c8g4] Clouer, [s tag f2 1.2 SACRIFICE_?] ou sacrifier ? [h] [f c5f2] Sacrifie ! [m Bxf2+ brillant] [x impact] Échec ! Son roi [m Kxf2] reprend. [f f6g4] Échec [m Ng4+] [x impact] du cavalier ! Il [m Kf1] s'écarte. [f g4e3] Le cavalier saute : [m Ne3+] [x impact] [s tag e3 1.5 FOURCHETTE] [z e3d1 1.2 1.2] échec, et il vise la dame ! Il [m Kg1] recule, [f e3d1] et la dame [m Nxd1] [x impact] [s tag d1 1.5 DAME_GAGNÉE] tombe. Alors regarde toujours [p """ + MU27 + """] quand"""),
"qgd_clouage_dame_b3_1_fr": ("noirs", "Ta dame est attaquée :|tu prends la sienne, ou échec ?",
"""[p """ + QG27 + """] [m Qb3 gaffe] [z c3 1.24 1.2] Sa dame attaque la tienne. [f !b4c3] Tu prends, [s tag c3 1.2 CLOUÉ] ou échec ? [h] [f d5b3] Prends ! [m Qxb3] [x impact] Son pion [m axb3] reprend. [f e4c3] Maintenant ton cavalier [m Nxc3] [x impact] [z c3 1.2 1.2] prend le sien : il est cloué ! [s tag c3 1.5 +1_PIÈCE] Une pièce de plus. Il [m Bd2] attaque, et il s'échappe, [m Nd5] bien tranquille. Alors prends d'abord [p """ + QG27 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P27.items()})
QUESTIONS.update({k: v[1] for k, v in _P27.items()})
# 28/12 (Producteur) : file du Scénariste (E1-E4, F1, F2), puzzles Lichess reserve_9 (n° 104, 102, 101, 105), vérifiés python-chess + Stockfish 19
MA28 = "fen:r1bqkb1r/ppp2ppp/2n1pn2/8/3PP3/3B1N2/PP3PPP/RNBQ1RK1_b_kq_-_4_7"
PI28 = "fen:rnbqkbnr/1pp1pppp/p2p4/8/2B1P3/5N2/PPPP1PPP/RNBQK2R_b_KQkq_-_1_3"
OR28 = "fen:r1b1kb1r/ppp1qppp/2n2n2/8/2B5/1QNpB3/PP3PPP/2KR2NR_b_kq_-_1_9"
BO28 = "fen:rnb1k2r/ppppqppp/5n2/8/2BQP3/8/PPP2PPP/RNB2RK1_b_kq_-_2_7"
_P28 = {
"qgd_marshall_decouverte_d4_1": ("blancs", "He takes your pawn:|take his knight, or check?",
"""[p """ + MA28 + """] [m Nxd4 gaffe] [z d4 1.24 1.2] He takes your pawn. [f !d3b5] Take his knight, [s tag b5 1.2 CHECK?] or check? [h] [f f3d4] Take it! [m Nxd4] [x impact] His queen [m Qxd4] takes back. [f d3b5] Now check! [m Bb5+] [x impact] [s tag d4 1.5 DISCOVERED] [z d4b5 1.2 1.2] [f d1d4] Your queen sees hers. He [m Bd7] blocks. Queen [m Qxd4] [x impact] [s tag d4 1.5 QUEEN_WON] takes queen, just like that! So stay sharp [p """ + MA28 + """] when"""),
"pirc_fou_f7_dame_piegee_1": ("blancs", "His knight blocks his bishop:|sacrifice yours, or push a pawn?",
"""[p """ + PI28 + """] [m Nd7 gaffe] [z f7 1.24 1.2] His knight blocks his bishop. [f !d2d4] Sacrifice yours, [s tag d7 1.2 BLOCKED] [f c4f7] or push? [h] [m Bxf7+ brillant] [x impact] Sacrifice! His king [m Kxf7] takes. [f f3g5] Knight [m Ng5+] [x impact] check! He [m Ke8] steps back. [f g5e6] Knight jumps in: [m Ne6] [s tag d8 1.5 TRAPPED] [z e6d8 1.2 1.2] she's trapped! He [m Ndf6] hopes, [f e6d8] but the knight [m Nxd8] [x impact] [s tag d8 1.5 QUEEN_WON] takes the queen, for free. So watch out [p """ + PI28 + """] when"""),
"orthoschnapp_double_attaque_b7_1": ("blancs", "His bishop hits yours:|take it, or grab a pawn?",
"""[p """ + OR28 + """] [m Be6 gaffe] [z b5 1.24 1.2] His bishop hits yours. [f !c4e6] Take it, [s tag e6 1.2 ATTACKED] or grab a pawn? [h] [f b3b7] Grab it! [m Qxb7] [x impact] [s tag b7 1.5 FORK] [z b7 1.2 1.2] Your queen takes, and hits [f !b7a8] rook [f !b7c6] and knight. His rook [m Rb8] hits her, [f b7c6] but she takes the knight, [m Qxc6+] [x impact] [s tag c6 1.5 +1_PIECE] with check, for free! So never rush [p """ + OR28 + """] when"""),
"bishops_boi_clouage_e4_1": ("blancs", "His queen takes your pawn:|take her, or sacrifice your bishop?",
"""[p """ + BO28 + """] [m Qxe4 gaffe] [z e4 1.24 1.2] His queen takes your pawn. [f !c4f7] Take her, [s tag f7 1.2 SACRIFICE?] or sacrifice? [h] [f d4e4] Take her! [m Qxe4+] [x impact] His knight [m Nxe4] takes back. [f f1e1] Now your rook steps up: [m Re1] [s tag e4 1.5 PINNED] [z e4e1 1.2 1.2] the knight is pinned! He [m O-O] castles, [f e1e4] but your rook [m Rxe4] [x impact] [s tag e4 1.5 +1_PIECE] takes it, for free. So stay calm [p """ + BO28 + """] when"""),
"qgd_marshall_decouverte_d4_1_fr": ("blancs", "Il prend ton pion :|tu prends son cavalier, ou échec ?",
"""[p """ + MA28 + """] [m Nxd4 gaffe] [z d4 1.24 1.2] Il prend ton pion. [f !d3b5] Tu prends, [s tag b5 1.2 ÉCHEC_?] [f f3d4] ou échec ? [h] [m Nxd4] [x impact] Prends ! Sa dame [m Qxd4] reprend. [f d3b5] Maintenant échec ! [m Bb5+] [x impact] [s tag d4 1.5 DÉCOUVERTE] [z d4b5 1.2 1.2] [f d1d4] Ta dame voit la sienne. Il [m Bd7] bloque. Dame [m Qxd4] [x impact] [s tag d4 1.5 DAME_GAGNÉE] prend dame, d'un coup ! Alors reste vigilant [p """ + MA28 + """] quand"""),
"pirc_fou_f7_dame_piegee_1_fr": ("blancs", "Son cavalier bloque son fou :|tu sacrifies le tien, ou tu pousses un pion ?",
"""[p """ + PI28 + """] [m Nd7 gaffe] [z f7 1.24 1.2] Son cavalier bloque son fou. [f !d2d4] Sacrifier, [s tag d7 1.2 BLOQUÉ] [f c4f7] ou pousser ? [h] [m Bxf7+ brillant] [x impact] Sacrifie ! Son roi [m Kxf7] prend. [f f3g5] Échec [m Ng5+] [x impact] du cavalier ! Il [m Ke8] recule. [f g5e6] Ton cavalier saute : [m Ne6] [s tag d8 1.5 PIÉGÉE] [z e6d8 1.2 1.2] sa dame est piégée ! Il [m Ndf6] espère, [f e6d8] mais il prend [m Nxd8] [x impact] [s tag d8 1.5 DAME_GAGNÉE] la dame, gratuit. Alors méfie-toi [p """ + PI28 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P28.items()})
QUESTIONS.update({k: v[1] for k, v in _P28.items()})
# 29/12 (Producteur) : file du Scénariste (E1-E4, F1, F2), puzzles Lichess reserve_10 (n° 110, 109, 111, 106), vérifiés python-chess + Stockfish 19
MO29 = "fen:r1bqk2r/pp2npbp/2n1p1p1/1NP5/3pP3/4BP2/PPPQ2PP/2KR1BNR_b_kq_-_1_9"
IT29 = "fen:r1bqk2r/1pp2pp1/p2p1n1p/2b1p3/2BnP3/P1NPBN1P/1PP2PP1/R2QK2R_w_KQkq_-_3_9"
BL29 = "fen:r2q1rk1/pb1n1ppp/8/1Bb5/8/8/PPPP1PPP/RNBQ1RK1_w_-_-_0_10"
MC29 = "fen:r2qkb1r/pp3ppp/2n1pn2/2p5/2B2P2/2N2Q1P/PPPP2P1/R1B2RK1_w_kq_-_1_10"
_P29 = {
"modern_dame_sacrifice_mat_d8_1": ("blancs", "His pawn takes your bishop:|take it, or sacrifice your queen?",
"""[p """ + MO29 + """] [m dxe3 gaffe] [z e3 1.24 1.2] His pawn takes your bishop. [f !d2e3] Take it, [s tag e3 1.2 TAKE?] [f d2d8] or sacrifice? [h] [m Qxd8+ brillant] [x impact] [z d8 1.15 1.2] Sacrifice! The queen goes. His knight [m Nxd8] takes. [f b5c7] Knight [m Nc7+] [x impact] [s tag c7 1.5 CHECK] check! His king [m Kf8] runs. [f d1d8] Rook [m Rxd8#] [x impact] [s tag d8 1.5 MATE] takes: mate, just like that! So think big [p """ + MO29 + """] when"""),
"italienne_cavalier_a4_pion_fourchette_1": ("noirs", "His knight hits your bishop:|run, or check?",
"""[p """ + IT29 + """] [m Na4 gaffe] [z a4c5 1.24 1.2] His knight hits your bishop. [f !c5b6] Run, [s tag a4 1.2 ATTACKED] [f d4f3] or check? [h] [m Nxf3+] [x impact] [s tag f3 1.5 CHECK] Check! His queen [m Qxf3] takes. [f c5e3] Trade [m Bxe3] bishops! He [m Qxe3] takes. [f b7b5] Now a pawn [m b5] [s tag b5 1.5 FORK] [z b5 1.2 1.2] forks two pieces! He [m d4] ignores it, [f b5a4] and the knight [m bxa4] [x impact] [s tag a4 1.5 +1_PIECE] falls, for free. So check twice [p """ + IT29 + """] when"""),
"blackburne_dame_menace_mat_g5_1": ("noirs", "He pushes a pawn:|check, or swing your queen?",
"""[p """ + BL29 + """] [m b3 gaffe] [z b3g5 1.24 1.2] He pushes a pawn. [f !c5f2] Check, [s tag f2 1.2 CHECK?] [f d8g5] or swing your queen? [h] [m Qg5] [x impact] [s tag g2 1.5 MATE_THREAT] [z g5g2 1.2 1.2] Swing! [f !b7g2] Bishop and queen aim at his king: [f !g5g2] [z g2 1.15 1.0] mate is coming. His queen [m Qf3] blocks. [f b7f3] Bishop [m Bxf3] [x impact] [s tag f3 1.5 QUEEN_WON] takes her, for free! So never relax [p """ + BL29 + """] when"""),
"mcdonnell_fourchette_roi_fou_d4_1": ("noirs", "His pawn hits yours:|take it, or check?",
"""[p """ + MC29 + """] [m f5 gaffe] [z f5e6 1.24 1.2] His pawn hits yours. [f !e6f5] Take it, [s tag f5 1.2 TAKE?] [f d8d4] or check? [h] [m Qd4+] [x impact] [s tag d4 1.5 FORK] Check! [f !d4c4] And the queen hits his bishop too. His king [m Kh1] runs. [f d4c4] Queen takes [m Qxc4] [x impact] [s tag c4 1.5 +1_PIECE] [z c4 1.2 1.2] the bishop, for free! So look for forks [p """ + MC29 + """] when"""),
"modern_dame_sacrifice_mat_d8_1_fr": ("blancs", "Son pion prend ton fou :|tu le prends, ou tu sacrifies ta dame ?",
"""[p """ + MO29 + """] [m dxe3 gaffe] [z e3 1.24 1.2] Son pion prend ton fou. [f !d2e3] Prendre, [s tag e3 1.2 PRENDRE_?] [f d2d8] ou sacrifier ? [h] [m Qxd8+ brillant] [x impact] [z d8 1.15 1.2] Sacrifie ! [f !c6d8] La dame part. Son cavalier [m Nxd8] prend. [f b5c7] Échec [m Nc7+] [x impact] [s tag c7 1.5 ÉCHEC] du cavalier ! Son roi [m Kf8] fuit. [f d1d8] Tour [m Rxd8#] [x impact] [s tag d8 1.5 MAT] prend : mat ! Alors vois grand [p """ + MO29 + """] quand"""),
"italienne_cavalier_a4_pion_fourchette_1_fr": ("noirs", "Son cavalier attaque ton fou :|tu fuis, ou échec ?",
"""[p """ + IT29 + """] [m Na4 gaffe] [z a4c5 1.24 1.2] Son cavalier attaque ton fou. [f !c5b6] Tu fuis, [s tag a4 1.2 ATTAQUÉ] [f d4f3] ou échec ? [h] [m Nxf3+] [x impact] [s tag f3 1.5 ÉCHEC] Échec ! Sa dame [m Qxf3] prend. [f c5e3] Échange [m Bxe3] les fous ! Il [m Qxe3] reprend. [f b7b5] Un pion [m b5] [s tag b5 1.5 FOURCHETTE] [z b5 1.2 1.2] fourchette deux pièces ! Il [m d4] l'ignore, [f b5a4] et le cavalier [m bxa4] [x impact] [s tag a4 1.5 +1_PIÈCE] tombe, gratuit. Alors vérifie deux fois [p """ + IT29 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P29.items()})
QUESTIONS.update({k: v[1] for k, v in _P29.items()})
# 30/12 (Producteur) : file du Scénariste (E1-E4, F1, F2), puzzles Lichess reserve_11 (n° 114, 108, 112, 115), vérifiés python-chess + Stockfish 19
SI30 = "fen:r1bqk2r/1p1p1ppp/p1nQ1n2/4p1B1/2B1P3/8/PPP2PPP/RN2K2R_b_KQkq_-_2_9"
BE30 = "fen:r1bqk2r/ppp2ppp/2p5/2b1N3/4n3/8/PPPP1PPP/RNBQ1RK1_w_kq_-_1_7"
CA30 = "fen:rn1qkbnr/pp3ppp/4p3/3p4/6b1/2P2N2/PP1PBPPP/RNBQ1RK1_b_kq_-_0_6"
CB30 = "fen:rnbqkb1r/pp2pppp/2p2n2/6N1/8/2NB4/PPP2PPP/R1BQK2R_b_KQkq_-_2_6"
_P30 = {
"sicilienne_deux_dames_f7_1": ("blancs", "His knight hits your queen:|take his queen, or sacrifice?",
"""[p """ + SI30 + """] [m Nxe4 gaffe] [z e4d6 1.24 1.2] His knight hits your queen. [f !g5d8] Take his, [s tag d8 1.2 TAKE?] [f c4f7] or sacrifice? [h] [m Bxf7+ brillant] [x impact] [s tag f7 1.5 CHECK] Sacrifice! Bishop takes, with check. [f !e8f7] His king [m Kxf7] takes. [f d6d5] Queen [m Qd5+] [x impact] [s tag d5 1.5 CHECK] check! His king [m Ke8] steps back. [f g5d8] Bishop takes [m Bxd8] [x impact] [s tag d8 1.5 QUEEN_WON] [z d8 1.2 1.2] the queen. So never panic [p """ + SI30 + """] when"""),
"berlin_double_sacrifice_f2_1": ("noirs", "His pawn hits your knight:|run, or sacrifice?",
"""[p """ + BE30 + """] [m d3 gaffe] [z d3f2 1.24 1.2] His pawn hits your knight. [f !e4f6] Run, [s tag e4 1.2 ATTACKED] [f e4f2] or sacrifice? [h] [m Nxf2 brillant] [x impact] [s tag f2 1.5 FORK] Sacrifice! Knight takes, forking two! [f !f1f2] His rook [m Rxf2] takes. [f c5f2] Bishop takes [m Bxf2+] [x impact] [s tag f2 1.5 CHECK] the rook, check! His king [m Kxf2] takes. [f d8d4] Queen [m Qd4+] [x impact] [s tag d4 1.5 FORK] [z d4e5 1.2 1.2] check! His king [m Kf1] steps back. [f d4e5] Queen takes [m Qxe5] [x impact] [s tag e5 1.5 +1_PIECE] the knight. So never relax [p """ + BE30 + """] when"""),
"carokann_fou_pendu_a4_1": ("blancs", "He moves his bishop:|hit the other one, or check?",
"""[p """ + CA30 + """] [m Bd6 gaffe] [z d6g4 1.24 1.2] He moves his bishop. [f !h2h3] Hit the other one, [s tag g4 1.2 CHASE?] [f d1a4] or check? [h] [m Qa4+] [x impact] [s tag a4 1.5 CHECK] Check! [f !a4g4] And the queen sees his bishop too. His king [m Kf8] runs. [f a4g4] Queen takes [m Qxg4] [x impact] [s tag g4 1.5 +1_PIECE] [z g4 1.2 1.2] the bishop, for free! So never rush [p """ + CA30 + """] when"""),
"carokann_decouverte_f7_1": ("blancs", "His pawn hits your knight:|run, or fork?",
"""[p """ + CB30 + """] [m h6 gaffe] [z g5h6 1.24 1.2] His pawn hits your knight. [f !g5f3] Run, [s tag g5 1.2 ATTACKED] [f g5f7] or fork? [h] [m Nxf7 brillant] [x impact] [s tag f7 1.5 FORK] Fork! The knight takes. [f !e8f7] His king [m Kxf7] takes. [f d3g6] Bishop [m Bg6+] [x impact] [s tag g6 1.5 CHECK] check! King [m Kxg6] takes again. [f d1d8] Queen takes [m Qxd8] [x impact] [s tag d8 1.5 QUEEN_WON] [z d8 1.2 1.2] the queen, for free! So never fear [p """ + CB30 + """] when"""),
"sicilienne_deux_dames_f7_1_fr": ("blancs", "Son cavalier attaque ta dame :|prends la sienne, ou sacrifie ?",
"""[p """ + SI30 + """] [m Nxe4 gaffe] [z e4d6 1.24 1.2] Son cavalier attaque ta dame. [f !g5d8] Prends la sienne, [s tag d8 1.2 PRENDRE_?] [f c4f7] ou sacrifie ? [h] [m Bxf7+ brillant] [x impact] [s tag f7 1.5 ÉCHEC] Sacrifice du fou ! [f !e8f7] Son roi [m Kxf7] prend. [f d6d5] Échec [m Qd5+] [x impact] [s tag d5 1.5 ÉCHEC] de la dame ! Son roi [m Ke8] recule. [f g5d8] Le fou prend [m Bxd8] [x impact] [s tag d8 1.5 DAME_GAGNÉE] [z d8 1.2 1.2] la dame. Alors ne panique jamais [p """ + SI30 + """] quand"""),
"berlin_double_sacrifice_f2_1_fr": ("noirs", "Son pion attaque ton cavalier :|fuis, ou sacrifie ?",
"""[p """ + BE30 + """] [m d3 gaffe] [z d3f2 1.24 1.2] Son pion attaque ton cavalier. [f !e4f6] Fuis, [s tag e4 1.2 ATTAQUÉ] [f e4f2] ou sacrifie ? [h] [m Nxf2 brillant] [x impact] [s tag f2 1.5 FOURCHETTE] Fourchette ! [f !f1f2] La tour [m Rxf2] prend, [f c5f2] le fou [m Bxf2+] [x impact] [s tag f2 1.5 ÉCHEC] reprend, échec ! [f !g1f2] Le roi [m Kxf2] prend. [f d8d4] Échec [m Qd4+] [x impact] [s tag d4 1.5 FOURCHETTE] [z d4e5 1.2 1.2] de la dame ! Le roi [m Kf1] recule, [f d4e5] et la dame [m Qxe5] [x impact] [s tag e5 1.5 +1_PIÈCE] prend le cavalier. Alors ne lâche rien [p """ + BE30 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P30.items()})
QUESTIONS.update({k: v[1] for k, v in _P30.items()})
# 31/12 (Producteur) : file du Scénariste (E1-E4, F1, F2), puzzles Lichess y01Tm, zs9L1, gakze, yJL4I, vérifiés python-chess + Stockfish 19
LO31 = "fen:2rq1rk1/pb3ppp/1pnbpn2/2ppN3/3P1B2/2PBPN2/PP3PPP/2RQ1RK1_b_-_-_6_11"
CO31 = "fen:r2qkb1r/ppp2ppp/2n5/4p3/6b1/2N2N1P/PPPP1PP1/R1BQR1K1_b_kq_-_0_9"
FR31 = "fen:rn1qkb1r/pb2nppp/1p2p3/2ppP3/3P4/2PB1N2/PP3PPP/RNBQ1RK1_b_kq_-_0_7"
NI31 = "fen:r2qk1nr/pp2ppbp/2b3p1/2p5/3P1P2/1P3N2/PBPP2PP/RN1QK2R_w_KQkq_-_1_9"
_P31 = {
"london_grec_h7_dame_1": ("blancs", "His knight hits your bishop:|step back, or sacrifice?",
"""[p """ + LO31 + """] [m Nh5 gaffe] [z f4h5 1.24 1.2] His knight hits your bishop. [f !f4g3] Step back, [s tag f4 1.2 ATTACKED] [f d3h7] or sacrifice? [h] [m Bxh7+ brillant] [x impact] [s tag h7 1.5 CHECK] Sacrifice! With check! His king [m Kxh7] takes. [f f3g5] Knight [m Ng5+] [x impact] [s tag g5 1.5 CHECK] check! His queen [m Qxg5] takes. [f f4g5] Bishop takes [m Bxg5] [x impact] [s tag g5 1.5 QUEEN_WON] [z g5 1.2 1.2] the queen. So never back down [p """ + LO31 + """] when"""),
"cozio_fou_cloue_nxe5_1": ("blancs", "He keeps the pin:|push a pawn, or jump?",
"""[p """ + CO31 + """] [m Bh5 gaffe] [z f3h5 1.24 1.2] His bishop keeps the pin. [f !g2g4] Push a pawn, [s tag f3 1.2 PINNED] [f f3e5] or jump? [h] [m Nxe5 brillant] [x impact] [s tag e5 1.5 QUEEN_SAC] Jump! He takes [m Bxd1] your queen. [f e5c6] Knight takes, [m Nxc6+] [x impact] [s tag e8 1.5 DISCOVERED] discovered check! His king [m Kd7] steps up. [f c6d8] Knight takes [m Nxd8] [x impact] [s tag d8 1.5 QUEEN_WON] the queen. Rook [m Rxd8] takes, [f c3d1] and the knight takes [m Nxd1] [x impact] [s tag d1 1.5 +1_PIECE] [z d1 1.2 1.2] the bishop. So never freeze [p """ + CO31 + """] when"""),
"francaise_fou_a6_fourchette_1": ("blancs", "His bishop hits yours:|take it, or check?",
"""[p """ + FR31 + """] [m Ba6 gaffe] [z d3a6 1.24 1.2] His bishop hits yours. [f !d1a4] Take it, [s tag d3 1.2 ATTACKED] [f d3a6] or check? [h] [m Bxa6] [x impact] Take! He takes [m Nxa6] back. [f d1a4] Queen [m Qa4+] [x impact] [s tag a6 1.5 FORK] check, and it's a fork! His queen [m Qd7] blocks. [f a4a6] Queen takes [m Qxa6] [x impact] [s tag a6 1.5 +1_PIECE] [z a6 1.2 1.2] the knight, for free! So don't flinch [p """ + FR31 + """] when"""),
"nimzo_larsen_roque_intermezzo_1": ("noirs", "He castles:|take his knight, or check?",
"""[p """ + NI31 + """] [m O-O gaffe] [z c6f3 1.24 1.2] He castles. [f !g7d4] Take his knight, [s tag f3 1.2 TAKE?] [f c6f3] or check? [h] [m Bxf3] [x impact] Take! He takes [m Qxf3] back. [f g7d4] Now [m Bxd4+] [x impact] [s tag d4 1.5 CHECK] check! He [m Bxd4] takes, [f d8d4] and the queen [m Qxd4+] [x impact] [s tag d4 1.5 FORK] takes, with check! His king [m Kh1] hides. [f d4a1] The queen takes [m Qxa1] [x impact] [s tag a1 1.5 +1_ROOK] [z a1 1.2 1.2] the rook! So watch out [p """ + NI31 + """] when"""),
"london_grec_h7_dame_1_fr": ("blancs", "Son cavalier attaque ton fou :|fuir, ou sacrifier ?",
"""[p """ + LO31 + """] [m Nh5 gaffe] [z f4h5 1.24 1.2] Son cavalier attaque ton fou. [f !f4g3] Fuir, [s tag f4 1.2 ATTAQUÉ] [f d3h7] ou sacrifier ? [h] [m Bxh7+ brillant] [x impact] [s tag h7 1.5 ÉCHEC] Sacrifie ! Échec ! Son roi [m Kxh7] prend. [f f3g5] Échec [m Ng5+] [x impact] [s tag g5 1.5 ÉCHEC] du cavalier ! Sa dame [m Qxg5] prend. [f f4g5] Le fou prend [m Bxg5] [x impact] [s tag g5 1.5 DAME_GAGNÉE] [z g5 1.2 1.2] la dame. Alors ne recule jamais [p """ + LO31 + """] quand"""),
"cozio_fou_cloue_nxe5_1_fr": ("blancs", "Il garde le clouage :|tu pousses un pion, ou tu sautes ?",
"""[p """ + CO31 + """] [m Bh5 gaffe] [z f3h5 1.24 1.2] Son fou garde le clouage. [f !g2g4] Tu pousses un pion, [s tag f3 1.2 CLOUÉ] [f f3e5] ou tu sautes ? [h] [m Nxe5 brillant] [x impact] [s tag e5 1.5 DAME_SACRIFIÉE] Saute ! Il prend [m Bxd1] ta dame. [f e5c6] Le cavalier prend, [m Nxc6+] [x impact] [s tag e8 1.5 DÉCOUVERTE] échec à la découverte ! Son roi [m Kd7] monte. [f c6d8] Le cavalier prend [m Nxd8] [x impact] [s tag d8 1.5 DAME_GAGNÉE] la dame. La tour [m Rxd8] reprend, [f c3d1] et le cavalier prend [m Nxd1] [x impact] [s tag d1 1.5 +1_PIÈCE] [z d1 1.2 1.2] le fou. Alors ne te fige jamais [p """ + CO31 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P31.items()})
QUESTIONS.update({k: v[1] for k, v in _P31.items()})
# 1/1 (Producteur) : file du Scénariste (E1-E3, F1, F2) + E4 écrite par le Producteur (reserve_14, puzzle fV5lT), vérifiés python-chess + Stockfish 19
HO01 = "fen:rnbqk1nr/pp3ppp/3bp3/2ppN3/3P1B2/4P3/PPP2PPP/RN1QKB1R_b_KQkq_-_3_5"
QG01 = "fen:rnbq1rk1/pp3ppp/2p2n2/3p2B1/3P4/P1P1P3/5PPP/R2QKBNR_w_KQ_-_1_9"
SC01 = "fen:rn1qkb1r/pp1bpppp/5n2/1B1p4/8/2NP4/PPP2PPP/R1BQK1NR_w_KQkq_-_2_7"
SM01 = "fen:r1bqkbnr/pp1p1ppp/2n1p3/8/4PB2/2N2N2/PP3PPP/R2QKB1R_b_KQkq_-_3_6"
_P01 = {
"horwitz_pion_f6_dame_h5_1": ("blancs", "His pawn hits your knight:|run, or check?",
"""[p """ + HO01 + """] [m f6 gaffe] [z f7f6 1.24 1.2] His pawn hits your knight. [f !e5f3] Do you run, [s tag e5 1.2 ATTACKED] [f d1h5] or check? [h] [m Qh5+] [x impact] [s tag h5 1.5 CHECK] Check! He has to [m g6] block. [f e5g6] Knight [m Nxg6 brillant] [x impact] [s tag g6 1.5 SACRIFICE] sacrifice! He takes [m hxg6] it. [f h5h8] Queen takes [m Qxh8] [x impact] [s tag h8 1.5 ROOK_WON] [z h8 1.2 1.2] the rook, for free! So check before you run [p """ + HO01 + """] when"""),
"qgd_echange_c4_diagonale_1": ("noirs", "He pushes a pawn:|take it, or check?",
"""[p """ + QG01 + """] [m c4 gaffe] [z c3c4 1.24 1.2] He pushes a pawn. [f !d5c4] Take it, [s tag f6 1.2 PINNED] [f d8a5] or check? [h] [m Qa5+] [x impact] [s tag e1 1.5 CHECK] Check! His queen [m Qd2] blocks. Queens [m Qxd2+] [s tag d2 1.5 QUEENS_TRADE] trade. He [m Kxd2] takes. [f f6e4] Knight [m Ne4+] [x impact] [s tag e4 1.5 FORK] check, a fork! His king [m Ke1] runs. [f e4g5] Knight takes [m Nxg5] [x impact] [s tag g5 1.5 +1_PIECE] [z g5 1.2 1.2] the bishop. So watch out [p """ + QG01 + """] when"""),
"scandinave_fou_f4_clouage_1": ("noirs", "He ignores your bishop:|take it, or pin his knight?",
"""[p """ + SC01 + """] [m Bf4 gaffe] [z c1f4 1.24 1.2] He ignores your bishop. [f !d8a5] Take, [s tag b5 1.2 ATTACKED] [f d7b5] or pin the knight? [h] [m Bxb5] [x impact] Take! He takes [m Nxb5] back. [f d8a5] Queen [m Qa5+] [x impact] [s tag a5 1.5 FORK] check, a fork! He [m Nc3] blocks. [f d5d4] Pawn [m d4] [s tag c3 1.5 PINNED] attacks, pinned! He [m Bd2] guards. [f d4c3] Pawn takes [m dxc3] [x impact] [s tag c3 1.5 +1_PIECE] [z c3 1.2 1.2] the knight! So think twice [p """ + SC01 + """] when"""),
"smith_morra_cavalier_e7_fourchette_1": ("blancs", "His knight blocks his bishop:|develop, or jump?",
"""[p """ + SM01 + """] [m Nge7 gaffe] [z g8e7 1.24 1.2] His knight blocks his bishop. [f !f1c4] Develop, [s tag f8 1.2 BLOCKED] [f c3b5] or jump? [h] [m Nb5] [x impact] Jump! [f !b5d6] [s tag d6 1.5 MATE_THREAT] Mate is coming. He [m Ng6] frees the bishop. [f b5c7] Knight [m Nc7+] [x impact] [s tag c7 1.5 FORK] check, a fork! Queen [m Qxc7] takes. [f f4c7] Bishop takes [m Bxc7] [x impact] [s tag c7 1.5 QUEEN_WON] [z c7 1.2 1.2] the queen! So never relax [p """ + SM01 + """] when"""),
"horwitz_pion_f6_dame_h5_1_fr": ("blancs", "Son pion attaque ton cavalier :|tu fuis, ou échec ?",
"""[p """ + HO01 + """] [m f6 gaffe] [z f7f6 1.24 1.2] Son pion attaque ton cavalier. [f !e5f3] Fuir, [s tag e5 1.2 ATTAQUÉ] [f d1h5] ou échec ? [h] [m Qh5+] [x impact] [s tag h5 1.5 ÉCHEC] Échec ! Il se [m g6] couvre. [f e5g6] Sacrifice [m Nxg6 brillant] [x impact] [s tag g6 1.5 SACRIFICE] du cavalier ! Il [m hxg6] prend. [f h5h8] La dame prend [m Qxh8] [x impact] [s tag h8 1.5 TOUR_GAGNÉE] [z h8 1.2 1.2] la tour ! Alors, échec d'abord [p """ + HO01 + """] quand"""),
"qgd_echange_c4_diagonale_1_fr": ("noirs", "Il pousse un pion :|tu le prends, ou échec ?",
"""[p """ + QG01 + """] [m c4 gaffe] [z c3c4 1.24 1.2] Il pousse un pion. [f !d5c4] Tu le prends, [s tag f6 1.2 CLOUÉ] [f d8a5] ou échec ? [h] [m Qa5+] [x impact] [s tag e1 1.5 ÉCHEC] Échec ! Sa dame [m Qd2] se couvre. Les dames [m Qxd2+] [s tag d2 1.5 ÉCHANGE] s'échangent. Il [m Kxd2] reprend. [f f6e4] Échec du cavalier, [m Ne4+] [x impact] [s tag e4 1.5 FOURCHETTE] fourchette ! Son roi [m Ke1] fuit, [f e4g5] et le cavalier prend [m Nxg5] [x impact] [s tag g5 1.5 +1_PIÈCE] [z g5 1.2 1.2] le fou. Attention [p """ + QG01 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P01.items()})
QUESTIONS.update({k: v[1] for k, v in _P01.items()})
# 2/1 (Producteur) : file du Scénariste (E1 Boden, F1, F2 jumeau Smith-Morra) + E2/E3 écrites par le Producteur (reserve_15 n° 132 LUjSH, n° 133 OdEFL), vérifiés python-chess + Stockfish 19
BO02 = "fen:r1b1qk1r/ppppb3/2n2npp/4P3/2Bp1Q1P/8/PPP2PP1/RNB1K2R_b_KQ_-_1_11"
RL02 = "fen:r1bq1rk1/2ppnpbp/p1n3p1/1p4B1/3NP3/1BP5/PP3PPP/RN1Q1RK1_b_-_-_3_10"
FB02 = "fen:r1b1kb1r/ppp2ppp/2n1pn2/q7/3P1P2/2N2N2/PPPB2PP/R2QKB1R_b_KQkq_-_4_7"
_P02 = {
"scotch_boden_dame_h6_1": ("blancs", "His knight eyes a fork:|guard, or sacrifice?",
"""[p """ + BO02 + """] [m Nb4 gaffe] [z c6b4 1.24 1.2] His knight eyes a fork. [f !b4c2] [s tag c2 1.2 FORK_THREAT] Guard, [f f4h6] or sacrifice? [h] [m Qxh6+ brillant] [x impact] [s tag h6 1.5 CHECK] Queen sacrifice! He [m Rxh6] has to take it. [f c1h6] Now the bishop [m Bxh6#] [x impact] [s tag h6 1.5 MATE] [z h6 1.2 1.2] swings in. Mate! So when a knight jumps, [p """ + BO02 + """] and"""),
"ruy_morphy_fou_g5_nxc6_1": ("blancs", "He hits your bishop:|retreat, or take?",
"""[p """ + RL02 + """] [m h6 gaffe] [z g5h6 1.24 1.2] He hits your bishop. [f !g5h4] Retreat, [s tag g5 1.2 ATTACKED] [f d4c6] or take? [h] [m Nxc6] [x impact] Take the knight! [s tag d8 1.5 QUEEN_HIT] His queen is hit. He [m dxc6] takes back. [f d1d8] Queens [m Qxd8] [x impact] trade. He [m Rxd8] takes. [f g5e7] And the bishop [m Bxe7] [x impact] [s tag e7 1.5 +1_PIECE] [z e7 1.2 1.2] grabs the knight! So don't just run [p """ + RL02 + """] when"""),
"francaise_dame_b6_piegee_a4_1": ("blancs", "His queen hits two pawns:|defend, or trap her?",
"""[p """ + FB02 + """] [m Qb6 gaffe] [z a5b6 1.24 1.2] His queen hits two pawns. [f !b6d4] Defend, [s tag b2 1.2 ATTACKED] [f c3a4] or trap her? [h] [m Na4] [x impact] [s tag b6 1.5 TRAPPED] Trap her! [f !b6a5] Every square is covered. No way out! She [m Qxd4] grabs a pawn. [f f3d4] And the knight [m Nxd4] [x impact] [s tag d4 1.5 QUEEN_WON] [z d4 1.2 1.2] takes the queen! So stay calm [p """ + FB02 + """] when"""),
"scotch_boden_dame_h6_1_fr": ("blancs", "Son cavalier menace une fourchette :|protéger, ou sacrifier ?",
"""[p """ + BO02 + """] [m Nb4 gaffe] [z c6b4 1.24 1.2] Son cavalier menace une fourchette. [f !b4c2] [s tag c2 1.2 MENACE] Protéger, [f f4h6] ou sacrifier ? [h] [m Qxh6+ brillant] [x impact] [s tag h6 1.5 ÉCHEC] Sacrifice de dame ! Il [m Rxh6] doit prendre. [f c1h6] Et le fou [m Bxh6#] [x impact] [s tag h6 1.5 MAT] [z h6 1.2 1.2] fait mat ! Alors quand un cavalier saute, [p """ + BO02 + """] et"""),
"smith_morra_cavalier_e7_fourchette_1_fr": ("blancs", "Son cavalier bloque son fou :|tu développes, ou tu sautes ?",
"""[p """ + SM01 + """] [m Nge7 gaffe] [z g8e7 1.24 1.2] Son cavalier bloque son fou. [f !f1c4] Tu développes, [s tag f8 1.2 BLOQUÉ] [f c3b5] ou tu sautes ? [h] [m Nb5] [x impact] Saute ! [f !b5d6] [s tag d6 1.5 MAT_EN_VUE] Le mat arrive. Il [m Ng6] libère son fou. [f b5c7] Échec du cavalier, [m Nc7+] [x impact] [s tag c7 1.5 FOURCHETTE] fourchette ! La dame [m Qxc7] prend. [f f4c7] Le fou prend [m Bxc7] [x impact] [s tag c7 1.5 DAME_GAGNÉE] [z c7 1.2 1.2] la dame ! Alors ne te relâche jamais [p """ + SM01 + """] quand"""),
}
PERSO.update({k: {"cote": c, "sous_titres": "phrase", "hook": h, "script": sc, "voix": _lu(sc)} for k, (c, h, sc) in _P02.items()})
QUESTIONS.update({k: v[1] for k, v in _P02.items()})

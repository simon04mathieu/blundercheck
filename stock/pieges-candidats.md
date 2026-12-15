# Pièges candidats (réserve du Scénariste)

*Généré le 15/12/2026 par `outils/chercher_pieges.py` (puzzles Lichess, CC0) : pièges d'ouverture à mat où de vrais joueurs
tombent souvent (puzzle classé 1400-2100, idéal ≈ 1750 ; mat en 3 à 5+ **ou gain d'une pièce**, 3 à 8 coups par camp ; réserve cumulée, jamais écrasée). Ligne vérifiée python-chess + Stockfish 1 s. « Déjà fait » = d'après `marketing/deja-fait.md`.
**Variété (Simon, 31/10)** : au plus 1 piège par motif + pièce finale, au plus 1 sacrifice de dame par recherche (Simon, 3/11) ; le Scénariste ne répète pas le motif ni la pièce qui mate de la veille.
Le Scénariste prend d'abord les « non » ; « fr » seul = jumeau EN possible, et inversement.*

| # | Ouverture | Parties réelles | Note moy. | Type | Motif | Pièce finale | Sac. dame | Héros | Gaffe (coup juste) | Ligne | Déjà fait |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Sicilian Defense Accelerated Dragon | 4 | 1693 | gain | trappedPiece | gain | non | blancs | d5?? (Nxe4) | `e4 c5 Nc3 Nc6 Nf3 g6 d4 cxd4 Nxd4 Bg7 Be3 Nf6 Bc4 Qb6 Nb3 Qb4 Bd3 d5 Bc5 Qxc3+ bxc3` | non |
| 2 | Ruy Lopez Schliemann Defense | 4 | 1918 | gain | attraction | gain | non | noirs | Nc4?? (Bxf6) | `e4 e5 Nf3 Nc6 Bb5 f5 O-O fxe4 Bxc6 dxc6 Nxe5 Nf6 d4 Bd6 Bg5 O-O Nc3 Qe8 Nc4 Bxh2+ Kxh2 Ng4+ Kg1 Qh5` | non |
| 3 | Russian Game Other variations | 3 | 1307 | gain | fork | gain | non | blancs | c5?? (d5) | `e4 e5 Nf3 Nf6 Nxe5 d6 Nf3 Nxe4 c3 c5 Qa4+ Nc6 Qxe4+` | non |
| 4 | Scandinavian Defense Main Line | 3 | 1646 | gain | clearance | gain | non | blancs | Qa4?? (c5) | `e4 d5 exd5 Qxd5 Nc3 Qa5 b4 Qxb4 Nb5 Na6 Ba3 Qa5 Qh5 Qa4 Nd6+ exd6 Bb5+` | non |
| 5 | Alekhine Defense Modern Variation | 3 | 1689 | mat en 2 | sacrifice | pion | oui | blancs | h6?? (Qe8) | `e4 Nf6 e5 Nd5 d4 d6 Nf3 Bf5 Bc4 Nb6 Bxf7+ Kxf7 Ng5+ Kg8 e6 Bg6 Qf3 h6 Qf7+ Bxf7 exf7#` | en |
| 6 | Englund Gambit Complex Englund Gambit | 3 | 1352 | mat en 2 | smotheredMate | cavalier | oui | noirs | Nb5?? (h3) | `d4 Nc6 Nf3 e5 dxe5 Qe7 e4 Nxe5 Nxe5 Qxe5 Bd3 Bc5 O-O Nf6 Kh1 d6 f4 Qd4 Nc3 Ng4 Nb5 Qg1+ Rxg1 Nf2#` | non |
| 7 | Indian Defense Other variations | 2 | 1716 | gain | discoveredAttack | gain | non | blancs | e5?? (h6) | `d4 Nf6 Nc3 g6 e4 Bg7 Bg5 d6 Qd2 e5 dxe5 dxe5 Qxd8+` | non |
| 8 | Queens Pawn Game Krause Variation | 2 | 1385 | mat en 2 | autre | dame | non | noirs | Bxf6?? (Qe2) | `d4 d5 Nf3 c5 dxc5 e6 Bg5 Nf6 e4 Bxc5 exd5 Qb6 Bxf6 Bxf2+ Kd2 Qe3#` | non |
| 9 | Sicilian Defense Open (piège composé par le Producteur, 3/11) | composé | — | gain | intermezzo (échec intermédiaire) | gain | non | blancs | Nxe4?? (g6 / a6 (Najdorf, Dragon)) | `e4 c5 Nf3 d6 d4 cxd4 Nxd4 Nf6 Nc3 Nxe4 Nxe4 d5 Bb5+ Bd7 Bxd7+ Nxd7 Ng3` | non |
| 10 | Sicilian Defense Marshall Gambit | 4 | 1493 | gain | clearance | gain | non | blancs | O-O?? (Bd7) | `fen:r1bqk2r/1p2nppp/p1n1p3/2bpP3/8/2NB1N2/PPP2PPP/R1BQ1RK1_b_kq_-_3_8 O-O Bxh7+ Kxh7 Ng5+ Kg8 Qh5` | non |
| 11 | Scotch Game Other variations | 4 | 1401 | gain | discoveredAttack | gain | non | noirs | O-O?? (Bxf6) | `fen:r1bqk2r/pp2bppp/3p1n2/3Bp1B1/4P3/5N2/PPP2PPP/R2QK2R_w_KQkq_-_1_10 O-O Nxd5 Qxd5 Bxg5 Nxg5 Qxg5` | non |
| 12 | Sicilian Defense Old Sicilian | 4 | 1776 | gain | pin | gain | oui | blancs | Nfd7?? (Bd7) | `fen:r2qkb1r/pp2pppp/3p1n2/1Bp1n3/4P1b1/2P2N2/PP1P1PPP/RNBQR1K1_b_kq_-_2_7 Nfd7 Nxe5 Bxd1 Bxd7+ Qxd7 Nxd7` | non |
| 13 | Ruy Lopez Schliemann Defense | 4 | 1917 | gain | attraction | gain | non | noirs | Nc4?? (Bxf6) | `fen:r1b1qrk1/ppp3pp/2pb1n2/4N1B1/3Pp3/2N5/PPP2PPP/R2Q1RK1_w_-_-_5_10 Nc4 Bxh2+ Kxh2 Ng4+ Kg1 Qh5` | en |
| 14 | Sicilian Defense Smith-Morra Gambit | 3 | 1534 | gain | fork | gain | non | blancs | a6?? (e5) | `fen:r1bqkbnr/pp1p1ppp/2n1p3/1N6/4PB2/8/PP3PPP/R2QKBNR_b_KQkq_-_3_6 a6 Nc7+ Qxc7 Bxc7 Bb4+ Ke2` | non |
| 15 | Horwitz Defense Other variations | 3 | 1279 | gain | trappedPiece | gain | non | blancs | f6?? (Be7) | `fen:rn1qk1nr/pbpp1ppp/1p1bp3/4N3/3P1B2/4P3/PPP2PPP/RN1QKB1R_b_KQkq_-_2_5 f6 Qh5+ g6 Nxg6 hxg6 Qxh8` | non |
| 16 | Petrovs Defense Damiano Variation | 3 | 1841 | mat en 3 | sacrifice | dame | non | noirs | Kh1?? (Rf2) | `fen:rnb1k2r/ppp2ppp/5q2/2bpN3/4nP2/3B4/PPPP2PP/RNBQ1RK1_w_kq_-_1_7 Kh1 Ng3+ hxg3 Qh6+ Qh5 Qxh5#` | non |
| 17 | Nimzo-Indian Defense Leningrad Variation | 3 | 1052 | gain | deflection | gain | non | noirs | Bxf6?? (Bd2) | `fen:rnb1k2r/pp1p1ppp/4pn2/q5B1/1bPN4/2N5/PP2PPPP/R2QKB1R_w_KQkq_-_1_7 Bxf6 Bxc3+ bxc3 Qxc3+ Qd2 Qxa1+` | non |
| 18 | Queens Gambit Declined Albin Countergambit | 2 | 1642 | mat en 3 | autre | dame | non | noirs | h3?? (Nb3) | `fen:r2qk2r/ppp1bppp/2n4n/4P3/1PPp1Pb1/P4N2/3NP1PP/R1BQKB1R_w_KQkq_-_1_9 h3 Bh4+ Nxh4 Qxh4+ g3 Qxg3#` | non |
| 19 | Vienna Game Stanley Variation | 2 | 1741 | mat en 3 | deflection | dame | non | noirs | Qxh8?? (c3) | `fen:r1b1k1nr/pppp1pQ1/8/2bNp2p/2BnP2q/7N/PPPP2PP/R1BK3R_w_kq_-_3_9 Qxh8 Qg4+ Ke1 Nxc2+ Kf1 Qd1#` | non |
| 20 | Bishops Opening Other variations | 2 | 1874 | mat en 3 | enPassant | dame | non | blancs | Kg8?? (Ke8) | `fen:r1bq1b1r/pppp1kpp/2n5/4P1N1/6n1/2Pp4/PP3PPP/RNBQK2R_b_KQ_-_2_8 Kg8 Qb3+ d5 exd6+ Be6 Qxe6#` | non |
| 21 | French Defense Exchange Variation | 5 | 1747 | gain | trappedPiece | gain | non | blancs | Nc6?? (c5) | `fen:rnb1kb1r/ppp2ppp/1q2pn2/8/3P4/2N2N2/PPPB1PPP/1R1QKB1R_b_Kkq_-_7_7 Nc6 Na4 Qxd4 Nxd4` | non |
| 22 | Italian Game Giuoco Piano | 3 | 1707 | gain | discoveredAttack | gain | non | noirs | Na4?? (a4) | `fen:r1bq1rk1/1pp2pp1/p2p1n1p/2b1p3/2BnP3/2NPBN1P/PPP2PP1/R2QR1K1_w_-_-_2_10 Na4 Nxf3+ Qxf3 Bxe3 Qxe3 b5` | non |
| 23 | Sicilian Defense Nyezhmetdinov-Rossolimo Attack | 3 | 1880 | gain | attraction | gain | oui | blancs | Qb6?? (Qc8) | `fen:r2qk1nr/p3ppbp/b1pp2p1/8/Q2PP3/2N2N2/PP3PPP/R1B1K2R_b_KQkq_-_3_9 Qb6 Nd5 Qb7 Qxa6 Qxa6 Nc7+ Kd8 Nxa6` | non |
| 24 | Modern Defense Other variations | 3 | 1735 | gain | fork | gain | non | blancs | Ba6?? (a5) | `fen:rnbqk2r/p1p1npbp/1p2p1p1/3p4/3P1P2/2PBPN2/PP4PP/RNBQ1RK1_b_kq_-_0_7 Ba6 Bxa6 Nxa6 Qa4+ Qd7 Qxa6` | non |
| 25 | French Defense Winawer Variation | 3 | 1579 | gain | clearance | gain | non | blancs | Nbc6?? (h6) | `fen:rnbq1rk1/pp2nppp/4p3/2ppP3/3P4/P1PB1N2/2P2PPP/R1BQK2R_b_KQ_-_4_8 Nbc6 Bxh7+ Kxh7 Ng5+ Kg8 Qh5` | non |
| 26 | French Defense Classical Variation | 3 | 1720 | mat en 2 | autre | dame | non | noirs | Na4?? (Qd3) | `fen:rnb1k2r/pp1n1ppp/1q2p3/2bpP3/5P2/2N5/PPP1N1PP/R1BQKB1R_w_KQkq_-_2_8 Na4 Bf2+ Kd2 Qe3#` | non |
| 27 | Englund Gambit Complex Englund Gambit | 2 | 1754 | gain | deflection | gain | non | noirs | Nd5?? (Be5) | `fen:r1b1kbnr/ppBp1ppp/8/8/8/2N2P2/PqP1PP1P/R2QKB1R_w_KQkq_-_0_8 Nd5 Bb4+ Nxb4 Qc3+ Qd2 Qxa1+` | non |
| 28 | Philidor Defense Other variations | 2 | 1724 | gain | pin | gain | non | blancs | Nxe4?? (Na5) | `fen:r2q1rk1/ppp1bppp/2np1nb1/4p3/2B1P1PN/2NPB2P/PPP2P2/R2Q1RK1_b_-_-_8_10 Nxe4 Nxg6 Nxc3 Nxe7+ Nxe7 bxc3` | non |
| 29 | Italian Game Two Knights Defense | 2 | 1660 | mat en 3 | sacrifice | dame | non | noirs | Kh1?? (Rf2) | `fen:r1b1k2r/pppp1ppp/6q1/2bBP3/4nP2/8/PPP3PP/RNBQ1RK1_w_kq_-_1_10 Kh1 Ng3+ hxg3 Qh6+ Qh5 Qxh5#` | non |
| 30 | Scotch Game Goring Gambit | 2 | 1868 | mat en 2 | fork | dame | non | blancs | Kxg8?? (cxb2) | `fen:r1bq1kBr/pppp2p1/2n4p/2b3N1/4P3/2p5/PP3PPP/RNBQK2R_b_KQ_-_0_8 Kxg8 Qd5+ Kf8 Qf7#` | non |
| 31 | Sicilian Defense Najdorf Variation | 2 | 1930 | gain | quietMove | gain | non | blancs | Nh5?? (Nxe4) | `fen:r1bqk2r/1p1n1pp1/p2Q1n2/4P1p1/4P3/2N5/PPP3PP/R3KB1R_b_KQkq_-_0_11 Nh5 Nd5 Nf4 Nc7+ Qxc7 Qxc7` | non |
| 32 | Vant Kruijs Opening Other variations | 2 | 2047 | mat en 3 | autre | cavalier | non | blancs | Nf6?? (g6) | `fen:r1bqr1k1/pppn1ppp/3b4/3pN2Q/3P1P2/2PB4/P1P3PP/R1B2RK1_b_-_-_2_11 Nf6 Bxh7+ Nxh7 Qxf7+ Kh8 Ng6#` | non |
| 33 | Kings Gambit Declined Mafia Defense | 2 | 1645 | gain | enPassant | gain | non | noirs | Nf3?? (Qe2) | `fen:rnb1kbnr/pp1p1ppp/8/4P3/2p1q3/8/PPPP1KPP/RNBQ1BNR_w_kq_-_0_6 Nf3 Bc5+ d4 cxd3+` | non |
| 34 | Sicilian Defense Modern Variations | 2 | 1643 | mat en 2 | autre | fou | non | blancs | Kg7?? (Kxg6) | `fen:r1b1qb1r/pp1n3p/4QnPk/2p5/2BP4/8/PPP2PP1/RNB1K2R_b_KQ_-_0_12 Kg7 Bh6+ Kxg6 Bd3#` | non |
| 35 | Indian Defense Other variations | 2 | 1632 | mat en 2 | deflection | dame | non | noirs | axb4?? (Ke2) | `fen:rnb1kr2/pppp1pQp/4p2B/4P3/1b1Pn2q/P7/1PP2PPP/R3KBNR_w_KQq_-_1_9 axb4 Qxf2+ Kd1 Qxf1#` | non |
| 36 | Sicilian Defense Accelerated Dragon | 4 | 1657 | gain | trappedPiece | gain | non | blancs | d5?? (Nxe4) | `fen:r1b1k2r/pp1pppbp/2n2np1/8/1q2P3/1NNBB3/PPP2PPP/R2QK2R_b_KQkq_-_8_9 d5 Bc5 Qxc3+ bxc3` | en |
| 37 | Russian Game Three Knights Game | 3 | 1683 | gain | discoveredAttack | gain | non | noirs | Na4?? (Bxd4) | `fen:r1bq1rk1/1pp2pp1/p2p1n1p/2b1p3/2BnP3/P1NPBN1P/1PP2PP1/R2Q1RK1_w_-_-_1_10 Na4 Nxf3+ Qxf3 Bxe3 fxe3 b5` | non |
| 38 | London System Other variations | 3 | 1970 | gain | attraction | gain | non | blancs | a6?? (e5) | `fen:r1bqr1k1/pppnppbp/3p1np1/8/2BP1B2/2P1PN2/PP1N1PPP/R2Q1RK1_b_-_-_2_8 a6 Bxf7+ Kxf7 Ng5+ Kg8 Ne6` | non |
| 39 | Caro-Kann Defense Breyer Variation | 3 | 1771 | gain | fork | gain | non | noirs | Be3?? (Bf4) | `fen:r2qkb1r/pp3ppp/2n1pn2/3p3b/8/2NP1N1P/PPP1BPP1/R1BQ1RK1_w_kq_-_0_9 Be3 Bxf3 Bxf3 d4 Bd2 dxc3` | non |
| 40 | French Defense Winawer Variation | 3 | 1528 | gain | clearance | gain | non | blancs | O-O?? (Qa5) | `fen:r1bqk2r/pp2nppp/2n1p3/2ppP3/3P4/P1PB1N2/2P2PPP/R1BQK2R_b_KQkq_-_4_8 O-O Bxh7+ Kxh7 Ng5+ Kg8 Qh5` | non |
| 41 | Alekhine Defense Modern Variation | 3 | 1734 | mat en 2 | sacrifice | pion | oui | blancs | h6?? (Qe8) | `fen:rn1q1bkr/ppp1p1pp/1n1pP1b1/6N1/3P4/5Q2/PPP2PPP/RNB1K2R_b_KQ_-_2_9 h6 Qf7+ Bxf7 exf7#` | en |
| 42 | Petrovs Defense Italian Variation | 3 | 1861 | mat en 2 | autre | dame | non | blancs | Nf6?? (Nc5) | `fen:rnbq1b1r/ppp1k1pp/8/3B3Q/4n3/8/PPPP1PPP/RNB1K2R_b_KQ_-_0_10 Nf6 Qe5+ Be6 Qxe6#` | non |
| 43 | Italian Game Other variations | 2 | 1737 | gain | pin | gain | non | blancs | Nxe4?? (Na5) | `fen:r2q1rk1/ppp1bppp/2np1nb1/4p3/2B1P2N/2PP2NP/PP3PP1/R1BQK2R_b_KQ_-_8_10 Nxe4 Nxg6 Nxg3 Nxe7+ Nxe7 fxg3` | non |
| 44 | Italian Game Evans Gambit | 2 | 1723 | gain | deflection | gain | non | blancs | Qf6?? (c5) | `fen:r1b1k1nr/ppp1qppp/1b6/4p3/2B1P3/BQP5/P4PPP/RN1R2K1_b_kq_-_3_12 Qf6 Bxf7+ Qxf7 Rd8+ Kxd8 Qxf7` | non |
| 45 | French Defense La Bourdonnais Variation | 2 | 2001 | mat en 3 | autre | cavalier | non | blancs | Nf6?? (g6) | `fen:r1bqr1k1/pppn1ppp/2nb4/3pN2Q/3P1P2/2PB4/PP4PP/RNB2RK1_b_-_-_2_10 Nf6 Bxh7+ Nxh7 Qxf7+ Kh8 Ng6#` | non |
| 46 | Kings Pawn Game Busch-Gass Gambit | 2 | 1834 | mat en 2 | fork | dame | non | noirs | Nf4?? (Ne3) | `fen:rnbq1rk1/pp3ppp/2p5/3NN3/2B1n3/8/PPPP2PP/R1BQ2KR_w_-_-_0_9 Nf4 Qd4+ Kf1 Qf2#` | non |
| 47 | Caro-Kann Defense Hillbilly Attack | 5 | 1571 | gain | trappedPiece | gain | non | noirs | d3?? (Nc3) | `fen:rnbqkbnr/1p2pppp/8/p2p4/8/1B6/PPPP1PPP/RNBQK1NR_w_KQkq_-_0_5 d3 a4 Bxa4+ Rxa4` | non |
| 48 | Sicilian Defense Old Sicilian | 3 | 1722 | gain | discoveredAttack | gain | non | blancs | Nxd4?? (Be7) | `fen:r1b1kb1r/pp3ppp/2n1pn2/3q4/3P4/3B1N2/PP3PPP/RNBQ1RK1_b_kq_-_0_8 Nxd4 Nxd4 Qxd4 Bb5+ Bd7 Qxd4` | non |
| 49 | Benoni Defense Benoni Gambit Accepted | 3 | 1709 | gain | fork | gain | non | noirs | Bb5?? (a3) | `fen:r1bqk2r/pp3ppp/2n1pn2/2bp4/8/1P2PN2/PBP2PPP/RN1QKB1R_w_KQkq_-_2_7 Bb5 Qa5+ Nc3 Bb4` | non |
| 50 | Sicilian Defense Smith-Morra Gambit Deferred | 3 | 1666 | gain | attraction | gain | non | blancs | O-O?? (Bd7) | `fen:r1bqk2r/pp2nppp/2n1p3/3pP3/1b1P4/2NB1N2/PP3PPP/R1BQK2R_b_KQkq_-_4_8 O-O Bxh7+ Kxh7 Ng5+` | non |
| 51 | Scandinavian Defense Main Line | 3 | 1659 | gain | clearance | gain | non | blancs | Qa4?? (Qb6) | `fen:r1b1kbnr/ppp1pppp/n7/qN5Q/8/B7/P1PP1PPP/R3KBNR_b_KQkq_-_5_7 Qa4 Nd6+ exd6 Bb5+` | en/fr |
| 52 | Sicilian Defense Alapin Variation | 2 | 1729 | gain | pin | gain | oui | blancs | Nbd7?? (Nxa4) | `fen:r2qkb1r/pp2pppp/1n1p4/3Pn3/B5b1/5N2/PP3PPP/RNBQK2R_b_KQkq_-_1_10 Nbd7 Nxe5 Bxd1 Bxd7+ Qxd7 Nxd7 Kxd7 Kxd1` | non |
| 53 | Italian Game Two Knights Defense | 2 | 2076 | mat en 3 | autre | cavalier | non | noirs | Nf3?? (g3) | `fen:r1b2rk1/p1p3pp/2pb4/3p1p2/3Pn2q/3B4/PPPN1PPP/R1BQR1K1_w_-_-_2_11 Nf3 Bxh2+ Nxh2 Qxf2+ Kh1 Ng3#` | non |
| 54 | Indian Defense Budapest Defense | 2 | 1753 | mat en 2 | autre | dame | non | noirs | Nxe4?? (Ke3) | `fen:rnb1k2r/pppp2pp/8/3Ppp2/2P1n2q/2N2K1P/PP2P1P1/R1BQ1BNR_w_kq_-_0_8 Nxe4 fxe4+ Ke3 Qf4#` | non |
| 55 | Sicilian Defense Modern Variations | 2 | 1697 | mat en 2 | autre | fou | non | blancs | Kg7?? (Kxg6) | `fen:r1b2b1r/pp1nq2p/4QnPk/2p5/2BP4/8/PPP2PP1/RNB1K2R_b_KQ_-_0_12 Kg7 Bh6+ Kxg6 Bd3#` | non |
| 56 | Catalan Opening Closed | 2 | 1692 | gain | deflection | gain | non | noirs | dxe6?? (Nh3) | `fen:rnbq1rk1/pp3ppp/4pn2/2bP4/8/6P1/PP2PPBP/RNBQK1NR_w_KQ_-_1_7 dxe6 Bxf2+ Kxf2 Qxd1` | non |
| 57 | Zukertort Opening Black Mustang Defense | 3 | 1939 | gain | trappedPiece | gain | non | noirs | Re1?? (c3) | `fen:r1bq1rk1/ppp2ppp/2n1pn2/2bp4/8/3P1NP1/PPPNPPBP/R1BQ1RK1_w_-_-_4_7 Re1 Bxf2+ Kxf2 Ng4+ Kg1 Ne3 c4 Nxd1` | non |
| 58 | Italian Game Giuoco Pianissimo | 3 | 1709 | gain | discoveredAttack | gain | non | blancs | Na5?? (Bxd5) | `fen:r2qk2r/ppp2pp1/2npbn1p/2bNp3/2B1P3/P2P1N1P/1PP2PP1/R1BQK2R_b_KQkq_-_0_8 Na5 Nxf6+ Qxf6 Bxe6 Qxe6 b4` | non |
| 59 | Queens Indian Defense Spassky System | 3 | 1708 | gain | fork | gain | non | blancs | Bb4?? (Bd6) | `fen:rn1qkb1r/pbp2ppp/1p3n2/3p4/3P4/2N1PN2/PP2BPPP/R1BQK2R_b_KQkq_-_1_7 Bb4 Qa4+ Nc6 Bb5 Bxc3+ bxc3` | non |
| 60 | Queens Pawn Game London System | 3 | 1835 | gain | attraction | gain | non | blancs | Nh5?? (c4) | `fen:r1b2rk1/ppqn1ppp/3bpn2/2ppN3/3P1B2/2PBPN2/PP3PPP/R2QK2R_b_KQ_-_4_9 Nh5 Bxh7+ Kxh7 Ng5+` | non |
| 61 | Blackmar-Diemer Gambit Netherlands Variation | 2 | 1693 | gain | deflection | gain | oui | blancs | Nd5?? (Bg4) | `fen:r1bqkb1r/ppp1p1pp/2n2n2/1N6/3PpB2/8/PPP3PP/R2QKBNR_b_KQkq_-_1_7 Nd5 Qh5+ g6 Qxd5 Qxd5 Nxc7+ Kf7 Nxd5` | non |
| 62 | Ruy Lopez Schliemann Defense | 2 | 1644 | gain | clearance | gain | non | noirs | Nc4?? (Qc4+) | `fen:r1bq1rk1/ppp3pp/2pb1n2/4Np2/4P3/2N5/PPPPQPPP/R1B2RK1_w_-_-_3_9 Nc4 Bxh2+ Kxh2 Ng4+ Kg1 Qh4` | non |
| 63 | French Defense Winawer Variation | 2 | 1923 | gain | pin | gain | non | noirs | Bb5+?? (axb4) | `fen:rn2k1nr/pp3ppp/4b3/q7/1b1p4/P1NB4/1PP2PPP/R1BQK1NR_w_KQkq_-_0_8 Bb5+ Qxb5 axb4 dxc3` | non |
| 64 | Englund Gambit Other variations | 2 | 1788 | mat en 2 | autre | dame | non | noirs | Na4?? (e3) | `fen:rnb1k1nr/pp1p1ppp/1qp5/2b1P3/8/2N2N2/PPP1PPPP/R1BQKB1R_w_KQkq_-_4_5 Na4 Bxf2+ Kd2 Qe3#` | non |

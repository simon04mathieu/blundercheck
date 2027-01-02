## 2026-10-21 20:43 UTC · run 39672696817
### commandes/boucle_lasker.json
    OK /home/runner/work/blundercheck/blundercheck/sorties/boucle_lasker.mp4 {"video_s": 10.0}
### commandes/echantillons.json
ÉCHEC :
    ElevenLabs POST /voices/add/08cb726069be6a0fae454156fe8898ed6fc29841598070e2ebbb516a219efc8a/ecxPjiGTvAfpGEams6ec -> 401 : {"detail":{"type":"authentication_error","code":"unauthorized","message":"The API key you used is missing the permission voices_write to execute this operation.","status":"missing_permissions","request_id":"f527d5fad4e7c2caeeb6221b4cd1d413"}}
### commandes/perso_lasker.json
ÉCHEC :
    ElevenLabs POST /voices/add/08cb726069be6a0fae454156fe8898ed6fc29841598070e2ebbb516a219efc8a/ecxPjiGTvAfpGEams6ec -> 401 : {"detail":{"type":"authentication_error","code":"unauthorized","message":"The API key you used is missing the permission voices_write to execute this operation.","status":"missing_permissions","request_id":"02b5b6926e4b4deda730e25f620c6caa"}}
## 2026-10-21 21:09 UTC · run 39676346747
### commandes/coach_v_englund.json
ÉCHEC :
    Traceback (most recent call last):
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 119, in <module>
        res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle}[cmd["type"]](cmd)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 84, in video_voix
        mots = transcrire(wav)
               ^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 35, in transcrire
        segs, _ = m.transcribe(audio, language="fr", word_timestamps=True)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/transcribe.py", line 876, in transcribe
        audio = decode_audio(audio, sampling_rate=sampling_rate)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/audio.py", line 46, in decode_audio
        with av.open(input_file, mode="r", metadata_errors="ignore") as container:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "av/container/core.py", line 479, in av.container.core.open
    TypeError: open() got an unexpected keyword argument 'metadata_errors'
### commandes/coach_v_foiefrit.json
ÉCHEC :
    Traceback (most recent call last):
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 119, in <module>
        res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle}[cmd["type"]](cmd)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 84, in video_voix
        mots = transcrire(wav)
               ^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 35, in transcrire
        segs, _ = m.transcribe(audio, language="fr", word_timestamps=True)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/transcribe.py", line 876, in transcribe
        audio = decode_audio(audio, sampling_rate=sampling_rate)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/audio.py", line 46, in decode_audio
        with av.open(input_file, mode="r", metadata_errors="ignore") as container:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "av/container/core.py", line 479, in av.container.core.open
    TypeError: open() got an unexpected keyword argument 'metadata_errors'
### commandes/coach_v_halosar.json
ÉCHEC :
    Traceback (most recent call last):
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 119, in <module>
        res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle}[cmd["type"]](cmd)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 84, in video_voix
        mots = transcrire(wav)
               ^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 35, in transcrire
        segs, _ = m.transcribe(audio, language="fr", word_timestamps=True)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/transcribe.py", line 876, in transcribe
        audio = decode_audio(audio, sampling_rate=sampling_rate)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/audio.py", line 46, in decode_audio
        with av.open(input_file, mode="r", metadata_errors="ignore") as container:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "av/container/core.py", line 479, in av.container.core.open
    TypeError: open() got an unexpected keyword argument 'metadata_errors'
### commandes/coach_v_kieninger.json
ÉCHEC :
    Traceback (most recent call last):
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 119, in <module>
        res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle}[cmd["type"]](cmd)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 84, in video_voix
        mots = transcrire(wav)
               ^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 35, in transcrire
        segs, _ = m.transcribe(audio, language="fr", word_timestamps=True)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/transcribe.py", line 876, in transcribe
        audio = decode_audio(audio, sampling_rate=sampling_rate)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/audio.py", line 46, in decode_audio
        with av.open(input_file, mode="r", metadata_errors="ignore") as container:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "av/container/core.py", line 479, in av.container.core.open
    TypeError: open() got an unexpected keyword argument 'metadata_errors'
### commandes/coach_v_noe.json
ÉCHEC :
    Traceback (most recent call last):
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 119, in <module>
        res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle}[cmd["type"]](cmd)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 84, in video_voix
        mots = transcrire(wav)
               ^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 35, in transcrire
        segs, _ = m.transcribe(audio, language="fr", word_timestamps=True)
                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/transcribe.py", line 876, in transcribe
        audio = decode_audio(audio, sampling_rate=sampling_rate)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/faster_whisper/audio.py", line 46, in decode_audio
        with av.open(input_file, mode="r", metadata_errors="ignore") as container:
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "av/container/core.py", line 479, in av.container.core.open
    TypeError: open() got an unexpected keyword argument 'metadata_errors'
### commandes/coach_v_siberien.json
    voix générée : 732 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_siberien.mp4 {"voix_brute_s": 56.0, "tempo": 1.076, "video_s": 52.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 115}
### commandes/coach_v_stafford.json
    voix générée : 773 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_stafford.mp4 {"voix_brute_s": 60.0, "tempo": 1.154, "video_s": 52.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 132}
### commandes/coach_v_tarrasch.json
## 2026-10-21 21:21 UTC · run 39678015241
### commandes/v2_v_siberien.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_siberien.mp4 {"voix_brute_s": 56.0, "tempo": 1.072, "video_s": 55.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 115}
### commandes/v2_v_stafford.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_stafford.mp4 {"voix_brute_s": 60.0, "tempo": 1.146, "video_s": 55.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 149}
## 2026-10-21 21:25 UTC · run 39678398757
### commandes/coach_v_englund.json
    voix générée : 645 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_englund.mp4 {"voix_brute_s": 54.7, "tempo": 1.049, "video_s": 55.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 102}
### commandes/coach_v_foiefrit.json
    voix générée : 694 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_foiefrit.mp4 {"voix_brute_s": 51.6, "tempo": 1.0, "video_s": 54.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 111}
### commandes/coach_v_halosar.json
    voix générée : 636 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_halosar.mp4 {"voix_brute_s": 61.6, "tempo": 1.174, "video_s": 55.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 116}
### commandes/coach_v_kieninger.json
    voix générée : 616 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_kieninger.mp4 {"voix_brute_s": 51.5, "tempo": 1.0, "video_s": 54.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 94}
### commandes/coach_v_noe.json
    voix générée : 790 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_noe.mp4 {"voix_brute_s": 75.2, "tempo": 1.18, "video_s": 66.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 124}
### commandes/coach_v_tarrasch.json
    voix générée : 537 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_tarrasch.mp4 {"voix_brute_s": 40.8, "tempo": 1.0, "video_s": 43.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 93}
### commandes/coach_v_tennison.json
    voix générée : 587 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_tennison.mp4 {"voix_brute_s": 42.9, "tempo": 1.0, "video_s": 45.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 96}
### commandes/perso_lasker.json
    voix générée : 895 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/perso_lasker.mp4 {"voix_brute_s": 64.1, "tempo": 1.166, "video_s": 55.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 152}
## 2026-10-21 21:38 UTC · run 39679534038
### commandes/ab_v_siberien_hookB.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_siberien_hookB.mp4 {"voix_brute_s": 56.0, "tempo": 1.072, "video_s": 55.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 115}
## 2026-10-21 21:41 UTC · run 39680711782
### commandes/gaffe_demo.json
    OK /home/runner/work/blundercheck/blundercheck/sorties/gaffe_Jwt6l2NL.mp4 {"partie": "Jwt6l2NL", "coup": "25. Rxc1", "camp": "Blancs", "solution": ["Rxc1+", "Bf1", "Rxf1+"], "classement": 1976, "controle": {"meilleur": "Bf1", "eval_meilleur": 72, "eval_gaffe": -9995, "perte": 10067}, "video_s": 16.3}
## 2026-10-21 21:52 UTC · run 39682133461
### commandes/v3_v_siberien.json
    voix générée : 767 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/v_siberien_v3.mp4 {"voix_brute_s": 55.0, "tempo": 1.054, "video_s": 55.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 128}
## 2026-10-22 14:54 UTC · run 39798794701
### commandes/perso_legal.json
    voix générée : 742 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/perso_legal.mp4 {"voix_brute_s": 56.6, "tempo": 1.029, "video_s": 55.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 133}
### commandes/test_voix_cases.json
    version 4 : Version quatre. Tu joues fou sé quatre, puis pion eu quatre, et cavalier èf sept.
    version 5 : Version cinq. Tu joues le fou en C4, puis le pion en E4, et le cavalier en F7.
    OK /home/runner/work/blundercheck/blundercheck/sorties/echantillons {"versions": 5}
## 2026-10-22 14:58 UTC · run 39800012297
## 2026-10-22 23:04 UTC · run 39869295076
### commandes/perso_pigeon_jour_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    minutage : 18 phrases, 11 coups, 0 pauses
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_1.mp4 {"voix_brute_s": 39.6, "tempo": 1.0, "video_s": 40.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 99}
## 2026-10-22 23:08 UTC · run 39869696900
### commandes/perso_analyse_celebre_1.json
    voix générée : 416 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/analyse_celebre_1.mp4 {"voix_brute_s": 28.7, "tempo": 1.0, "video_s": 28.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 84, "minutage": "11 phrases, 2 coups, 0 pauses"}
### commandes/perso_pigeon_jour_2.json
    voix générée : 538 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_2.mp4 {"voix_brute_s": 36.5, "tempo": 1.0, "video_s": 37.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 102, "minutage": "18 phrases, 9 coups, 0 pauses"}
### commandes/perso_quiz_legal_2.json
    voix générée : 590 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_2.mp4 {"voix_brute_s": 44.8, "tempo": 1.0, "video_s": 47.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 112, "minutage": "20 phrases, 1 coups, 1 pauses"}
## 2026-10-23 23:15 UTC · run 40037729270
### commandes/perso_pigeon_jour_3.json
    voix générée : 297 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_3.mp4 {"voix_brute_s": 27.1, "tempo": 1.0, "video_s": 25.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 56, "minutage": "12 phrases, 5 coups, 0 pauses"}
## 2026-10-23 23:18 UTC · run 40038815178
### commandes/perso_pigeon_en_1.json
    voix générée : 282 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_1.mp4 {"voix_brute_s": 22.4, "tempo": 1.0, "video_s": 23.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 51, "minutage": "10 phrases, 9 coups, 0 pauses"}
### commandes/perso_pigeon_en_2.json
    voix générée : 286 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_2.mp4 {"voix_brute_s": 24.5, "tempo": 1.0, "video_s": 25.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 53, "minutage": "12 phrases, 11 coups, 0 pauses"}
### commandes/perso_pigeon_jour_3_sansmusique.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_3.mp4 {"voix_brute_s": 27.1, "tempo": 1.0, "video_s": 25.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 56, "minutage": "12 phrases, 5 coups, 0 pauses"}
### commandes/perso_pigeon_jour_4.json
    voix générée : 290 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_4.mp4 {"voix_brute_s": 21.7, "tempo": 1.0, "video_s": 22.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 57, "minutage": "13 phrases, 13 coups, 0 pauses"}
### commandes/perso_quiz_legal_3_court.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_3_court.mp4 {"voix_brute_s": 34.4, "tempo": 1.0, "video_s": 37.5, "voice_id": "aucune", "musique": "fond1.mp3", "mots_transcrits": 40, "minutage": "9 phrases, 1 coups, 1 pauses"}
### commandes/perso_quiz_legal_3_long.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_3_long.mp4 {"voix_brute_s": 64.5, "tempo": 1.0, "video_s": 67.5, "voice_id": "aucune", "musique": "fond1.mp3", "mots_transcrits": 115, "minutage": "24 phrases, 3 coups, 1 pauses"}
## 2026-10-24 23:04 UTC · run 40141175568
### commandes/perso_pigeon_jour_5.json
    voix générée : 274 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_5.mp4 {"voix_brute_s": 20.9, "tempo": 1.0, "video_s": 20.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fond1.mp3", "mots_transcrits": 57, "minutage": "10 phrases, 6 coups, 0 pauses"}
## 2026-10-24 23:07 UTC · run 40141386955
### commandes/perso_analyse_celebre_2_court.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/analyse_celebre_2_court.mp4 {"voix_brute_s": 35.5, "tempo": 1.0, "video_s": 35.5, "voice_id": "aucune", "musique": "fond1.mp3", "mots_transcrits": 39, "minutage": "11 phrases, 15 coups, 0 pauses"}
### commandes/perso_analyse_celebre_2_long.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/analyse_celebre_2_long.mp4 {"voix_brute_s": 64.4, "tempo": 1.0, "video_s": 64.5, "voice_id": "aucune", "musique": "fond1.mp3", "mots_transcrits": 116, "minutage": "32 phrases, 33 coups, 0 pauses"}
### commandes/perso_pigeon_en_3.json
    voix générée : 292 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_3.mp4 {"voix_brute_s": 22.5, "tempo": 1.0, "video_s": 23.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 53, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_pigeon_en_4.json
    voix générée : 298 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_4.mp4 {"voix_brute_s": 21.0, "tempo": 1.0, "video_s": 21.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 52, "minutage": "10 phrases, 7 coups, 0 pauses"}
### commandes/perso_pigeon_jour_5_sansmusique.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_5.mp4 {"voix_brute_s": 20.9, "tempo": 1.0, "video_s": 21.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 57, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_pigeon_jour_6.json
    voix générée : 281 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_6.mp4 {"voix_brute_s": 22.7, "tempo": 1.0, "video_s": 23.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 53, "minutage": "10 phrases, 7 coups, 0 pauses"}
## 2026-10-26 00:05 UTC · run 40247599012
### commandes/perso_quiz_legal_4_court.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_4_court.mp4 {"voix_brute_s": 36.5, "tempo": 1.0, "video_s": 39.5, "voice_id": "aucune", "musique": "fond1.mp3", "mots_transcrits": 51, "minutage": "12 phrases, 1 coups, 1 pauses"}
## 2026-10-26 00:17 UTC · run 40247817406
### commandes/perso_pigeon_en_5.json
    voix générée : 282 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_5.mp4 {"voix_brute_s": 20.8, "tempo": 1.0, "video_s": 21.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 50, "minutage": "8 phrases, 8 coups, 0 pauses"}
### commandes/perso_pigeon_en_6.json
    voix générée : 280 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_6.mp4 {"voix_brute_s": 22.0, "tempo": 1.0, "video_s": 22.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 50, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_pigeon_jour_7.json
    voix générée : 315 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_7.mp4 {"voix_brute_s": 21.8, "tempo": 1.0, "video_s": 22.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 60, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_pigeon_jour_8.json
    voix générée : 292 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_8.mp4 {"voix_brute_s": 23.9, "tempo": 1.0, "video_s": 24.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 55, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_quiz_legal_4_long.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_4_long.mp4 {"voix_brute_s": 66.4, "tempo": 1.0, "video_s": 69.5, "voice_id": "aucune", "musique": "fond1.mp3", "mots_transcrits": 92, "minutage": "20 phrases, 1 coups, 1 pauses"}
## 2026-10-27 00:13 UTC · run 40423998653
### commandes/perso_pigeon_en_7.json
    voix générée : 292 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_7.mp4 {"voix_brute_s": 20.4, "tempo": 1.0, "video_s": 21.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 52, "minutage": "10 phrases, 9 coups, 0 pauses"}
## 2026-10-27 00:17 UTC · run 40425357818
### commandes/perso_analyse_celebre_3_court.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/analyse_celebre_3_court.mp4 {"voix_brute_s": 38.5, "tempo": 1.0, "video_s": 38.5, "voice_id": "aucune", "musique": "fond1.mp3", "mots_transcrits": 45, "minutage": "14 phrases, 17 coups, 0 pauses"}
### commandes/perso_analyse_celebre_3_long.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/analyse_celebre_3_long.mp4 {"voix_brute_s": 66.4, "tempo": 1.0, "video_s": 66.5, "voice_id": "aucune", "musique": "fond1.mp3", "mots_transcrits": 84, "minutage": "27 phrases, 49 coups, 0 pauses"}
### commandes/perso_pigeon_en_8.json
    voix générée : 268 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_8.mp4 {"voix_brute_s": 21.1, "tempo": 1.0, "video_s": 21.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 49, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_pigeon_jour_10.json
    voix générée : 267 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_10.mp4 {"voix_brute_s": 24.0, "tempo": 1.0, "video_s": 22.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 50, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_pigeon_jour_9.json
    voix générée : 282 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_9.mp4 {"voix_brute_s": 19.7, "tempo": 1.0, "video_s": 20.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 52, "minutage": "10 phrases, 9 coups, 0 pauses"}
## 2026-10-28 00:03 UTC · run 40606224095
### commandes/perso_pigeon_en_9.json
    voix générée : 255 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_9.mp4 {"voix_brute_s": 22.3, "tempo": 1.0, "video_s": 23.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 45, "minutage": "10 phrases, 4 coups, 0 pauses"}
## 2026-10-28 00:07 UTC · run 40606554508
### commandes/perso_pigeon_en_10.json
    voix générée : 294 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_10.mp4 {"voix_brute_s": 21.4, "tempo": 1.0, "video_s": 22.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 56, "minutage": "11 phrases, 5 coups, 0 pauses"}
### commandes/perso_pigeon_jour_11.json
    voix générée : 266 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_11.mp4 {"voix_brute_s": 22.0, "tempo": 1.0, "video_s": 22.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 50, "minutage": "10 phrases, 4 coups, 0 pauses"}
### commandes/perso_pigeon_jour_12.json
    voix générée : 291 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_12.mp4 {"voix_brute_s": 19.7, "tempo": 1.0, "video_s": 20.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 54, "minutage": "11 phrases, 5 coups, 0 pauses"}
### commandes/perso_quiz_legal_5_court.json
    voix générée : 266 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_5_court.mp4 {"voix_brute_s": 21.3, "tempo": 1.0, "video_s": 24.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 50, "minutage": "11 phrases, 1 coups, 1 pauses"}
### commandes/perso_quiz_legal_5_long.json
    voix générée : 722 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_5_long.mp4 {"voix_brute_s": 59.0, "tempo": 1.0, "video_s": 61.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 137, "minutage": "27 phrases, 1 coups, 1 pauses"}
## 2026-10-28 17:08 UTC · prof corrige · run 40732831561
### commandes/prof/essai_1.json
    
## 2026-10-29 00:04 UTC · run 40791525991
### commandes/perso_pigeon_en_11.json
    voix générée : 119 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_11.mp4 {"voix_brute_s": 9.8, "tempo": 1.0, "video_s": 10.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 19, "minutage": "6 phrases, 5 coups, 0 pauses"}
## 2026-10-29 00:07 UTC · run 40791799701
### commandes/perso_pigeon_en_12.json
    voix générée : 158 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_12.mp4 {"voix_brute_s": 12.1, "tempo": 1.0, "video_s": 12.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 27, "minutage": "8 phrases, 11 coups, 0 pauses"}
### commandes/perso_quiz_legal_6_en.json
    voix générée : 212 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_6_en.mp4 {"voix_brute_s": 18.2, "tempo": 1.0, "video_s": 20.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 38, "minutage": "9 phrases, 6 coups, 1 pauses"}
### commandes/perso_quiz_legal_6_fr.json
    voix générée : 179 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_6_fr.mp4 {"voix_brute_s": 13.3, "tempo": 1.0, "video_s": 16.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 41, "minutage": "8 phrases, 6 coups, 1 pauses"}
### commandes/perso_quiz_legal_7_en.json
    voix générée : 211 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_7_en.mp4 {"voix_brute_s": 17.2, "tempo": 1.0, "video_s": 19.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 37, "minutage": "8 phrases, 1 coups, 1 pauses"}
### commandes/perso_quiz_legal_7_fr.json
    voix générée : 184 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_7_fr.mp4 {"voix_brute_s": 16.4, "tempo": 1.0, "video_s": 18.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 49, "minutage": "9 phrases, 1 coups, 1 pauses"}
## 2026-10-29 11:14 UTC · run 40863448533
### commandes/prof_corrige_1.json
    voix générée : 374 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/prof_corrige_1.mp4 {"voix_brute_s": 26.1, "tempo": 1.0, "video_s": 26.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 65, "minutage": "5 phrases, 3 coups, 0 pauses", "ecrans": 3, "phrases_du_prof": 4}
## 2026-10-29 11:30 UTC · prof corrige · run 40865847881
### commandes/prof/partie_1.json
    OK : partie_1, 63 demi-coups, 3 moments, 36 commentaires du prof
## 2026-10-29 11:34 UTC · run 40866269896
### commandes/prof_partie_1.json
    voix générée : 86 caractères
    voix générée : 97 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/prof_partie_1.mp4 {"video_s": 57.5, "demi_coups": 63, "rythme_s": 0.39, "arrets": 3, "ecrans": 4, "voix": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune"}
## 2026-10-29 11:40 UTC · run 40867043136
### commandes/prof_partie_1.json
    voix réutilisée (0 crédit)
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/prof_partie_1.mp4 {"video_s": 57.5, "demi_coups": 63, "rythme_s": 0.39, "arrets": 3, "ecrans": 4, "voix": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune"}
## 2026-10-29 12:15 UTC · pièges · run 40871738753
### commandes/pieges/reserve_1.json
ÉCHEC :
      File "/home/runner/work/blundercheck/blundercheck/outils/coach2.py", line 7, in <module>
        import coach
      File "/home/runner/work/blundercheck/blundercheck/outils/coach.py", line 8, in <module>
        from PIL import Image, ImageDraw, ImageFilter
    ModuleNotFoundError: No module named 'PIL'
## 2026-10-29 12:17 UTC · pièges · run 40871952185
### commandes/pieges/reserve_2.json
ÉCHEC :
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/opt/hostedtoolcache/Python/3.12.15/x64/lib/python3.12/site-packages/PIL/ImageFont.py", line 302, in __init__
        self.font = core.getfont(
                    ^^^^^^^^^^^^^
    OSError: cannot open resource
## 2026-10-29 12:19 UTC · pièges · run 40872209695
### commandes/pieges/reserve_3.json
    OK stock/pieges-candidats.md : 11 pièges, dont 11 jamais faits
## 2026-10-29 12:30 UTC · pièges · run 40873782548
### commandes/pieges/reserve_4.json
    OK stock/pieges-candidats.md : 11 pièges, dont 11 jamais faits
## 2026-10-29 12:40 UTC · pièges · run 40873832983
### commandes/pieges/reserve_5.json
    OK stock/pieges-candidats.md : 25 pièges, dont 25 jamais faits
## 2026-10-30 00:05 UTC · run 40977334977
### commandes/perso_pigeon_en_13.json
    voix générée : 262 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_13.mp4 {"voix_brute_s": 20.0, "tempo": 1.0, "video_s": 20.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 48, "minutage": "10 phrases, 4 coups, 0 pauses"}
### commandes/perso_pigeon_en_14.json
    voix générée : 252 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_14.mp4 {"voix_brute_s": 18.4, "tempo": 1.0, "video_s": 19.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 45, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_pigeon_en_15.json
    voix générée : 266 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_15.mp4 {"voix_brute_s": 19.2, "tempo": 1.0, "video_s": 20.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 49, "minutage": "10 phrases, 4 coups, 0 pauses"}
### commandes/perso_pigeon_jour_13.json
    voix générée : 253 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_13.mp4 {"voix_brute_s": 19.8, "tempo": 1.0, "video_s": 20.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 46, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_quiz_legal_8_fr.json
    voix générée : 255 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_8_fr.mp4 {"voix_brute_s": 20.5, "tempo": 1.0, "video_s": 23.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 58, "minutage": "8 phrases, 2 coups, 1 pauses"}
## 2026-10-30 00:11 UTC · run 40977991726
### commandes/perso_pigeon_en_14.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_14.mp4 {"voix_brute_s": 18.4, "tempo": 1.0, "video_s": 21.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 45, "minutage": "8 phrases, 4 coups, 1 pauses"}
## 2026-10-30 11:44 UTC · pièges · run 41050253354
### commandes/pieges/reserve_1300_2000.json
    OK stock/pieges-candidats.md : 10 pièges, dont 9 jamais faits
## 2026-10-31 00:06 UTC · prof corrige · run 41148243996
### commandes/prof/prof_2.json
    OK : prof_2, 135 demi-coups, 3 moments, 81 commentaires du prof
## 2026-10-31 00:18 UTC · run 41149289617
### commandes/perso_gourmande_en_1.json
    voix générée : 354 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/gourmande_en_1.mp4 {"voix_brute_s": 26.6, "tempo": 1.0, "video_s": 27.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 61, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_gourmande_fr_1.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/gourmande_fr_1.mp4 {"voix_brute_s": 33.5, "tempo": 1.0, "video_s": 34.1, "voice_id": "aucune", "musique": "aucune", "mots_transcrits": 67, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_pigeon_en_16.json
    voix générée : 405 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_16.mp4 {"voix_brute_s": 29.9, "tempo": 1.0, "video_s": 30.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 68, "minutage": "13 phrases, 10 coups, 0 pauses"}
### commandes/perso_quiz_legal_9_en.json
    voix générée : 266 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_9_en.mp4 {"voix_brute_s": 20.5, "tempo": 1.0, "video_s": 23.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 53, "minutage": "8 phrases, 2 coups, 1 pauses"}
### commandes/perso_quiz_legal_9_fr.json
    voix générée : 278 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_9_fr.mp4 {"voix_brute_s": 21.5, "tempo": 1.0, "video_s": 24.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 55, "minutage": "9 phrases, 2 coups, 1 pauses"}
## 2026-10-31 00:26 UTC · run 41150112987
### commandes/perso_quiz_legal_9_en_long.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_9_en_long.mp4 {"voix_brute_s": 20.5, "tempo": 1.0, "video_s": 27.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 53, "minutage": "8 phrases, 2 coups, 1 pauses"}
## 2026-10-31 00:30 UTC · pièges · run 41150474685
### commandes/pieges/2026-10-31b.json
    OK stock/pieges-candidats.md : 10 pièges, dont 7 jamais faits
## 2026-10-31 10:41 UTC · run 41193698239
## 2026-10-31 10:55 UTC · pièges · run 41194697275
### commandes/pieges/2026-10-31-varies.json
    OK stock/pieges-candidats.md : 8 pièges, dont 7 jamais faits
## 2026-11-01 00:06 UTC · run 41255076981
### commandes/perso_pigeon_en_17.json
    voix générée : 238 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_17.mp4 {"voix_brute_s": 17.3, "tempo": 1.0, "video_s": 18.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pigeon_jour_14.json
    voix générée : 276 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_jour_14.mp4 {"voix_brute_s": 19.1, "tempo": 1.0, "video_s": 20.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 49, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_quiz_legal_10_en.json
    voix générée : 232 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_10_en.mp4 {"voix_brute_s": 18.5, "tempo": 1.0, "video_s": 21.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 46, "minutage": "8 phrases, 4 coups, 1 pauses"}
### commandes/perso_quiz_legal_10_fr.json
    voix générée : 256 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_10_fr.mp4 {"voix_brute_s": 19.1, "tempo": 1.0, "video_s": 21.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 54, "minutage": "7 phrases, 4 coups, 1 pauses"}
### commandes/perso_quiz_legal_11_en.json
    voix générée : 234 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_legal_11_en.mp4 {"voix_brute_s": 17.9, "tempo": 1.0, "video_s": 20.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 43, "minutage": "7 phrases, 1 coups, 1 pauses"}
### commandes/prof_corrige_2.json
    voix générée : 283 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/prof_corrige_2.mp4 {"voix_brute_s": 20.0, "tempo": 1.0, "video_s": 20.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 49, "minutage": "4 phrases, 2 coups, 0 pauses", "ecrans": 2, "phrases_du_prof": 3}
## 2026-11-01 00:13 UTC · run 41255410772
### commandes/perso_pigeon_en_17.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_17.mp4 {"voix_brute_s": 17.3, "tempo": 1.0, "video_s": 21.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 1 pauses"}
## 2026-11-01 00:16 UTC · prof corrige · run 41255957787
### commandes/prof/prof_3.json
    OK : prof_3, 41 demi-coups, 3 moments, 25 commentaires du prof
## 2026-11-02 00:06 UTC · run 41365293945
### commandes/perso_finale_carre_1.json
    voix générée : 258 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_carre_1.mp4 {"voix_brute_s": 21.0, "tempo": 1.0, "video_s": 23.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 50, "minutage": "8 phrases, 7 coups, 1 pauses"}
### commandes/perso_finale_carre_1_fr.json
    voix générée : 242 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_carre_1_fr.mp4 {"voix_brute_s": 19.8, "tempo": 1.0, "video_s": 22.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 52, "minutage": "8 phrases, 7 coups, 1 pauses"}
### commandes/perso_nb_coups_1.json
    voix générée : 172 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/nb_coups_1.mp4 {"voix_brute_s": 15.0, "tempo": 1.0, "video_s": 18.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 27, "minutage": "7 phrases, 0 coups, 1 pauses"}
### commandes/perso_nb_coups_1_fr.json
    voix générée : 199 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/nb_coups_1_fr.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 18.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 33, "minutage": "8 phrases, 0 coups, 1 pauses"}
### commandes/perso_pigeon_en_18.json
    voix générée : 257 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_18.mp4 {"voix_brute_s": 23.2, "tempo": 1.0, "video_s": 23.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 49, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_tactique_clouage_1.json
    voix générée : 234 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tactique_clouage_1.mp4 {"voix_brute_s": 19.6, "tempo": 1.0, "video_s": 20.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 43, "minutage": "9 phrases, 7 coups, 0 pauses"}
## 2026-11-02 00:13 UTC · run 41365900434
### commandes/perso_finale_carre_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_carre_1.mp4 {"voix_brute_s": 21.0, "tempo": 1.0, "video_s": 23.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 50, "minutage": "8 phrases, 5 coups, 1 pauses"}
### commandes/perso_finale_carre_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_carre_1_fr.mp4 {"voix_brute_s": 19.8, "tempo": 1.0, "video_s": 22.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 52, "minutage": "8 phrases, 4 coups, 1 pauses"}
## 2026-11-02 17:19 UTC · run 41489953573
### commandes/perso_pigeon_en_18.json
    voix générée : 307 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_18.mp4 {"voix_brute_s": 28.8, "tempo": 1.0, "video_s": 30.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 56, "minutage": "11 phrases, 7 coups, 1 pauses"}
## 2026-11-03 00:06 UTC · run 41550244444
### commandes/perso_finale_saavedra_1.json
    voix générée : 468 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_saavedra_1.mp4 {"voix_brute_s": 35.6, "tempo": 1.0, "video_s": 36.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 91, "minutage": "13 phrases, 11 coups, 0 pauses"}
### commandes/perso_legende_miniature_1.json
    voix générée : 395 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/legende_miniature_1.mp4 {"voix_brute_s": 28.8, "tempo": 1.0, "video_s": 30.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 73, "minutage": "12 phrases, 6 coups, 1 pauses"}
### commandes/perso_legende_miniature_1_fr.json
    voix générée : 483 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/legende_miniature_1_fr.mp4 {"voix_brute_s": 34.8, "tempo": 1.0, "video_s": 36.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 95, "minutage": "12 phrases, 6 coups, 1 pauses"}
### commandes/perso_pigeon_en_19.json
    voix générée : 403 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pigeon_en_19.mp4 {"voix_brute_s": 30.5, "tempo": 1.0, "video_s": 32.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 76, "minutage": "12 phrases, 6 coups, 1 pauses"}
### commandes/perso_touch_move_1.json
    voix générée : 321 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/touch_move_1.mp4 {"voix_brute_s": 26.0, "tempo": 1.0, "video_s": 28.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 63, "minutage": "9 phrases, 1 coups, 1 pauses"}
### commandes/perso_touch_move_1_fr.json
    voix générée : 339 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/touch_move_1_fr.mp4 {"voix_brute_s": 25.2, "tempo": 1.0, "video_s": 28.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 69, "minutage": "9 phrases, 1 coups, 1 pauses"}
## 2026-11-03 00:13 UTC · run 41551143852
### commandes/perso_finale_saavedra_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_saavedra_1.mp4 {"voix_brute_s": 35.6, "tempo": 1.0, "video_s": 36.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 91, "minutage": "13 phrases, 11 coups, 0 pauses"}
## 2026-11-03 00:16 UTC · run 41551513547
### commandes/perso_finale_saavedra_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_saavedra_1.mp4 {"voix_brute_s": 35.6, "tempo": 1.0, "video_s": 36.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 91, "minutage": "13 phrases, 11 coups, 0 pauses"}
## 2026-11-03 00:18 UTC · pièges · run 41551824316
### commandes/pieges/2026-11-03.json
    OK stock/pieges-candidats.md : 0 pièges, dont 0 jamais faits
## 2026-11-03 08:44 UTC · pièges · run 41605495437
### commandes/pieges/2026-11-03b.json
    OK stock/pieges-candidats.md : 0 nouveaux pièges ajoutés, 9 en réserve ; écartés : {'export refusé': 220}
## 2026-11-03 09:03 UTC · pièges · run 41607859292
### commandes/pieges/2026-11-03c.json
    OK stock/pieges-candidats.md : 11 nouveaux pièges ajoutés, 20 en réserve ; écartés : {'export refusé': 3, 'variété': 178}
## 2026-11-03 09:22 UTC · run 41610421119
### commandes/perso_exemple_morra_1.json
    voix générée : 833 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_morra_1.mp4 {"voix_brute_s": 63.3, "tempo": 1.0, "video_s": 65.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 157, "minutage": "23 phrases, 16 coups, 1 pauses"}
## 2026-11-03 09:31 UTC · run 41611609498
### commandes/perso_exemple_morra_2.json
    voix générée : 383 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_morra_2.mp4 {"voix_brute_s": 30.4, "tempo": 1.0, "video_s": 32.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 74, "minutage": "12 phrases, 5 coups, 1 pauses"}
## 2026-11-03 10:41 UTC · run 41621065461
### commandes/perso_exemple_morra_2.json
    voix générée : 426 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_morra_2.mp4 {"voix_brute_s": 32.4, "tempo": 1.0, "video_s": 34.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 84, "minutage": "13 phrases, 5 coups, 1 pauses"}
## 2026-11-03 13:31 UTC · run 41644784712
### commandes/perso_exemple_morra_2.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_morra_2.mp4 {"voix_brute_s": 32.4, "tempo": 1.0, "video_s": 34.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 84, "minutage": "13 phrases, 5 coups, 1 pauses"}
## 2026-11-04 00:06 UTC · run 41744182318
### commandes/perso_decouverte_cavalier_1.json
    voix générée : 486 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/decouverte_cavalier_1.mp4 {"voix_brute_s": 37.1, "tempo": 1.0, "video_s": 38.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 90, "minutage": "14 phrases, 7 coups, 1 pauses"}
### commandes/perso_decouverte_cavalier_1_fr.json
    voix générée : 447 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/decouverte_cavalier_1_fr.mp4 {"voix_brute_s": 33.2, "tempo": 1.0, "video_s": 35.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 84, "minutage": "13 phrases, 7 coups, 1 pauses"}
### commandes/perso_evergreen_1.json
    voix générée : 537 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/evergreen_1.mp4 {"voix_brute_s": 43.8, "tempo": 1.0, "video_s": 45.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 97, "minutage": "17 phrases, 10 coups, 1 pauses"}
### commandes/perso_reti_etude_1.json
    voix générée : 534 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/reti_etude_1.mp4 {"voix_brute_s": 41.6, "tempo": 1.0, "video_s": 43.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 100, "minutage": "15 phrases, 9 coups, 1 pauses"}
### commandes/perso_reti_etude_1_fr.json
    voix générée : 548 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/reti_etude_1_fr.mp4 {"voix_brute_s": 41.3, "tempo": 1.0, "video_s": 43.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 107, "minutage": "15 phrases, 9 coups, 1 pauses"}
## 2026-11-04 00:13 UTC · pièges · run 41745117905
### commandes/pieges/2026-11-04.json
    OK stock/pieges-candidats.md : 15 nouveaux pièges ajoutés, 35 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 8, 'variété': 196, 'pas une faute': 1}
## 2026-11-05 00:26 UTC · run 41941159609
### commandes/perso_dame_pion_1.json
    voix générée : 405 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_pion_1.mp4 {"voix_brute_s": 34.8, "tempo": 1.0, "video_s": 36.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 76, "minutage": "15 phrases, 7 coups, 1 pauses"}
### commandes/perso_dame_pion_1_fr.json
    voix générée : 443 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_pion_1_fr.mp4 {"voix_brute_s": 33.9, "tempo": 1.0, "video_s": 35.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 88, "minutage": "15 phrases, 7 coups, 1 pauses"}
### commandes/perso_echange_pions_1.json
    voix générée : 369 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/echange_pions_1.mp4 {"voix_brute_s": 31.2, "tempo": 1.0, "video_s": 32.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 71, "minutage": "14 phrases, 7 coups, 1 pauses"}
### commandes/perso_nimzo_intermezzo_1.json
    voix générée : 484 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/nimzo_intermezzo_1.mp4 {"voix_brute_s": 39.8, "tempo": 1.0, "video_s": 41.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 89, "minutage": "15 phrases, 9 coups, 1 pauses"}
### commandes/perso_nimzo_intermezzo_1_fr.json
    voix générée : 538 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/nimzo_intermezzo_1_fr.mp4 {"voix_brute_s": 42.8, "tempo": 1.0, "video_s": 44.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 97, "minutage": "15 phrases, 9 coups, 1 pauses"}
### commandes/perso_petrov_cavalier_mat3_1.json
    voix générée : 375 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/petrov_cavalier_mat3_1.mp4 {"voix_brute_s": 30.5, "tempo": 1.0, "video_s": 32.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 70, "minutage": "12 phrases, 5 coups, 1 pauses"}
## 2026-11-05 00:35 UTC · run 41942351016
### commandes/perso_dame_pion_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_pion_1.mp4 {"voix_brute_s": 34.8, "tempo": 1.0, "video_s": 36.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 76, "minutage": "15 phrases, 7 coups, 1 pauses"}
### commandes/perso_dame_pion_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_pion_1_fr.mp4 {"voix_brute_s": 33.9, "tempo": 1.0, "video_s": 35.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 88, "minutage": "15 phrases, 7 coups, 1 pauses"}
### commandes/perso_nimzo_intermezzo_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/nimzo_intermezzo_1.mp4 {"voix_brute_s": 39.8, "tempo": 1.0, "video_s": 41.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 89, "minutage": "15 phrases, 9 coups, 1 pauses"}
### commandes/perso_nimzo_intermezzo_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/nimzo_intermezzo_1_fr.mp4 {"voix_brute_s": 42.8, "tempo": 1.0, "video_s": 44.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 103, "minutage": "15 phrases, 9 coups, 1 pauses"}
## 2026-11-06 00:13 UTC · run 42135118167
### commandes/perso_deepblue_g6_1.json
    voix générée : 635 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/deepblue_g6_1.mp4 {"voix_brute_s": 55.1, "tempo": 1.0, "video_s": 56.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 112, "minutage": "23 phrases, 24 coups, 1 pauses"}
### commandes/perso_finale_lucena_1.json
    voix générée : 498 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_lucena_1.mp4 {"voix_brute_s": 41.1, "tempo": 1.0, "video_s": 42.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 95, "minutage": "15 phrases, 17 coups, 1 pauses"}
### commandes/perso_finale_lucena_1_fr.json
    voix générée : 521 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_lucena_1_fr.mp4 {"voix_brute_s": 42.1, "tempo": 1.0, "video_s": 43.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 98, "minutage": "15 phrases, 17 coups, 1 pauses"}
### commandes/perso_marshall_grec_1.json
    voix générée : 516 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/marshall_grec_1.mp4 {"voix_brute_s": 45.6, "tempo": 1.0, "video_s": 47.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 93, "minutage": "20 phrases, 17 coups, 1 pauses"}
### commandes/perso_scandi_degagement_1.json
    voix générée : 389 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/scandi_degagement_1.mp4 {"voix_brute_s": 29.2, "tempo": 1.0, "video_s": 30.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 73, "minutage": "10 phrases, 6 coups, 1 pauses"}
### commandes/perso_scandi_degagement_1_fr.json
    voix générée : 416 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/scandi_degagement_1_fr.mp4 {"voix_brute_s": 35.3, "tempo": 1.0, "video_s": 37.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 83, "minutage": "11 phrases, 6 coups, 1 pauses"}
## 2026-11-06 00:34 UTC · run 42137706432
### commandes/perso_deepblue_g6_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/deepblue_g6_1.mp4 {"voix_brute_s": 55.1, "tempo": 1.0, "video_s": 56.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 112, "minutage": "23 phrases, 24 coups, 1 pauses"}
### commandes/perso_finale_lucena_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/finale_lucena_1.mp4 {"voix_brute_s": 41.1, "tempo": 1.0, "video_s": 42.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 95, "minutage": "15 phrases, 17 coups, 1 pauses"}
### commandes/perso_marshall_grec_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/marshall_grec_1.mp4 {"voix_brute_s": 45.6, "tempo": 1.0, "video_s": 47.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 93, "minutage": "20 phrases, 17 coups, 1 pauses"}
### commandes/perso_scandi_degagement_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/scandi_degagement_1.mp4 {"voix_brute_s": 29.2, "tempo": 1.0, "video_s": 30.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 73, "minutage": "10 phrases, 6 coups, 1 pauses"}
### commandes/perso_scandi_degagement_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/scandi_degagement_1_fr.mp4 {"voix_brute_s": 35.3, "tempo": 1.0, "video_s": 37.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 83, "minutage": "11 phrases, 6 coups, 1 pauses"}
## 2026-11-07 00:05 UTC · run 42315971505
### commandes/perso_fou_mauvaise_couleur_1.json
    voix générée : 479 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/fou_mauvaise_couleur_1.mp4 {"voix_brute_s": 37.3, "tempo": 1.0, "video_s": 39.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 89, "minutage": "14 phrases, 9 coups, 1 pauses"}
### commandes/perso_lasker_bauer_1.json
    voix générée : 604 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/lasker_bauer_1.mp4 {"voix_brute_s": 49.7, "tempo": 1.0, "video_s": 51.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 113, "minutage": "17 phrases, 18 coups, 1 pauses"}
### commandes/perso_lasker_bauer_1_fr.json
    voix générée : 601 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/lasker_bauer_1_fr.mp4 {"voix_brute_s": 53.2, "tempo": 1.0, "video_s": 54.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 118, "minutage": "17 phrases, 18 coups, 1 pauses"}
### commandes/perso_percee_3v3_1.json
    voix générée : 445 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_3v3_1.mp4 {"voix_brute_s": 39.3, "tempo": 1.0, "video_s": 41.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 91, "minutage": "12 phrases, 9 coups, 1 pauses"}
### commandes/perso_percee_3v3_1_fr.json
    voix générée : 492 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_3v3_1_fr.mp4 {"voix_brute_s": 39.2, "tempo": 1.0, "video_s": 41.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 98, "minutage": "12 phrases, 9 coups, 1 pauses"}
### commandes/perso_vienne_stanley_1.json
    voix générée : 322 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/vienne_stanley_1.mp4 {"voix_brute_s": 30.0, "tempo": 1.0, "video_s": 31.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 65, "minutage": "12 phrases, 6 coups, 1 pauses"}
## 2026-11-07 00:13 UTC · run 42316815803
### commandes/perso_lasker_bauer_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/lasker_bauer_1.mp4 {"voix_brute_s": 49.7, "tempo": 1.0, "video_s": 51.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 113, "minutage": "17 phrases, 18 coups, 1 pauses"}
### commandes/perso_lasker_bauer_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/lasker_bauer_1_fr.mp4 {"voix_brute_s": 53.2, "tempo": 1.0, "video_s": 54.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 117, "minutage": "17 phrases, 18 coups, 1 pauses"}
## 2026-11-08 00:06 UTC · run 42428115133
### commandes/perso_passant_decouverte_1.json
    voix générée : 485 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/passant_decouverte_1.mp4 {"voix_brute_s": 38.3, "tempo": 1.0, "video_s": 39.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 95, "minutage": "14 phrases, 7 coups, 1 pauses"}
### commandes/perso_rotlewi_rubinstein_1.json
    voix générée : 434 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/rotlewi_rubinstein_1.mp4 {"voix_brute_s": 35.6, "tempo": 1.0, "video_s": 37.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 83, "minutage": "13 phrases, 8 coups, 1 pauses"}
### commandes/perso_rotlewi_rubinstein_1_fr.json
    voix générée : 457 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/rotlewi_rubinstein_1_fr.mp4 {"voix_brute_s": 37.9, "tempo": 1.0, "video_s": 39.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 94, "minutage": "13 phrases, 8 coups, 1 pauses"}
### commandes/perso_short_timman_1.json
    voix générée : 540 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/short_timman_1.mp4 {"voix_brute_s": 46.3, "tempo": 1.0, "video_s": 47.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 105, "minutage": "15 phrases, 11 coups, 1 pauses"}
### commandes/perso_short_timman_1_fr.json
    voix générée : 543 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/short_timman_1_fr.mp4 {"voix_brute_s": 42.3, "tempo": 1.0, "video_s": 44.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 112, "minutage": "14 phrases, 11 coups, 1 pauses"}
### commandes/perso_sicilienne_dame_1.json
    voix générée : 479 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_dame_1.mp4 {"voix_brute_s": 39.2, "tempo": 1.0, "video_s": 40.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 87, "minutage": "15 phrases, 8 coups, 1 pauses"}
## 2026-11-08 00:16 UTC · run 42428953654
### commandes/perso_rotlewi_rubinstein_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/rotlewi_rubinstein_1.mp4 {"voix_brute_s": 35.6, "tempo": 1.0, "video_s": 37.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 83, "minutage": "13 phrases, 8 coups, 1 pauses"}
### commandes/perso_short_timman_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/short_timman_1.mp4 {"voix_brute_s": 46.3, "tempo": 1.0, "video_s": 47.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 105, "minutage": "15 phrases, 11 coups, 1 pauses"}
### commandes/perso_short_timman_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/short_timman_1_fr.mp4 {"voix_brute_s": 42.3, "tempo": 1.0, "video_s": 44.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 112, "minutage": "14 phrases, 11 coups, 1 pauses"}
## 2026-11-08 00:24 UTC · run 42429522134
### commandes/perso_short_timman_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/short_timman_1_fr.mp4 {"voix_brute_s": 42.3, "tempo": 1.0, "video_s": 44.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 112, "minutage": "14 phrases, 11 coups, 1 pauses"}
## 2026-11-09 00:09 UTC · run 42538565602
### commandes/perso_deux_cavaliers_1.json
    voix générée : 460 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_1.mp4 {"voix_brute_s": 37.6, "tempo": 1.0, "video_s": 41.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 89, "minutage": "14 phrases, 7 coups, 1 pauses"}
### commandes/perso_deux_cavaliers_1_fr.json
    voix générée : 499 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_1_fr.mp4 {"voix_brute_s": 43.5, "tempo": 1.0, "video_s": 45.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 100, "minutage": "13 phrases, 7 coups, 1 pauses"}
### commandes/perso_lasker_albin_1.json
    voix générée : 595 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/lasker_albin_1.mp4 {"voix_brute_s": 45.8, "tempo": 1.0, "video_s": 47.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 112, "minutage": "17 phrases, 13 coups, 1 pauses"}
### commandes/perso_opposition_ke5_1.json
    sans voix (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/opposition_ke5_1.mp4 {"voix_brute_s": 40.5, "tempo": 1.0, "video_s": 45.1, "voice_id": "aucune", "musique": "aucune", "mots_transcrits": 101, "minutage": "22 phrases, 15 coups, 1 pauses"}
### commandes/perso_opposition_ke5_1_fr.json
    voix générée : 551 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/opposition_ke5_1_fr.mp4 {"voix_brute_s": 46.3, "tempo": 1.0, "video_s": 47.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 116, "minutage": "21 phrases, 15 coups, 1 pauses"}
### commandes/perso_reti_tartakower_1.json
    voix générée : 376 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/reti_tartakower_1.mp4 {"voix_brute_s": 33.5, "tempo": 1.0, "video_s": 35.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 72, "minutage": "12 phrases, 6 coups, 1 pauses"}
## 2026-11-09 00:18 UTC · run 42539407042
### commandes/perso_deux_cavaliers_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_1.mp4 {"voix_brute_s": 37.6, "tempo": 1.0, "video_s": 41.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 89, "minutage": "14 phrases, 7 coups, 1 pauses"}
### commandes/perso_lasker_albin_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/lasker_albin_1.mp4 {"voix_brute_s": 45.8, "tempo": 1.0, "video_s": 47.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 112, "minutage": "17 phrases, 13 coups, 1 pauses"}
### commandes/perso_opposition_ke5_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/opposition_ke5_1_fr.mp4 {"voix_brute_s": 46.3, "tempo": 1.0, "video_s": 47.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 116, "minutage": "21 phrases, 15 coups, 1 pauses"}
## 2026-11-10 00:05 UTC · run 42725463913
### commandes/perso_course_d6_1.json
    voix générée : 304 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/course_d6_1.mp4 {"voix_brute_s": 28.4, "tempo": 1.0, "video_s": 30.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 62, "minutage": "11 phrases, 5 coups, 1 pauses"}
### commandes/perso_course_d6_1_fr.json
    voix générée : 343 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/course_d6_1_fr.mp4 {"voix_brute_s": 27.0, "tempo": 1.0, "video_s": 29.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 73, "minutage": "11 phrases, 5 coups, 1 pauses"}
### commandes/perso_deux_pions_e6_1.json
    voix générée : 454 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_pions_e6_1.mp4 {"voix_brute_s": 38.3, "tempo": 1.0, "video_s": 43.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 91, "minutage": "13 phrases, 10 coups, 1 pauses"}
### commandes/perso_deux_pions_e6_1_fr.json
    voix générée : 467 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_pions_e6_1_fr.mp4 {"voix_brute_s": 35.2, "tempo": 1.0, "video_s": 37.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 92, "minutage": "13 phrases, 10 coups, 1 pauses"}
### commandes/perso_kasparov_topalov_1.json
    voix générée : 502 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/kasparov_topalov_1.mp4 {"voix_brute_s": 46.0, "tempo": 1.0, "video_s": 49.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 101, "minutage": "15 phrases, 9 coups, 1 pauses"}
### commandes/perso_krause_bxf6_1.json
    voix générée : 406 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/krause_bxf6_1.mp4 {"voix_brute_s": 35.9, "tempo": 1.0, "video_s": 37.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 79, "minutage": "14 phrases, 5 coups, 1 pauses"}
## 2026-11-10 00:13 UTC · run 42726477094
### commandes/perso_course_d6_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/course_d6_1_fr.mp4 {"voix_brute_s": 27.0, "tempo": 1.0, "video_s": 29.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 73, "minutage": "11 phrases, 5 coups, 1 pauses"}
### commandes/perso_deux_pions_e6_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_pions_e6_1.mp4 {"voix_brute_s": 38.3, "tempo": 1.0, "video_s": 43.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 91, "minutage": "13 phrases, 10 coups, 1 pauses"}
## 2026-11-10 18:28 UTC · run 42875260334
### commandes/perso_kasparov_topalov_2.json
    voix générée : 357 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/kasparov_topalov_2.mp4 {"voix_brute_s": 31.9, "tempo": 1.0, "video_s": 35.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 72, "minutage": "10 phrases, 9 coups, 1 pauses"}
### commandes/perso_krause_bxf6_2.json
    voix générée : 239 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/krause_bxf6_2.mp4 {"voix_brute_s": 21.2, "tempo": 1.0, "video_s": 22.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 46, "minutage": "9 phrases, 5 coups, 1 pauses"}
## 2026-11-11 00:07 UTC · run 42928758899
### commandes/perso_decouverte_g_1.json
    voix générée : 305 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/decouverte_g_1.mp4 {"voix_brute_s": 27.8, "tempo": 1.0, "video_s": 31.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 61, "minutage": "11 phrases, 5 coups, 1 pauses"}
### commandes/perso_levitsky_marshall_1.json
    voix générée : 410 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/levitsky_marshall_1.mp4 {"voix_brute_s": 33.5, "tempo": 1.0, "video_s": 36.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 81, "minutage": "10 phrases, 11 coups, 1 pauses"}
### commandes/perso_levitsky_marshall_1_fr.json
    voix générée : 440 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/levitsky_marshall_1_fr.mp4 {"voix_brute_s": 33.9, "tempo": 1.0, "video_s": 36.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 93, "minutage": "10 phrases, 11 coups, 1 pauses"}
### commandes/perso_pion_g5_1.json
    voix générée : 216 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_g5_1.mp4 {"voix_brute_s": 21.2, "tempo": 1.0, "video_s": 25.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 46, "minutage": "10 phrases, 5 coups, 1 pauses"}
### commandes/perso_trois_pions_d7_1.json
    voix générée : 281 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/trois_pions_d7_1.mp4 {"voix_brute_s": 25.0, "tempo": 1.0, "video_s": 29.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 53, "minutage": "8 phrases, 6 coups, 1 pauses"}
### commandes/perso_trois_pions_d7_1_fr.json
    voix générée : 327 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/trois_pions_d7_1_fr.mp4 {"voix_brute_s": 26.6, "tempo": 1.0, "video_s": 29.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 63, "minutage": "8 phrases, 6 coups, 1 pauses"}
## 2026-11-11 00:17 UTC · run 42930044482
### commandes/perso_decouverte_g_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/decouverte_g_1.mp4 {"voix_brute_s": 27.8, "tempo": 1.0, "video_s": 30.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 61, "minutage": "11 phrases, 5 coups, 1 pauses"}
### commandes/perso_levitsky_marshall_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/levitsky_marshall_1.mp4 {"voix_brute_s": 33.5, "tempo": 1.0, "video_s": 36.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 81, "minutage": "10 phrases, 11 coups, 1 pauses"}
### commandes/perso_levitsky_marshall_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/levitsky_marshall_1_fr.mp4 {"voix_brute_s": 33.9, "tempo": 1.0, "video_s": 36.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 93, "minutage": "10 phrases, 11 coups, 1 pauses"}
### commandes/perso_trois_pions_d7_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/trois_pions_d7_1.mp4 {"voix_brute_s": 25.0, "tempo": 1.0, "video_s": 29.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 53, "minutage": "8 phrases, 6 coups, 1 pauses"}
## 2026-11-11 00:24 UTC · run 42930897526
### commandes/perso_levitsky_marshall_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/levitsky_marshall_1.mp4 {"voix_brute_s": 33.5, "tempo": 1.0, "video_s": 36.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 81, "minutage": "10 phrases, 11 coups, 1 pauses"}
### commandes/perso_levitsky_marshall_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/levitsky_marshall_1_fr.mp4 {"voix_brute_s": 33.9, "tempo": 1.0, "video_s": 36.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 90, "minutage": "10 phrases, 11 coups, 1 pauses"}
## 2026-11-11 07:53 UTC · run 42982615150
### commandes/perso_levitsky_marshall_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/levitsky_marshall_1_fr.mp4 {"voix_brute_s": 33.9, "tempo": 1.0, "video_s": 36.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 90, "minutage": "10 phrases, 11 coups, 1 pauses"}
## 2026-11-12 00:07 UTC · run 43124810431
### commandes/perso_mur_trois_pions_1.json
    voix générée : 279 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/mur_trois_pions_1.mp4 {"voix_brute_s": 25.1, "tempo": 1.0, "video_s": 29.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 55, "minutage": "8 phrases, 6 coups, 1 pauses"}
### commandes/perso_pat_10_coups_1.json
    voix générée : 531 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_10_coups_1.mp4 {"voix_brute_s": 48.0, "tempo": 1.0, "video_s": 50.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 100, "minutage": "17 phrases, 19 coups, 1 pauses"}
### commandes/perso_pion_d5_c6_1.json
    voix générée : 335 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_d5_c6_1.mp4 {"voix_brute_s": 33.5, "tempo": 1.0, "video_s": 38.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 67, "minutage": "13 phrases, 15 coups, 1 pauses"}
### commandes/perso_pion_d5_c6_1_fr.json
    voix générée : 370 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_d5_c6_1_fr.mp4 {"voix_brute_s": 35.6, "tempo": 1.0, "video_s": 38.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 74, "minutage": "13 phrases, 15 coups, 1 pauses"}
### commandes/perso_torre_lasker_1.json
    voix générée : 516 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/torre_lasker_1.mp4 {"voix_brute_s": 44.0, "tempo": 1.0, "video_s": 46.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 100, "minutage": "12 phrases, 15 coups, 1 pauses"}
### commandes/perso_torre_lasker_1_fr.json
    voix générée : 509 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/torre_lasker_1_fr.mp4 {"voix_brute_s": 49.0, "tempo": 1.0, "video_s": 51.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 105, "minutage": "12 phrases, 15 coups, 1 pauses"}
## 2026-11-12 00:16 UTC · run 43125951053
### commandes/perso_pat_10_coups_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_10_coups_1.mp4 {"voix_brute_s": 48.0, "tempo": 1.11, "video_s": 45.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 100, "minutage": "17 phrases, 19 coups, 1 pauses"}
### commandes/perso_torre_lasker_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/torre_lasker_1.mp4 {"voix_brute_s": 44.0, "tempo": 1.069, "video_s": 43.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 100, "minutage": "12 phrases, 15 coups, 1 pauses"}
### commandes/perso_torre_lasker_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/torre_lasker_1_fr.mp4 {"voix_brute_s": 49.0, "tempo": 1.133, "video_s": 45.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 105, "minutage": "12 phrases, 15 coups, 1 pauses"}
## 2026-11-13 00:05 UTC · run 43334086988
### commandes/perso_fourchette_g5_1.json
    voix générée : 254 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/fourchette_g5_1.mp4 {"voix_brute_s": 22.0, "tempo": 1.0, "video_s": 22.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 51, "minutage": "8 phrases, 10 coups, 0 pauses"}
### commandes/perso_pions_attaques_1.json
    voix générée : 157 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_attaques_1.mp4 {"voix_brute_s": 14.1, "tempo": 1.0, "video_s": 14.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 30, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_attaques_1_fr.json
    voix générée : 182 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_attaques_1_fr.mp4 {"voix_brute_s": 14.9, "tempo": 1.0, "video_s": 15.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 36, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_attaquee_f7_1.json
    voix générée : 243 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_attaquee_f7_1.mp4 {"voix_brute_s": 20.4, "tempo": 1.0, "video_s": 21.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 49, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_tour_attaquee_f7_1_fr.json
    voix générée : 280 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_attaquee_f7_1_fr.mp4 {"voix_brute_s": 23.0, "tempo": 1.0, "video_s": 23.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 59, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_tour_gratuite_1.json
    voix générée : 193 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_gratuite_1.mp4 {"voix_brute_s": 16.8, "tempo": 1.0, "video_s": 17.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 37, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-13 00:13 UTC · run 43335107479
### commandes/perso_fourchette_g5_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/fourchette_g5_1.mp4 {"voix_brute_s": 22.0, "tempo": 1.0, "video_s": 22.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 51, "minutage": "8 phrases, 10 coups, 0 pauses"}
### commandes/perso_pions_attaques_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_attaques_1_fr.mp4 {"voix_brute_s": 14.9, "tempo": 1.0, "video_s": 15.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 36, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_attaquee_f7_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_attaquee_f7_1.mp4 {"voix_brute_s": 20.4, "tempo": 1.0, "video_s": 21.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 49, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_tour_attaquee_f7_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_attaquee_f7_1_fr.mp4 {"voix_brute_s": 23.0, "tempo": 1.0, "video_s": 23.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 59, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_tour_gratuite_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_gratuite_1.mp4 {"voix_brute_s": 16.8, "tempo": 1.0, "video_s": 17.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 37, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-13 00:19 UTC · run 43336002148
### commandes/perso_tour_attaquee_f7_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_attaquee_f7_1.mp4 {"voix_brute_s": 20.4, "tempo": 1.0, "video_s": 21.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 49, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_tour_attaquee_f7_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_attaquee_f7_1_fr.mp4 {"voix_brute_s": 23.0, "tempo": 1.0, "video_s": 23.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 59, "minutage": "6 phrases, 6 coups, 0 pauses"}
## 2026-11-13 00:22 UTC · run 43336445417
### commandes/perso_tour_attaquee_f7_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_attaquee_f7_1_fr.mp4 {"voix_brute_s": 23.0, "tempo": 1.0, "video_s": 23.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 59, "minutage": "6 phrases, 6 coups, 0 pauses"}
## 2026-11-14 00:08 UTC · run 43532033478
### commandes/perso_dames_face_e7_1.json
    voix générée : 238 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_face_e7_1.mp4 {"voix_brute_s": 20.3, "tempo": 1.0, "video_s": 20.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 42, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_face_e7_1_fr.json
    voix générée : 274 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_face_e7_1_fr.mp4 {"voix_brute_s": 21.1, "tempo": 1.0, "video_s": 21.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 53, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_mat_couloir_b8_1.json
    voix générée : 204 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/mat_couloir_b8_1.mp4 {"voix_brute_s": 15.7, "tempo": 1.0, "video_s": 16.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 40, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_c4_1.json
    voix générée : 192 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_c4_1.mp4 {"voix_brute_s": 15.6, "tempo": 1.0, "video_s": 16.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 40, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_c4_1_fr.json
    voix générée : 217 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_c4_1_fr.mp4 {"voix_brute_s": 17.6, "tempo": 1.0, "video_s": 18.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 47, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_roi_defend_d5_1.json
    voix générée : 237 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/roi_defend_d5_1.mp4 {"voix_brute_s": 19.9, "tempo": 1.0, "video_s": 20.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 47, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-11-14 00:16 UTC · run 43532885830
### commandes/perso_dames_face_e7_1.json
    voix générée : 233 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_face_e7_1.mp4 {"voix_brute_s": 19.8, "tempo": 1.0, "video_s": 20.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 41, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_face_e7_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_face_e7_1_fr.mp4 {"voix_brute_s": 21.1, "tempo": 1.0, "video_s": 21.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 53, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_mat_couloir_b8_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/mat_couloir_b8_1.mp4 {"voix_brute_s": 15.7, "tempo": 1.0, "video_s": 16.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 40, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_c4_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_c4_1.mp4 {"voix_brute_s": 15.6, "tempo": 1.0, "video_s": 16.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 40, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_c4_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_c4_1_fr.mp4 {"voix_brute_s": 17.6, "tempo": 1.0, "video_s": 18.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "aucune", "mots_transcrits": 47, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_roi_defend_d5_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/roi_defend_d5_1.mp4 {"voix_brute_s": 19.9, "tempo": 1.0, "video_s": 20.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "aucune", "mots_transcrits": 47, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-11-15 00:07 UTC · run 43656482691
### commandes/perso_cavalier_g6_1.json
    voix générée : 197 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavalier_g6_1.mp4 {"voix_brute_s": 16.2, "tempo": 1.0, "video_s": 16.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 41, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_cavalier_g6_1_fr.json
    voix générée : 220 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavalier_g6_1_fr.mp4 {"voix_brute_s": 17.8, "tempo": 1.0, "video_s": 17.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 45, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_echec_f7_tour_1.json
    voix générée : 239 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/echec_f7_tour_1.mp4 {"voix_brute_s": 18.1, "tempo": 1.0, "video_s": 18.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 45, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_attaques_2.json
    voix générée : 197 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_attaques_2.mp4 {"voix_brute_s": 16.7, "tempo": 1.0, "video_s": 16.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 41, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_attaques_2_fr.json
    voix générée : 213 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_attaques_2_fr.mp4 {"voix_brute_s": 18.0, "tempo": 1.0, "video_s": 18.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 44, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_roi_g5_1.json
    voix générée : 215 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_roi_g5_1.mp4 {"voix_brute_s": 18.0, "tempo": 1.0, "video_s": 18.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-15 00:13 UTC · run 43656960683
### commandes/perso_cavalier_g6_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavalier_g6_1.mp4 {"voix_brute_s": 16.2, "tempo": 1.0, "video_s": 16.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 41, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_cavalier_g6_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavalier_g6_1_fr.mp4 {"voix_brute_s": 17.8, "tempo": 1.0, "video_s": 17.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 45, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-16 00:09 UTC · run 43778527894
### commandes/perso_dames_g4_g6_1.json
    voix générée : 241 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_g4_g6_1.mp4 {"voix_brute_s": 19.3, "tempo": 1.0, "video_s": 19.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 43, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_pin_g7_1.json
    voix générée : 262 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_pin_g7_1.mp4 {"voix_brute_s": 20.0, "tempo": 1.0, "video_s": 20.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 50, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_pin_g7_1_fr.json
    voix générée : 282 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_pin_g7_1_fr.mp4 {"voix_brute_s": 20.4, "tempo": 1.0, "video_s": 20.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 58, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_g6_1.json
    voix générée : 205 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_g6_1.mp4 {"voix_brute_s": 16.7, "tempo": 1.0, "video_s": 16.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 43, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_g6_1_fr.json
    voix générée : 222 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_g6_1_fr.mp4 {"voix_brute_s": 18.5, "tempo": 1.0, "video_s": 18.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 46, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_g7_e5_1.json
    voix générée : 162 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_g7_e5_1.mp4 {"voix_brute_s": 14.9, "tempo": 1.0, "video_s": 14.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 36, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-16 00:18 UTC · run 43779489457
### commandes/perso_dames_g4_g6_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_g4_g6_1.mp4 {"voix_brute_s": 19.3, "tempo": 1.0, "video_s": 19.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 43, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_pin_g7_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_pin_g7_1.mp4 {"voix_brute_s": 20.0, "tempo": 1.0, "video_s": 20.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 50, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_pin_g7_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_pin_g7_1_fr.mp4 {"voix_brute_s": 20.4, "tempo": 1.0, "video_s": 20.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 58, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_g6_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_g6_1_fr.mp4 {"voix_brute_s": 18.5, "tempo": 1.0, "video_s": 18.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 46, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_g7_e5_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_g7_e5_1.mp4 {"voix_brute_s": 14.9, "tempo": 1.0, "video_s": 14.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 36, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-16 00:22 UTC · run 43779921258
### commandes/perso_pions_fourchette_g6_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_g6_1_fr.mp4 {"voix_brute_s": 18.5, "tempo": 1.0, "video_s": 18.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 46, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-17 00:05 UTC · run 43984655840
### commandes/perso_percee_a6_1.json
    voix générée : 197 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_a6_1.mp4 {"voix_brute_s": 17.4, "tempo": 1.0, "video_s": 17.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 43, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_percee_a6_1_fr.json
    voix générée : 219 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_a6_1_fr.mp4 {"voix_brute_s": 16.3, "tempo": 1.0, "video_s": 16.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 47, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_e6_push_1.json
    voix générée : 208 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_e6_push_1.mp4 {"voix_brute_s": 17.3, "tempo": 1.0, "video_s": 17.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 46, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_fou_h7_1.json
    voix générée : 251 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_fou_h7_1.mp4 {"voix_brute_s": 20.6, "tempo": 1.0, "video_s": 20.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 48, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_tours_hang_d8_1.json
    voix générée : 228 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tours_hang_d8_1.mp4 {"voix_brute_s": 17.8, "tempo": 1.0, "video_s": 17.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 44, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tours_hang_d8_1_fr.json
    voix générée : 250 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tours_hang_d8_1_fr.mp4 {"voix_brute_s": 19.4, "tempo": 1.0, "video_s": 19.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 54, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-17 00:13 UTC · run 43985764534
### commandes/perso_tour_fou_h7_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_fou_h7_1.mp4 {"voix_brute_s": 20.6, "tempo": 1.0, "video_s": 20.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 48, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_tours_hang_d8_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tours_hang_d8_1.mp4 {"voix_brute_s": 17.8, "tempo": 1.0, "video_s": 17.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 44, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tours_hang_d8_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tours_hang_d8_1_fr.mp4 {"voix_brute_s": 19.4, "tempo": 1.0, "video_s": 19.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 54, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-17 00:18 UTC · run 43986450472
### commandes/perso_tours_hang_d8_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/tours_hang_d8_1_fr.mp4 {"voix_brute_s": 19.4, "tempo": 1.0, "video_s": 19.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 54, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-18 00:04 UTC · run 44204687880
### commandes/perso_dame_cavalier_d7_1.json
    voix générée : 280 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_cavalier_d7_1.mp4 {"voix_brute_s": 21.4, "tempo": 1.0, "video_s": 21.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 54, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_dame_fou_h6_1.json
    voix générée : 221 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_fou_h6_1.mp4 {"voix_brute_s": 16.5, "tempo": 1.0, "video_s": 16.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_dame_fou_h6_1_fr.json
    voix générée : 240 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_fou_h6_1_fr.mp4 {"voix_brute_s": 18.8, "tempo": 1.0, "video_s": 18.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 51, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_c4_1.json
    voix générée : 183 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_c4_1.mp4 {"voix_brute_s": 15.3, "tempo": 1.0, "video_s": 15.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 39, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_e6_1.json
    voix générée : 189 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_e6_1.mp4 {"voix_brute_s": 15.7, "tempo": 1.0, "video_s": 15.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 40, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_e6_1_fr.json
    voix générée : 201 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_e6_1_fr.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 42, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-18 00:10 UTC · run 44205518754
### commandes/perso_dame_fou_h6_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_fou_h6_1_fr.mp4 {"voix_brute_s": 18.8, "tempo": 1.0, "video_s": 18.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 51, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_e6_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_e6_1_fr.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 42, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-18 00:15 UTC · run 44206131678
### commandes/perso_dame_fou_h6_1_fr.json
    voix générée : 248 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_fou_h6_1_fr.mp4 {"voix_brute_s": 18.6, "tempo": 1.0, "video_s": 18.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 55, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-19 00:07 UTC · run 44426356636
### commandes/perso_dame_cavalier_d7_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_cavalier_d7_1.mp4 {"voix_brute_s": 21.4, "tempo": 1.0, "video_s": 21.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 54, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_dame_fou_h6_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_fou_h6_1.mp4 {"voix_brute_s": 16.5, "tempo": 1.0, "video_s": 16.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_dame_fou_h6_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_fou_h6_1_fr.mp4 {"voix_brute_s": 18.6, "tempo": 1.0, "video_s": 18.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 55, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_percee_b_d_1.json
    voix générée : 187 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_b_d_1.mp4 {"voix_brute_s": 15.9, "tempo": 1.0, "video_s": 16.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 41, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_percee_b_d_1_fr.json
    voix générée : 218 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_b_d_1_fr.mp4 {"voix_brute_s": 16.2, "tempo": 1.0, "video_s": 16.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 47, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_percee_d_f_1.json
    voix générée : 214 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_d_f_1.mp4 {"voix_brute_s": 18.8, "tempo": 1.0, "video_s": 18.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 44, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_c6_push_1.json
    voix générée : 194 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_c6_push_1.mp4 {"voix_brute_s": 17.0, "tempo": 1.0, "video_s": 17.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_c6_push_1_fr.json
    voix générée : 244 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_c6_push_1_fr.mp4 {"voix_brute_s": 16.4, "tempo": 1.0, "video_s": 16.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 54, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_f6_push_1.json
    voix générée : 187 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_f6_push_1.mp4 {"voix_brute_s": 16.9, "tempo": 1.0, "video_s": 16.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 40, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_c4_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_c4_1.mp4 {"voix_brute_s": 15.3, "tempo": 1.0, "video_s": 15.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 39, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_e6_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_e6_1.mp4 {"voix_brute_s": 15.7, "tempo": 1.0, "video_s": 15.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 40, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_e6_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_e6_1_fr.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 42, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-19 00:14 UTC · run 44427220913
### commandes/perso_percee_d_f_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_d_f_1.mp4 {"voix_brute_s": 18.8, "tempo": 1.0, "video_s": 18.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 44, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_c6_push_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_c6_push_1.mp4 {"voix_brute_s": 17.0, "tempo": 1.0, "video_s": 17.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pion_f6_push_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pion_f6_push_1.mp4 {"voix_brute_s": 16.9, "tempo": 1.0, "video_s": 16.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 40, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-20 00:18 UTC · run 44642993640
### commandes/perso_pions_fourchette_b6_1.json
    voix générée : 222 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_b6_1.mp4 {"voix_brute_s": 17.4, "tempo": 1.0, "video_s": 17.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 46, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_d4_1.json
    voix générée : 238 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_d4_1.mp4 {"voix_brute_s": 19.0, "tempo": 1.0, "video_s": 19.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 50, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_d4_1_fr.json
    voix générée : 235 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_d4_1_fr.mp4 {"voix_brute_s": 18.8, "tempo": 1.0, "video_s": 18.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 51, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_f6_1.json
    voix générée : 212 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_f6_1.mp4 {"voix_brute_s": 17.5, "tempo": 1.0, "video_s": 17.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 45, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_f6_1_fr.json
    voix générée : 225 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_f6_1_fr.mp4 {"voix_brute_s": 19.9, "tempo": 1.0, "video_s": 19.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 46, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_g4_1.json
    voix générée : 205 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_g4_1.mp4 {"voix_brute_s": 16.5, "tempo": 1.0, "video_s": 16.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 43, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-20 00:28 UTC · run 44645290530
### commandes/perso_pions_fourchette_b6_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_b6_1.mp4 {"voix_brute_s": 17.4, "tempo": 1.0, "video_s": 17.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 46, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_d4_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_d4_1.mp4 {"voix_brute_s": 19.0, "tempo": 1.0, "video_s": 19.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 50, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_d4_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_d4_1_fr.mp4 {"voix_brute_s": 18.8, "tempo": 1.0, "video_s": 18.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 51, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_f6_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_f6_1.mp4 {"voix_brute_s": 17.5, "tempo": 1.0, "video_s": 17.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 45, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_f6_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_f6_1_fr.mp4 {"voix_brute_s": 19.9, "tempo": 1.0, "video_s": 19.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 47, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-21 00:04 UTC · run 44841248967
### commandes/perso_pat_tour_b8_1.json
    voix générée : 160 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_tour_b8_1.mp4 {"voix_brute_s": 14.2, "tempo": 1.0, "video_s": 14.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_pions_pousser_h6_1.json
    voix générée : 161 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_pousser_h6_1.mp4 {"voix_brute_s": 13.3, "tempo": 1.0, "video_s": 13.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 33, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_sous_promotion_d8_1.json
    voix générée : 205 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/sous_promotion_d8_1.mp4 {"voix_brute_s": 18.3, "tempo": 1.0, "video_s": 18.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 38, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_sous_promotion_d8_1_fr.json
    voix générée : 192 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/sous_promotion_d8_1_fr.mp4 {"voix_brute_s": 17.2, "tempo": 1.0, "video_s": 17.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 37, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_fou_e3_1.json
    voix générée : 170 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_fou_e3_1.mp4 {"voix_brute_s": 14.2, "tempo": 1.0, "video_s": 14.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 34, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_fou_e3_1_fr.json
    voix générée : 198 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_fou_e3_1_fr.mp4 {"voix_brute_s": 16.7, "tempo": 1.0, "video_s": 16.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-21 00:15 UTC · run 44842439888
### commandes/perso_sous_promotion_d8_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/sous_promotion_d8_1.mp4 {"voix_brute_s": 18.3, "tempo": 1.0, "video_s": 18.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 38, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_sous_promotion_d8_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/sous_promotion_d8_1_fr.mp4 {"voix_brute_s": 17.2, "tempo": 1.0, "video_s": 17.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 37, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_fou_e3_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_fou_e3_1.mp4 {"voix_brute_s": 14.2, "tempo": 1.0, "video_s": 14.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 34, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_fou_e3_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_fou_e3_1_fr.mp4 {"voix_brute_s": 16.7, "tempo": 1.0, "video_s": 16.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 46, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-21 00:23 UTC · run 44843334271
### commandes/perso_sous_promotion_d8_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/sous_promotion_d8_1.mp4 {"voix_brute_s": 18.3, "tempo": 1.0, "video_s": 18.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 38, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-11-22 00:03 UTC · run 44964696982
### commandes/perso_dames_cavalier_c4_1.json
    voix générée : 149 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_cavalier_c4_1.mp4 {"voix_brute_s": 12.3, "tempo": 1.0, "video_s": 12.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 29, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_d6_1.json
    voix générée : 155 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_d6_1.mp4 {"voix_brute_s": 13.5, "tempo": 1.0, "video_s": 13.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 33, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_fourchette_d6_1_fr.json
    voix générée : 179 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_d6_1_fr.mp4 {"voix_brute_s": 15.1, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 33, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_quiz_tour_clouee_c4_1.json
    voix générée : 153 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_tour_clouee_c4_1.mp4 {"voix_brute_s": 12.8, "tempo": 1.0, "video_s": 12.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 25, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_libre_e6_1.json
    voix générée : 130 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_e6_1.mp4 {"voix_brute_s": 11.2, "tempo": 1.0, "video_s": 11.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 25, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_libre_e6_1_fr.json
    voix générée : 148 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_e6_1_fr.mp4 {"voix_brute_s": 13.0, "tempo": 1.0, "video_s": 13.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 29, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-22 00:07 UTC · run 44965040606
### commandes/perso_pions_fourchette_d6_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_d6_1_fr.mp4 {"voix_brute_s": 15.1, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 33, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_quiz_tour_clouee_c4_1.json
    voix générée : 142 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_tour_clouee_c4_1.mp4 {"voix_brute_s": 12.7, "tempo": 1.0, "video_s": 12.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 24, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_libre_e6_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_e6_1_fr.mp4 {"voix_brute_s": 13.0, "tempo": 1.0, "video_s": 13.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 30, "minutage": "5 phrases, 4 coups, 0 pauses"}
## 2026-11-22 00:11 UTC · run 44965298279
### commandes/perso_quiz_tour_clouee_c4_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_tour_clouee_c4_1.mp4 {"voix_brute_s": 12.7, "tempo": 1.0, "video_s": 12.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 24, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-22 00:13 UTC · run 44965483573
### commandes/perso_quiz_tour_clouee_c4_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_tour_clouee_c4_1.mp4 {"voix_brute_s": 12.7, "tempo": 1.0, "video_s": 12.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 24, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-23 00:04 UTC · run 45086505756
### commandes/perso_pat_tour_h2_1.json
    voix générée : 150 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_tour_h2_1.mp4 {"voix_brute_s": 13.3, "tempo": 1.0, "video_s": 13.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 28, "minutage": "6 phrases, 3 coups, 0 pauses"}
### commandes/perso_pat_tour_h2_1_fr.json
    voix générée : 132 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_tour_h2_1_fr.mp4 {"voix_brute_s": 11.9, "tempo": 1.0, "video_s": 12.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 29, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_pions_pousser_e6_1.json
    voix générée : 141 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_pousser_e6_1.mp4 {"voix_brute_s": 12.2, "tempo": 1.0, "video_s": 12.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 27, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_pions_pousser_e6_1_fr.json
    voix générée : 158 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_pousser_e6_1_fr.mp4 {"voix_brute_s": 12.1, "tempo": 1.0, "video_s": 12.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_quiz_fou_cavalier_b7_1.json
    voix générée : 170 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_fou_cavalier_b7_1.mp4 {"voix_brute_s": 15.0, "tempo": 1.0, "video_s": 15.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 32, "minutage": "6 phrases, 2 coups, 0 pauses"}
### commandes/perso_tour_deux_pieces_e6_1.json
    voix générée : 173 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_deux_pieces_e6_1.mp4 {"voix_brute_s": 15.8, "tempo": 1.0, "video_s": 15.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 33, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-23 00:09 UTC · run 45087021460
### commandes/perso_pat_tour_h2_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_tour_h2_1_fr.mp4 {"voix_brute_s": 11.9, "tempo": 1.0, "video_s": 12.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 29, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_pions_pousser_e6_1_fr.json
    voix générée : 162 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_pousser_e6_1_fr.mp4 {"voix_brute_s": 11.0, "tempo": 1.0, "video_s": 11.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 37, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_quiz_fou_cavalier_b7_1.json
    voix générée : 178 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quiz_fou_cavalier_b7_1.mp4 {"voix_brute_s": 15.8, "tempo": 1.0, "video_s": 15.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 35, "minutage": "6 phrases, 2 coups, 0 pauses"}
### commandes/perso_tour_deux_pieces_e6_1.json
    voix générée : 179 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_deux_pieces_e6_1.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 33, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-23 00:13 UTC · run 45087444530
### commandes/perso_pions_pousser_e6_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_pousser_e6_1_fr.mp4 {"voix_brute_s": 11.0, "tempo": 1.0, "video_s": 11.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 37, "minutage": "5 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_deux_pieces_e6_1.json
    voix générée : 184 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_deux_pieces_e6_1.mp4 {"voix_brute_s": 15.6, "tempo": 1.0, "video_s": 15.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 35, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-11-24 00:03 UTC · run 45293927247
### commandes/perso_dames_fou_c2_1.json
    voix générée : 163 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_fou_c2_1.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_fou_c2_1_fr.json
    voix générée : 183 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_fou_c2_1_fr.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 36, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_perpetuel_f8_1.json
    voix générée : 175 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/perpetuel_f8_1.mp4 {"voix_brute_s": 14.9, "tempo": 1.0, "video_s": 14.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 32, "minutage": "8 phrases, 3 coups, 0 pauses"}
### commandes/perso_pions_fourchette_f4_1.json
    voix générée : 185 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_f4_1.mp4 {"voix_brute_s": 15.5, "tempo": 1.0, "video_s": 15.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 39, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_libre_a3_1.json
    voix générée : 137 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_a3_1.mp4 {"voix_brute_s": 11.9, "tempo": 1.0, "video_s": 12.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 26, "minutage": "5 phrases, 2 coups, 0 pauses"}
### commandes/perso_tour_libre_a3_1_fr.json
    voix générée : 151 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_a3_1_fr.mp4 {"voix_brute_s": 11.7, "tempo": 1.0, "video_s": 11.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 33, "minutage": "5 phrases, 2 coups, 0 pauses"}
## 2026-11-24 00:10 UTC · run 45294811122
### commandes/perso_dames_fou_c2_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_fou_c2_1.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_fou_c2_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_fou_c2_1_fr.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 36, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_perpetuel_f8_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/perpetuel_f8_1.mp4 {"voix_brute_s": 14.9, "tempo": 1.0, "video_s": 14.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 32, "minutage": "8 phrases, 3 coups, 0 pauses"}
### commandes/perso_pions_fourchette_f4_1.json
    voix générée : 195 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pions_fourchette_f4_1.mp4 {"voix_brute_s": 15.8, "tempo": 1.0, "video_s": 15.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 41, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_libre_a3_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_a3_1.mp4 {"voix_brute_s": 11.9, "tempo": 1.0, "video_s": 12.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 26, "minutage": "5 phrases, 2 coups, 0 pauses"}
## 2026-11-25 00:06 UTC · run 45515268741
### commandes/perso_deux_cavaliers_h8_1.json
    voix générée : 123 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_h8_1.mp4 {"voix_brute_s": 9.8, "tempo": 1.0, "video_s": 9.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 22, "minutage": "5 phrases, 2 coups, 0 pauses"}
### commandes/perso_pat_dame_h4_1.json
    voix générée : 181 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_dame_h4_1.mp4 {"voix_brute_s": 15.0, "tempo": 1.0, "video_s": 15.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 33, "minutage": "7 phrases, 3 coups, 0 pauses"}
### commandes/perso_pat_dame_h4_1_fr.json
    voix générée : 162 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_dame_h4_1_fr.mp4 {"voix_brute_s": 13.3, "tempo": 1.0, "video_s": 13.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 34, "minutage": "6 phrases, 3 coups, 0 pauses"}
### commandes/perso_quel_echec_a5_1.json
    voix générée : 150 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quel_echec_a5_1.mp4 {"voix_brute_s": 15.1, "tempo": 1.0, "video_s": 15.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 30, "minutage": "7 phrases, 2 coups, 0 pauses"}
### commandes/perso_tour_double_f6_1.json
    voix générée : 180 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_double_f6_1.mp4 {"voix_brute_s": 14.5, "tempo": 1.0, "video_s": 14.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 33, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_double_f6_1_fr.json
    voix générée : 178 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_double_f6_1_fr.mp4 {"voix_brute_s": 16.5, "tempo": 1.0, "video_s": 16.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 33, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-11-25 00:11 UTC · run 45515992559
### commandes/perso_pat_dame_h4_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_dame_h4_1.mp4 {"voix_brute_s": 15.0, "tempo": 1.0, "video_s": 15.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 33, "minutage": "7 phrases, 3 coups, 0 pauses"}
### commandes/perso_pat_dame_h4_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/pat_dame_h4_1_fr.mp4 {"voix_brute_s": 13.3, "tempo": 1.0, "video_s": 13.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 34, "minutage": "6 phrases, 3 coups, 0 pauses"}
### commandes/perso_tour_double_f6_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_double_f6_1.mp4 {"voix_brute_s": 14.5, "tempo": 1.0, "video_s": 14.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 33, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-11-25 00:15 UTC · run 45516434706
### commandes/perso_tour_double_f6_1.json
    voix générée : 191 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_double_f6_1.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 35, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-11-25 00:18 UTC · run 45516926825
### commandes/perso_tour_double_f6_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_double_f6_1.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 35, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-11-26 00:04 UTC · run 45725996149
### commandes/perso_dames_fou_g3_1.json
    voix générée : 181 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_fou_g3_1.mp4 {"voix_brute_s": 16.0, "tempo": 1.0, "video_s": 16.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 34, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_fou_g3_1_fr.json
    voix générée : 193 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_fou_g3_1_fr.mp4 {"voix_brute_s": 17.0, "tempo": 1.0, "video_s": 17.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 37, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_ne_pas_pater_e1_1.json
    voix générée : 136 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/ne_pas_pater_e1_1.mp4 {"voix_brute_s": 13.0, "tempo": 1.0, "video_s": 13.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 26, "minutage": "6 phrases, 2 coups, 0 pauses"}
### commandes/perso_perpetuel_e8_1.json
    voix générée : 212 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/perpetuel_e8_1.mp4 {"voix_brute_s": 21.1, "tempo": 1.0, "video_s": 21.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 40, "minutage": "11 phrases, 5 coups, 0 pauses"}
### commandes/perso_tour_libre_f5_1.json
    voix générée : 172 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_f5_1.mp4 {"voix_brute_s": 14.7, "tempo": 1.0, "video_s": 14.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 33, "minutage": "7 phrases, 2 coups, 0 pauses"}
### commandes/perso_tour_libre_f5_1_fr.json
    voix générée : 187 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_f5_1_fr.mp4 {"voix_brute_s": 14.8, "tempo": 1.0, "video_s": 14.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 41, "minutage": "7 phrases, 2 coups, 0 pauses"}
## 2026-11-26 00:09 UTC · run 45726619805
### commandes/perso_dames_fou_g3_1_fr.json
    voix générée : 195 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_fou_g3_1_fr.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 43, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_libre_f5_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_f5_1_fr.mp4 {"voix_brute_s": 14.8, "tempo": 1.0, "video_s": 14.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 41, "minutage": "7 phrases, 2 coups, 0 pauses"}
## 2026-11-26 00:13 UTC · run 45727026684
### commandes/perso_dames_fou_g3_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_fou_g3_1_fr.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 38, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-11-26 11:03 UTC · run 45806993524
### commandes/perso_dames_fou_g3_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_fou_g3_1_fr.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 43, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_ne_pas_pater_e1_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/ne_pas_pater_e1_1.mp4 {"voix_brute_s": 13.0, "tempo": 1.0, "video_s": 13.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 26, "minutage": "6 phrases, 2 coups, 0 pauses"}
### commandes/perso_tour_libre_f5_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_f5_1.mp4 {"voix_brute_s": 14.7, "tempo": 1.0, "video_s": 14.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 33, "minutage": "7 phrases, 2 coups, 0 pauses"}
## 2026-11-27 00:06 UTC · run 45914605948
### commandes/perso_cavalier_double_e3_1.json
    voix générée : 114 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavalier_double_e3_1.mp4 {"voix_brute_s": 11.4, "tempo": 1.0, "video_s": 11.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 21, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_cavalier_double_e3_1_fr.json
    voix générée : 127 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavalier_double_e3_1_fr.mp4 {"voix_brute_s": 9.4, "tempo": 1.0, "video_s": 9.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 25, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_fausse_fourchette_b6_1.json
    voix générée : 177 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/fausse_fourchette_b6_1.mp4 {"voix_brute_s": 17.0, "tempo": 1.0, "video_s": 17.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 39, "minutage": "7 phrases, 8 coups, 0 pauses"}
### commandes/perso_six_echecs_b2_1.json
    voix générée : 125 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/six_echecs_b2_1.mp4 {"voix_brute_s": 13.0, "tempo": 1.0, "video_s": 13.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 25, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_un_cavalier_chacun_c7_1.json
    voix générée : 97 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_chacun_c7_1.mp4 {"voix_brute_s": 8.6, "tempo": 1.0, "video_s": 8.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 18, "minutage": "4 phrases, 2 coups, 0 pauses"}
### commandes/perso_un_cavalier_chacun_c7_1_fr.json
    voix générée : 111 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_chacun_c7_1_fr.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 19, "minutage": "4 phrases, 2 coups, 0 pauses"}
## 2026-11-27 00:11 UTC · run 45915151356
### commandes/perso_cavalier_double_e3_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavalier_double_e3_1.mp4 {"voix_brute_s": 11.4, "tempo": 1.0, "video_s": 11.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 21, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_cavalier_double_e3_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavalier_double_e3_1_fr.mp4 {"voix_brute_s": 9.4, "tempo": 1.0, "video_s": 9.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 25, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_fausse_fourchette_b6_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/fausse_fourchette_b6_1.mp4 {"voix_brute_s": 17.0, "tempo": 1.0, "video_s": 17.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 39, "minutage": "7 phrases, 8 coups, 0 pauses"}
### commandes/perso_six_echecs_b2_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/six_echecs_b2_1.mp4 {"voix_brute_s": 13.0, "tempo": 1.0, "video_s": 13.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 25, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_un_cavalier_chacun_c7_1.json
    voix générée : 105 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_chacun_c7_1.mp4 {"voix_brute_s": 10.3, "tempo": 1.0, "video_s": 10.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 19, "minutage": "5 phrases, 2 coups, 0 pauses"}
### commandes/perso_un_cavalier_chacun_c7_1_fr.json
    voix générée : 123 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_chacun_c7_1_fr.mp4 {"voix_brute_s": 11.0, "tempo": 1.0, "video_s": 11.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 20, "minutage": "5 phrases, 2 coups, 0 pauses"}
## 2026-11-27 00:15 UTC · run 45915599411
### commandes/perso_un_cavalier_chacun_c7_1.json
    voix générée : 99 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_chacun_c7_1.mp4 {"voix_brute_s": 9.4, "tempo": 1.0, "video_s": 9.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 19, "minutage": "4 phrases, 2 coups, 0 pauses"}
## 2026-11-27 09:37 UTC · run 45975093547
### commandes/perso_cavalier_double_e3_1_fr.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavalier_double_e3_1_fr.mp4 {"voix_brute_s": 9.4, "tempo": 1.0, "video_s": 9.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 25, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_fausse_fourchette_b6_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/fausse_fourchette_b6_1.mp4 {"voix_brute_s": 17.0, "tempo": 1.0, "video_s": 17.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 39, "minutage": "7 phrases, 8 coups, 0 pauses"}
### commandes/perso_six_echecs_b2_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/six_echecs_b2_1.mp4 {"voix_brute_s": 13.0, "tempo": 1.0, "video_s": 13.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 25, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_un_cavalier_chacun_c7_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_chacun_c7_1.mp4 {"voix_brute_s": 9.4, "tempo": 1.0, "video_s": 9.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 19, "minutage": "4 phrases, 2 coups, 0 pauses"}
### commandes/perso_un_cavalier_chacun_c7_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_chacun_c7_1_fr.mp4 {"voix_brute_s": 11.0, "tempo": 1.0, "video_s": 11.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 20, "minutage": "5 phrases, 2 coups, 0 pauses"}
## 2026-11-27 10:06 UTC · run 45979227607
### commandes/perso_dos_rang_e8_1.json
    voix générée : 123 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dos_rang_e8_1.mp4 {"voix_brute_s": 10.6, "tempo": 1.0, "video_s": 10.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 23, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_dos_rang_e8_1_fr.json
    voix générée : 142 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dos_rang_e8_1_fr.mp4 {"voix_brute_s": 12.0, "tempo": 1.0, "video_s": 12.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 26, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_etouffe_h8_1.json
    voix générée : 130 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/etouffe_h8_1.mp4 {"voix_brute_s": 10.9, "tempo": 1.0, "video_s": 10.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 27, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_etouffe_h8_1_fr.json
    voix générée : 155 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/etouffe_h8_1_fr.mp4 {"voix_brute_s": 11.0, "tempo": 1.0, "video_s": 11.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 38, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_methode_fourchette_d5_1.json
    voix générée : 355 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/methode_fourchette_d5_1.mp4 {"voix_brute_s": 28.7, "tempo": 1.0, "video_s": 28.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 67, "minutage": "12 phrases, 4 coups, 0 pauses"}
## 2026-11-28 00:05 UTC · run 46085907863
### commandes/perso_badge_tour_h6_1.json
    voix générée : 138 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_tour_h6_1.mp4 {"voix_brute_s": 10.7, "tempo": 1.0, "video_s": 10.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 30, "minutage": "6 phrases, 7 coups, 0 pauses"}
### commandes/perso_ne_pas_pater_tour_a4_1.json
    voix générée : 109 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/ne_pas_pater_tour_a4_1.mp4 {"voix_brute_s": 11.9, "tempo": 1.0, "video_s": 12.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 21, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_ne_pas_pater_tour_a4_1_fr.json
    voix générée : 124 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/ne_pas_pater_tour_a4_1_fr.mp4 {"voix_brute_s": 13.2, "tempo": 1.0, "video_s": 13.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 27, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_tour_libre_g3_1.json
    voix générée : 147 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_g3_1.mp4 {"voix_brute_s": 14.3, "tempo": 1.0, "video_s": 14.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 31, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_tour_libre_g3_1_fr.json
    voix générée : 172 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_g3_1_fr.mp4 {"voix_brute_s": 14.6, "tempo": 1.0, "video_s": 14.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 37, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_trois_echecs_e1_1.json
    voix générée : 294 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/trois_echecs_e1_1.mp4 {"voix_brute_s": 26.7, "tempo": 1.0, "video_s": 26.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 56, "minutage": "13 phrases, 16 coups, 0 pauses"}
## 2026-11-28 00:11 UTC · run 46086496738
### commandes/perso_badge_tour_h6_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_tour_h6_1.mp4 {"voix_brute_s": 10.7, "tempo": 1.0, "video_s": 10.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 30, "minutage": "6 phrases, 7 coups, 0 pauses"}
### commandes/perso_ne_pas_pater_tour_a4_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/ne_pas_pater_tour_a4_1.mp4 {"voix_brute_s": 11.9, "tempo": 1.0, "video_s": 12.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 21, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_ne_pas_pater_tour_a4_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/ne_pas_pater_tour_a4_1_fr.mp4 {"voix_brute_s": 13.2, "tempo": 1.0, "video_s": 13.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 27, "minutage": "5 phrases, 3 coups, 0 pauses"}
### commandes/perso_tour_libre_g3_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_g3_1.mp4 {"voix_brute_s": 14.3, "tempo": 1.0, "video_s": 14.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 31, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_tour_libre_g3_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_g3_1_fr.mp4 {"voix_brute_s": 14.6, "tempo": 1.0, "video_s": 14.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 37, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_trois_echecs_e1_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/trois_echecs_e1_1.mp4 {"voix_brute_s": 26.7, "tempo": 1.0, "video_s": 26.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 56, "minutage": "13 phrases, 16 coups, 0 pauses"}
## 2026-11-28 00:16 UTC · run 46086880588
### commandes/perso_badge_tour_h6_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_tour_h6_1.mp4 {"voix_brute_s": 10.7, "tempo": 1.0, "video_s": 10.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 30, "minutage": "6 phrases, 7 coups, 0 pauses"}
## 2026-11-28 10:18 UTC · run 46134471936
### commandes/perso_badge_tour_h6_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_tour_h6_1.mp4 {"voix_brute_s": 10.7, "tempo": 1.0, "video_s": 10.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 30, "minutage": "6 phrases, 7 coups, 0 pauses"}
## 2026-11-29 00:19 UTC · run 46205675475
### commandes/perso_abc_deux_pions_c6_1.json
    voix générée : 219 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/abc_deux_pions_c6_1.mp4 {"voix_brute_s": 23.8, "tempo": 1.0, "video_s": 23.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 44, "minutage": "13 phrases, 10 coups, 0 pauses"}
### commandes/perso_badge_fourchette_c4_1.json
    voix générée : 168 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_fourchette_c4_1.mp4 {"voix_brute_s": 14.9, "tempo": 1.0, "video_s": 14.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 34, "minutage": "6 phrases, 6 coups, 0 pauses"}
### commandes/perso_quelle_prend_dame_b4_1.json
    voix générée : 171 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quelle_prend_dame_b4_1.mp4 {"voix_brute_s": 15.4, "tempo": 1.0, "video_s": 15.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 31, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_quelle_prend_dame_b4_1_fr.json
    voix générée : 180 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quelle_prend_dame_b4_1_fr.mp4 {"voix_brute_s": 17.5, "tempo": 1.0, "video_s": 16.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 35, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_un_cavalier_pion_a3_1.json
    voix générée : 184 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_pion_a3_1.mp4 {"voix_brute_s": 20.3, "tempo": 1.0, "video_s": 20.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 41, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_un_cavalier_pion_a3_1_fr.json
    voix générée : 211 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_pion_a3_1_fr.mp4 {"voix_brute_s": 22.8, "tempo": 1.0, "video_s": 22.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 42, "minutage": "11 phrases, 8 coups, 0 pauses"}
## 2026-11-29 00:29 UTC · run 46206546249
### commandes/perso_abc_deux_pions_c6_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/abc_deux_pions_c6_1.mp4 {"voix_brute_s": 23.8, "tempo": 1.0, "video_s": 23.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 44, "minutage": "13 phrases, 10 coups, 0 pauses"}
### commandes/perso_badge_fourchette_c4_1.json
    voix générée : 187 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_fourchette_c4_1.mp4 {"voix_brute_s": 16.6, "tempo": 1.0, "video_s": 16.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 38, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_quelle_prend_dame_b4_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/quelle_prend_dame_b4_1.mp4 {"voix_brute_s": 15.4, "tempo": 1.0, "video_s": 15.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 31, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_quelle_prend_dame_b4_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/quelle_prend_dame_b4_1_fr.mp4 {"voix_brute_s": 17.5, "tempo": 1.0, "video_s": 16.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 35, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_un_cavalier_pion_a3_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_pion_a3_1.mp4 {"voix_brute_s": 20.3, "tempo": 1.0, "video_s": 20.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 41, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_un_cavalier_pion_a3_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/un_cavalier_pion_a3_1_fr.mp4 {"voix_brute_s": 22.8, "tempo": 1.0, "video_s": 22.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 42, "minutage": "11 phrases, 8 coups, 0 pauses"}
## 2026-11-29 22:51 UTC · run 46319993473
### commandes/test_voix29.json
    essai e_charlie IKne3meq5aSn9XLyUdCD 0.4
    essai f_will bIHbv24MWmeRgasZH58o 0.4
    OK /home/runner/work/blundercheck/blundercheck/sorties/echantillons {"versions": 0, "essais": 6}
## 2026-11-30 00:05 UTC · run 46326698939
### commandes/perso_badge_enfilade_d8_1.json
    voix générée : 166 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_enfilade_d8_1.mp4 {"voix_brute_s": 14.3, "tempo": 1.0, "video_s": 14.4, "voice_id": "TxGEqnHWrfWFTfGW9XjX", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 32, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_dame_offerte_e8_1.json
    voix générée : 202 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_offerte_e8_1.mp4 {"voix_brute_s": 20.1, "tempo": 1.0, "video_s": 20.1, "voice_id": "IKne3meq5aSn9XLyUdCD", "musique": "chicago.mp3", "mots_transcrits": 36, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_dame_offerte_e8_1_fr.json
    voix générée : 232 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_offerte_e8_1_fr.mp4 {"voix_brute_s": 20.3, "tempo": 1.0, "video_s": 20.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 44, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_quelle_prend_f1_1.json
    voix générée : 274 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quelle_prend_f1_1.mp4 {"voix_brute_s": 23.0, "tempo": 1.0, "video_s": 23.0, "voice_id": "TxGEqnHWrfWFTfGW9XjX", "musique": "got_him_from_behind.mp3", "mots_transcrits": 52, "minutage": "12 phrases, 10 coups, 0 pauses"}
### commandes/perso_tour_pat_b8_1.json
    voix générée : 242 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_pat_b8_1.mp4 {"voix_brute_s": 22.1, "tempo": 1.0, "video_s": 22.1, "voice_id": "IKne3meq5aSn9XLyUdCD", "musique": "baby_animals_playing.mp3", "mots_transcrits": 47, "minutage": "11 phrases, 9 coups, 0 pauses"}
### commandes/perso_tour_pat_b8_1_fr.json
    voix générée : 233 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_pat_b8_1_fr.mp4 {"voix_brute_s": 20.0, "tempo": 1.0, "video_s": 20.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 47, "minutage": "8 phrases, 9 coups, 0 pauses"}
## 2026-11-30 00:12 UTC · run 46327331303
### commandes/perso_badge_enfilade_d8_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_enfilade_d8_1.mp4 {"voix_brute_s": 14.3, "tempo": 1.0, "video_s": 14.4, "voice_id": "TxGEqnHWrfWFTfGW9XjX", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 32, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_dame_offerte_e8_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_offerte_e8_1.mp4 {"voix_brute_s": 20.1, "tempo": 1.0, "video_s": 20.1, "voice_id": "IKne3meq5aSn9XLyUdCD", "musique": "chicago.mp3", "mots_transcrits": 36, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_dame_offerte_e8_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_offerte_e8_1_fr.mp4 {"voix_brute_s": 20.3, "tempo": 1.0, "video_s": 20.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 44, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_quelle_prend_f1_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/quelle_prend_f1_1.mp4 {"voix_brute_s": 23.0, "tempo": 1.0, "video_s": 23.0, "voice_id": "TxGEqnHWrfWFTfGW9XjX", "musique": "got_him_from_behind.mp3", "mots_transcrits": 52, "minutage": "12 phrases, 10 coups, 0 pauses"}
### commandes/perso_tour_pat_b8_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_pat_b8_1.mp4 {"voix_brute_s": 22.1, "tempo": 1.0, "video_s": 22.1, "voice_id": "IKne3meq5aSn9XLyUdCD", "musique": "baby_animals_playing.mp3", "mots_transcrits": 47, "minutage": "11 phrases, 9 coups, 0 pauses"}
## 2026-11-30 00:16 UTC · run 46327822477
### commandes/perso_dame_offerte_e8_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_offerte_e8_1.mp4 {"voix_brute_s": 20.1, "tempo": 1.0, "video_s": 20.1, "voice_id": "IKne3meq5aSn9XLyUdCD", "musique": "chicago.mp3", "mots_transcrits": 36, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_dame_offerte_e8_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/dame_offerte_e8_1_fr.mp4 {"voix_brute_s": 20.3, "tempo": 1.0, "video_s": 20.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 44, "minutage": "10 phrases, 8 coups, 0 pauses"}
## 2026-12-01 00:05 UTC · run 46542105565
### commandes/perso_fou_pion_mat_c7_1.json
    voix générée : 213 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/fou_pion_mat_c7_1.mp4 {"voix_brute_s": 22.6, "tempo": 1.0, "video_s": 22.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 40, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_fou_pion_mat_c7_1_fr.json
    voix générée : 266 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/fou_pion_mat_c7_1_fr.mp4 {"voix_brute_s": 21.2, "tempo": 1.0, "video_s": 21.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 59, "minutage": "12 phrases, 8 coups, 0 pauses"}
### commandes/perso_ni_pion_ni_dame_a8_1.json
    voix générée : 215 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/ni_pion_ni_dame_a8_1.mp4 {"voix_brute_s": 23.1, "tempo": 1.0, "video_s": 23.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 38, "minutage": "13 phrases, 10 coups, 0 pauses"}
### commandes/perso_quelle_prend_e5_1.json
    voix générée : 198 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quelle_prend_e5_1.mp4 {"voix_brute_s": 18.7, "tempo": 1.0, "video_s": 18.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 35, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_quelle_prend_e5_1_fr.json
    voix générée : 223 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/quelle_prend_e5_1_fr.mp4 {"voix_brute_s": 19.0, "tempo": 1.0, "video_s": 19.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 40, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_site_gaffe_f6_1.json
    voix générée : 234 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/site_gaffe_f6_1.mp4 {"voix_brute_s": 19.0, "tempo": 1.0, "video_s": 19.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 45, "minutage": "8 phrases, 6 coups, 0 pauses"}
## 2026-12-01 13:35 UTC · run 46654520568
### commandes/perso_quelle_prend_e5_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/quelle_prend_e5_1.mp4 {"voix_brute_s": 18.7, "tempo": 1.0, "video_s": 18.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 35, "minutage": "11 phrases, 6 coups, 0 pauses"}
## 2026-12-02 00:07 UTC · run 46775941138
### commandes/perso_badge_promo_f8_1.json
    voix générée : 152 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_promo_f8_1.mp4 {"voix_brute_s": 14.5, "tempo": 1.0, "video_s": 14.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 31, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_cavalier_f6_1.json
    voix générée : 238 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_cavalier_f6_1.mp4 {"voix_brute_s": 22.7, "tempo": 1.0, "video_s": 22.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 45, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_dames_cavalier_f6_1_fr.json
    voix générée : 296 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_cavalier_f6_1_fr.mp4 {"voix_brute_s": 23.6, "tempo": 1.0, "video_s": 23.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 55, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_sans_pat_a1_1.json
    voix générée : 175 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/sans_pat_a1_1.mp4 {"voix_brute_s": 18.7, "tempo": 1.0, "video_s": 18.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_tour_libre_b2_1.json
    voix générée : 204 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_b2_1.mp4 {"voix_brute_s": 19.8, "tempo": 1.0, "video_s": 19.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 39, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_libre_b2_1_fr.json
    voix générée : 253 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_b2_1_fr.mp4 {"voix_brute_s": 21.8, "tempo": 1.0, "video_s": 21.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 51, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-02 00:13 UTC · run 46776891840
### commandes/perso_badge_promo_f8_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_promo_f8_1.mp4 {"voix_brute_s": 14.5, "tempo": 1.0, "video_s": 14.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 31, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_dames_cavalier_f6_1.json
    voix générée : 238 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_cavalier_f6_1.mp4 {"voix_brute_s": 21.9, "tempo": 1.0, "video_s": 22.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 45, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_dames_cavalier_f6_1_fr.json
    voix générée : 296 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/dames_cavalier_f6_1_fr.mp4 {"voix_brute_s": 23.8, "tempo": 1.0, "video_s": 23.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 54, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_sans_pat_a1_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/sans_pat_a1_1.mp4 {"voix_brute_s": 18.7, "tempo": 1.0, "video_s": 18.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_tour_libre_b2_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_b2_1.mp4 {"voix_brute_s": 19.8, "tempo": 1.0, "video_s": 19.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 39, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_tour_libre_b2_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/tour_libre_b2_1_fr.mp4 {"voix_brute_s": 21.8, "tempo": 1.0, "video_s": 21.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 51, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-02 09:23 UTC · run 46849676970
### commandes/perso_exemple_clair_dame_1.json
    voix générée : 354 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_dame_1.mp4 {"voix_brute_s": 28.7, "tempo": 1.0, "video_s": 28.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 70, "minutage": "8 phrases, 3 coups, 0 pauses"}
## 2026-12-02 09:26 UTC · run 46850838761
### commandes/perso_exemple_clair_dame_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_dame_1.mp4 {"voix_brute_s": 28.7, "tempo": 1.0, "video_s": 28.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 70, "minutage": "8 phrases, 3 coups, 0 pauses"}
## 2026-12-02 09:35 UTC · run 46852350193
### commandes/perso_exemple_clair_dame_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_dame_1.mp4 {"voix_brute_s": 28.7, "tempo": 1.0, "video_s": 28.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 70, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-02 09:46 UTC · run 46854259625
### commandes/perso_exemple_clair_dame_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_dame_1.mp4 {"voix_brute_s": 28.7, "tempo": 1.0, "video_s": 28.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 70, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-02 09:49 UTC · run 46854663971
### commandes/perso_exemple_clair_dame_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_dame_1.mp4 {"voix_brute_s": 28.7, "tempo": 1.0, "video_s": 28.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 70, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-02 09:52 UTC · run 46855135318
### commandes/perso_exemple_clair_dame_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_dame_1.mp4 {"voix_brute_s": 28.7, "tempo": 1.0, "video_s": 28.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 70, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-02 10:11 UTC · run 46856493071
### commandes/perso_exemple_clair_dames_1.json
ÉCHEC :
    voix générée : 264 caractères
    Traceback (most recent call last):
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 250, in <module>
        res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle, "gaffe": gaffe, "test_voix": test_voix,
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 155, in video_voix
        coach.run(spec, muet, fx, tempo)
      File "/home/runner/work/blundercheck/blundercheck/outils/coach.py", line 386, in run
        mv = b.parse_san(san)
             ^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/chess/__init__.py", line 3207, in parse_san
        raise IllegalMoveError(f"illegal san: {san!r} in {self.fen()}")
    chess.IllegalMoveError: illegal san: 'Ke7' in 4k1K1/3q4/8/8/4N3/7Q/8/8 w - - 1 2
### commandes/perso_exemple_clair_pat_1.json
    voix générée : 209 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_pat_1.mp4 {"voix_brute_s": 19.5, "tempo": 1.0, "video_s": 19.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 40, "minutage": "7 phrases, 5 coups, 0 pauses"}
### commandes/perso_exemple_clair_promo_1.json
ÉCHEC :
    voix générée : 238 caractères
    Traceback (most recent call last):
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 250, in <module>
        res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle, "gaffe": gaffe, "test_voix": test_voix,
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 155, in video_voix
        coach.run(spec, muet, fx, tempo)
      File "/home/runner/work/blundercheck/blundercheck/outils/coach.py", line 386, in run
        mv = b.parse_san(san)
             ^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/chess/__init__.py", line 3207, in parse_san
        raise IllegalMoveError(f"illegal san: {san!r} in {self.fen()}")
    chess.IllegalMoveError: illegal san: 'f8=Q+' in 5RK1/3k4/7r/8/8/8/8/7N w - - 1 3
### commandes/perso_exemple_clair_tour_1.json
    voix générée : 233 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_tour_1.mp4 {"voix_brute_s": 21.6, "tempo": 1.0, "video_s": 21.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 46, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-02 10:18 UTC · run 46859461629
### commandes/perso_exemple_clair_dames_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_dames_1.mp4 {"voix_brute_s": 22.2, "tempo": 1.0, "video_s": 22.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 49, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_exemple_clair_promo_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_clair_promo_1.mp4 {"voix_brute_s": 21.5, "tempo": 1.0, "video_s": 21.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 45, "minutage": "7 phrases, 6 coups, 0 pauses"}
## 2026-12-02 10:36 UTC · run 46862562834
### commandes/perso_exemple_vrai_albin_1.json
    voix générée : 346 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_vrai_albin_1.mp4 {"voix_brute_s": 25.7, "tempo": 1.0, "video_s": 25.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 62, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_exemple_vrai_englund_1.json
    voix générée : 392 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_vrai_englund_1.mp4 {"voix_brute_s": 30.7, "tempo": 1.0, "video_s": 30.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 78, "minutage": "10 phrases, 4 coups, 0 pauses"}
## 2026-12-02 10:46 UTC · run 46864412101
### commandes/perso_exemple_vrai_albin_1.json
    voix générée : 215 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_vrai_albin_1.mp4 {"voix_brute_s": 17.9, "tempo": 1.0, "video_s": 18.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 35, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_exemple_vrai_englund_1.json
    voix générée : 229 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_vrai_englund_1.mp4 {"voix_brute_s": 18.2, "tempo": 1.0, "video_s": 18.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-12-02 10:52 UTC · run 46865413390
### commandes/perso_exemple_vrai_albin_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_vrai_albin_1.mp4 {"voix_brute_s": 17.9, "tempo": 1.0, "video_s": 18.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 35, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_exemple_vrai_englund_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_vrai_englund_1.mp4 {"voix_brute_s": 18.2, "tempo": 1.0, "video_s": 18.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-12-03 00:05 UTC · run 47000258343
### commandes/perso_exemple_vrai_albin_1_fr.json
    voix générée : 220 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_vrai_albin_1_fr.mp4 {"voix_brute_s": 20.4, "tempo": 1.0, "video_s": 20.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 35, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_exemple_vrai_englund_1_fr.json
    voix générée : 249 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/exemple_vrai_englund_1_fr.mp4 {"voix_brute_s": 22.0, "tempo": 1.0, "video_s": 22.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 46, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_petrov_run_block_1.json
    voix générée : 330 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/petrov_run_block_1.mp4 {"voix_brute_s": 29.1, "tempo": 1.0, "video_s": 29.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 61, "minutage": "11 phrases, 10 coups, 0 pauses"}
### commandes/perso_rubinstein_dame_c7_1.json
    voix générée : 260 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/rubinstein_dame_c7_1.mp4 {"voix_brute_s": 21.9, "tempo": 1.0, "video_s": 22.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 53, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-03 00:11 UTC · run 47000972906
### commandes/perso_petrov_run_block_1.json
    voix générée : 266 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/petrov_run_block_1.mp4 {"voix_brute_s": 25.1, "tempo": 1.0, "video_s": 25.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 47, "minutage": "9 phrases, 10 coups, 0 pauses"}
### commandes/perso_rubinstein_dame_c7_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/rubinstein_dame_c7_1.mp4 {"voix_brute_s": 21.9, "tempo": 1.0, "video_s": 22.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 53, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-04 00:09 UTC · run 47233610794
### commandes/perso_badge_hollandais_h6_1.json
    voix générée : 191 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_hollandais_h6_1.mp4 {"voix_brute_s": 17.4, "tempo": 1.0, "video_s": 17.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 35, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_badge_hollandais_h6_1_fr.json
ÉCHEC :
    voix générée : 221 caractères
    Traceback (most recent call last):
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 250, in <module>
        res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle, "gaffe": gaffe, "test_voix": test_voix,
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 155, in video_voix
        coach.run(spec, muet, fx, tempo)
      File "/home/runner/work/blundercheck/blundercheck/outils/coach.py", line 386, in run
        mv = b.parse_san(san)
             ^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/chess/__init__.py", line 3207, in parse_san
        raise IllegalMoveError(f"illegal san: {san!r} in {self.fen()}")
    chess.IllegalMoveError: illegal san: 'Rh6' in rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
### commandes/perso_canne_en_1.json
    voix générée : 302 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/canne_en_1.mp4 {"voix_brute_s": 28.9, "tempo": 1.0, "video_s": 28.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 60, "minutage": "13 phrases, 10 coups, 0 pauses"}
### commandes/perso_krause_echec_1_fr.json
    voix générée : 251 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/krause_echec_1_fr.mp4 {"voix_brute_s": 21.3, "tempo": 1.0, "video_s": 21.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 45, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_noe_en_1.json
    voix générée : 266 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/noe_en_1.mp4 {"voix_brute_s": 23.8, "tempo": 1.0, "video_s": 23.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 50, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_site_dragon_g4_1.json
    voix générée : 216 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/site_dragon_g4_1.mp4 {"voix_brute_s": 17.6, "tempo": 1.0, "video_s": 17.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 37, "minutage": "8 phrases, 6 coups, 0 pauses"}
## 2026-12-04 00:16 UTC · run 47234752622
### commandes/perso_badge_hollandais_h6_1_fr.json
    voix générée : 231 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_hollandais_h6_1_fr.mp4 {"voix_brute_s": 19.0, "tempo": 1.0, "video_s": 19.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 45, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_canne_en_1.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/canne_en_1.mp4 {"voix_brute_s": 28.9, "tempo": 1.0, "video_s": 28.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 60, "minutage": "13 phrases, 10 coups, 0 pauses"}
### commandes/perso_krause_echec_1_fr.json
    voix réutilisée (0 crédit)
    OK /home/runner/work/blundercheck/blundercheck/sorties/krause_echec_1_fr.mp4 {"voix_brute_s": 21.3, "tempo": 1.0, "video_s": 21.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 45, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-12-04 00:21 UTC · run 47235374194
### commandes/perso_canne_en_1.json
    voix générée : 288 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/canne_en_1.mp4 {"voix_brute_s": 28.2, "tempo": 1.0, "video_s": 28.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 57, "minutage": "10 phrases, 10 coups, 0 pauses"}
## 2026-12-05 00:15 UTC · run 47452821321
### commandes/perso_badge_dame_a4_1.json
    voix générée : 228 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_dame_a4_1.mp4 {"voix_brute_s": 18.3, "tempo": 1.0, "video_s": 18.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 46, "minutage": "10 phrases, 5 coups, 0 pauses"}
### commandes/perso_badge_dame_a4_1_fr.json
    voix générée : 261 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_dame_a4_1_fr.mp4 {"voix_brute_s": 18.7, "tempo": 1.0, "video_s": 18.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 57, "minutage": "10 phrases, 5 coups, 0 pauses"}
### commandes/perso_goring_reprise_1.json
    voix générée : 283 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/goring_reprise_1.mp4 {"voix_brute_s": 24.9, "tempo": 1.0, "video_s": 24.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 55, "minutage": "12 phrases, 12 coups, 0 pauses"}
### commandes/perso_percee_b6_1.json
    voix générée : 265 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_b6_1.mp4 {"voix_brute_s": 23.8, "tempo": 1.0, "video_s": 23.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 47, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_percee_b6_1_fr.json
    voix générée : 279 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/percee_b6_1_fr.mp4 {"voix_brute_s": 23.4, "tempo": 1.0, "video_s": 23.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 52, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_sicilienne_saut_d5_1.json
    voix générée : 211 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_saut_d5_1.mp4 {"voix_brute_s": 18.2, "tempo": 1.0, "video_s": 18.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 42, "minutage": "9 phrases, 8 coups, 0 pauses"}
## 2026-12-05 00:24 UTC · run 47454014679
### commandes/perso_goring_reprise_1.json
    voix générée : 305 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/goring_reprise_1.mp4 {"voix_brute_s": 26.6, "tempo": 1.0, "video_s": 26.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 60, "minutage": "12 phrases, 12 coups, 0 pauses"}
## 2026-12-06 00:07 UTC · run 47585978691
### commandes/perso_badge_horwitz_f6_1.json
    voix générée : 213 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_horwitz_f6_1.mp4 {"voix_brute_s": 17.8, "tempo": 1.0, "video_s": 17.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 41, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_badge_horwitz_f6_1_fr.json
    voix générée : 247 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/badge_horwitz_f6_1_fr.mp4 {"voix_brute_s": 18.2, "tempo": 1.0, "video_s": 18.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 53, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_capablanca_db2_1.json
    voix générée : 238 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/capablanca_db2_1.mp4 {"voix_brute_s": 23.3, "tempo": 1.0, "video_s": 23.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 45, "minutage": "10 phrases, 7 coups, 0 pauses"}
### commandes/perso_francaise_pion_d4_1.json
    voix générée : 267 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_pion_d4_1.mp4 {"voix_brute_s": 23.8, "tempo": 1.0, "video_s": 23.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 49, "minutage": "11 phrases, 10 coups, 0 pauses"}
### commandes/perso_peruvienne_1934_1.json
    voix générée : 256 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/peruvienne_1934_1.mp4 {"voix_brute_s": 23.1, "tempo": 1.0, "video_s": 23.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 48, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_peruvienne_1934_1_fr.json
    voix générée : 297 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/peruvienne_1934_1_fr.mp4 {"voix_brute_s": 25.0, "tempo": 1.0, "video_s": 25.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 55, "minutage": "11 phrases, 8 coups, 0 pauses"}
## 2026-12-07 00:04 UTC · run 47719840677
### commandes/perso_francaise_burn_e4_1.json
    voix générée : 257 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_burn_e4_1.mp4 {"voix_brute_s": 21.9, "tempo": 1.0, "video_s": 22.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 49, "minutage": "8 phrases, 5 coups, 0 pauses"}
### commandes/perso_francaise_burn_e4_1_fr.json
    voix générée : 220 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_burn_e4_1_fr.mp4 {"voix_brute_s": 17.8, "tempo": 1.0, "video_s": 17.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 42, "minutage": "7 phrases, 5 coups, 0 pauses"}
### commandes/perso_opera_dame_b8_1.json
    voix générée : 244 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/opera_dame_b8_1.mp4 {"voix_brute_s": 22.4, "tempo": 1.0, "video_s": 22.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 48, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_sans_pat_b6_1.json
    voix générée : 193 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/sans_pat_b6_1.mp4 {"voix_brute_s": 18.6, "tempo": 1.0, "video_s": 18.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 34, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_sans_pat_b6_1_fr.json
    voix générée : 219 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/sans_pat_b6_1_fr.mp4 {"voix_brute_s": 17.4, "tempo": 1.0, "video_s": 17.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 46, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_siberien_badge_h3_1.json
    voix générée : 202 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/siberien_badge_h3_1.mp4 {"voix_brute_s": 17.8, "tempo": 1.0, "video_s": 17.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 37, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-07 00:13 UTC · run 47720802805
### commandes/perso_opera_dame_b8_1.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/opera_dame_b8_1.mp4 {"voix_brute_s": 22.4, "tempo": 1.0, "video_s": 22.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 48, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-07 13:56 UTC · run 47835467284
### commandes/perso_test_cahier_7_12_1.json
    voix générée : 214 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_cahier_7_12_1.mp4 {"voix_brute_s": 17.0, "tempo": 1.0, "video_s": 17.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 41, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-07 14:12 UTC · run 47837555388
### commandes/perso_test_cahier_7_12_2.json
    voix générée : 221 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_cahier_7_12_2.mp4 {"voix_brute_s": 20.0, "tempo": 1.0, "video_s": 20.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 41, "minutage": "9 phrases, 10 coups, 0 pauses"}
## 2026-12-07 14:33 UTC · run 47843017891
### commandes/perso_test_cahier_7_12_3.json
    voix générée : 214 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_cahier_7_12_3.mp4 {"voix_brute_s": 18.0, "tempo": 1.0, "video_s": 18.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 41, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-07 14:48 UTC · run 47846040873
### commandes/perso_test_cahier_7_12_4.json
    voix générée : 201 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_cahier_7_12_4.mp4 {"voix_brute_s": 15.1, "tempo": 1.0, "video_s": 15.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 39, "minutage": "5 phrases, 6 coups, 0 pauses"}
## 2026-12-07 14:53 UTC · run 47847043504
### commandes/perso_test_cahier_7_12_5.json
    voix générée : 209 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_cahier_7_12_5.mp4 {"voix_brute_s": 18.2, "tempo": 1.0, "video_s": 18.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 38, "minutage": "9 phrases, 10 coups, 0 pauses"}
## 2026-12-07 15:09 UTC · run 47849416719
### commandes/perso_test_krause_bxf6_v2.json
    voix générée : 224 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_krause_bxf6_v2.mp4 {"voix_brute_s": 15.8, "tempo": 1.0, "video_s": 15.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 42, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_test_passant_decouverte_v2.json
    voix générée : 266 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_passant_decouverte_v2.mp4 {"voix_brute_s": 21.6, "tempo": 1.0, "video_s": 21.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 46, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_test_petrov_mat3_v2.json
    voix générée : 282 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_petrov_mat3_v2.mp4 {"voix_brute_s": 21.4, "tempo": 1.0, "video_s": 23.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 52, "minutage": "9 phrases, 5 coups, 1 pauses"}
### commandes/perso_test_vienne_stanley_v2.json
    voix générée : 209 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_vienne_stanley_v2.mp4 {"voix_brute_s": 15.3, "tempo": 1.0, "video_s": 15.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 39, "minutage": "6 phrases, 6 coups, 0 pauses"}
## 2026-12-07 15:14 UTC · run 47850576172
### commandes/perso_test_krause_bxf6_v3.json
    voix générée : 181 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_krause_bxf6_v3.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_test_vienne_stanley_v3.json
    voix générée : 184 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_vienne_stanley_v3.mp4 {"voix_brute_s": 14.3, "tempo": 1.0, "video_s": 14.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 34, "minutage": "6 phrases, 6 coups, 0 pauses"}
## 2026-12-07 15:16 UTC · run 47851572833
### commandes/perso_test_passant_decouverte_v3.json
    voix générée : 249 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_passant_decouverte_v3.mp4 {"voix_brute_s": 20.8, "tempo": 1.0, "video_s": 20.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 43, "minutage": "7 phrases, 6 coups, 0 pauses"}
## 2026-12-07 15:20 UTC · run 47852448692
### commandes/perso_test_passant_decouverte_v4.json
    voix générée : 193 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_passant_decouverte_v4.mp4 {"voix_brute_s": 17.2, "tempo": 1.0, "video_s": 17.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 34, "minutage": "7 phrases, 6 coups, 0 pauses"}
## 2026-12-07 15:36 UTC · run 47854722049
### commandes/perso_test_englund_court_v1.json
    voix générée : 118 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_englund_court_v1.mp4 {"voix_brute_s": 9.8, "tempo": 1.0, "video_s": 9.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 20, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-12-07 16:23 UTC · run 47865608956
### commandes/perso_test_englund_court_v2.json
    voix générée : 88 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_englund_court_v2.mp4 {"voix_brute_s": 7.9, "tempo": 1.0, "video_s": 8.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 16, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-12-07 16:26 UTC · run 47866209733
### commandes/perso_test_englund_court_v3.json
    voix générée : 97 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_englund_court_v3.mp4 {"voix_brute_s": 9.2, "tempo": 1.0, "video_s": 9.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 18, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-12-07 17:25 UTC · run 47876798883
### commandes/perso_test_englund_court_v4.json
    voix générée : 97 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_englund_court_v4.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 18, "minutage": "6 phrases, 4 coups, 0 pauses"}
## 2026-12-07 17:35 UTC · run 47880413889
### commandes/perso_test_fishing_pole_v1.json
    voix générée : 164 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_fishing_pole_v1.mp4 {"voix_brute_s": 13.5, "tempo": 1.0, "video_s": 13.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 32, "minutage": "5 phrases, 8 coups, 0 pauses"}
### commandes/perso_test_smith_morra_court_v1.json
    voix générée : 126 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_smith_morra_court_v1.mp4 {"voix_brute_s": 9.8, "tempo": 1.0, "video_s": 9.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 23, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_test_vienne_v4.json
ÉCHEC :
    voix générée : 160 caractères
    Traceback (most recent call last):
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 250, in <module>
        res = {"echantillons": lambda c: (echantillons(c), {}), "perso": video_voix, "coach": video_voix, "boucle": boucle, "gaffe": gaffe, "test_voix": test_voix,
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/fabrique.py", line 155, in video_voix
        coach.run(spec, muet, fx, tempo)
      File "/home/runner/work/blundercheck/blundercheck/outils/coach.py", line 389, in run
        mv = b.parse_san(san)
             ^^^^^^^^^^^^^^^^
      File "/home/runner/work/blundercheck/blundercheck/outils/chess/__init__.py", line 3207, in parse_san
        raise IllegalMoveError(f"illegal san: {san!r} in {self.fen()}")
    chess.IllegalMoveError: illegal san: 'Nxc2+' in r1b1k1nQ/pppp1p2/8/2bNp2p/2BnP1q1/7N/PPPP2PP/R1BK3R w q - 1 10
## 2026-12-07 17:49 UTC · run 47882411563
### commandes/perso_test_vienne_v4.json
    voix réutilisée (0 crédit)
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_vienne_v4.mp4 {"voix_brute_s": 12.7, "tempo": 1.0, "video_s": 12.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 31, "minutage": "6 phrases, 6 coups, 0 pauses"}
## 2026-12-07 18:19 UTC · run 47889040557
### commandes/perso_test_albin_v1.json
    voix générée : 149 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_albin_v1.mp4 {"voix_brute_s": 12.1, "tempo": 1.0, "video_s": 12.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 28, "minutage": "5 phrases, 6 coups, 0 pauses"}
### commandes/perso_test_dragon_dame_court_v1.json
    voix générée : 127 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_dragon_dame_court_v1.mp4 {"voix_brute_s": 10.1, "tempo": 1.0, "video_s": 10.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 25, "minutage": "4 phrases, 4 coups, 0 pauses"}
### commandes/perso_test_dragon_ng4_v1.json
    voix générée : 143 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_dragon_ng4_v1.mp4 {"voix_brute_s": 10.6, "tempo": 1.0, "video_s": 10.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 28, "minutage": "5 phrases, 6 coups, 0 pauses"}
### commandes/perso_test_ecossaise_v1.json
    voix générée : 145 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_ecossaise_v1.mp4 {"voix_brute_s": 12.1, "tempo": 1.0, "video_s": 12.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 27, "minutage": "5 phrases, 6 coups, 0 pauses"}
### commandes/perso_test_hollandaise_court_v1.json
    voix générée : 125 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_hollandaise_court_v1.mp4 {"voix_brute_s": 10.5, "tempo": 1.0, "video_s": 10.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 23, "minutage": "3 phrases, 4 coups, 0 pauses"}
### commandes/perso_test_petrov_court_v1.json
    voix générée : 122 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_petrov_court_v1.mp4 {"voix_brute_s": 9.5, "tempo": 1.0, "video_s": 9.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 22, "minutage": "4 phrases, 4 coups, 0 pauses"}
### commandes/perso_test_russe_court_v1.json
    voix générée : 106 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_russe_court_v1.mp4 {"voix_brute_s": 8.7, "tempo": 1.0, "video_s": 8.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 21, "minutage": "4 phrases, 4 coups, 0 pauses"}
## 2026-12-07 18:25 UTC · run 47890173421
### commandes/perso_test_albin_v2.json
    voix générée : 144 caractères
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_albin_v2.mp4 {"voix_brute_s": 11.4, "tempo": 1.0, "video_s": 11.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 28, "minutage": "5 phrases, 6 coups, 0 pauses"}
### commandes/perso_test_dragon_dame_court_v2.json
    voix générée : 112 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_dragon_dame_court_v2.mp4 {"voix_brute_s": 8.7, "tempo": 1.0, "video_s": 8.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 22, "minutage": "4 phrases, 4 coups, 0 pauses"}
### commandes/perso_test_dragon_ng4_v2.json
    voix générée : 148 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_dragon_ng4_v2.mp4 {"voix_brute_s": 13.3, "tempo": 1.0, "video_s": 13.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 28, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_test_hollandaise_court_v2.json
    voix générée : 112 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_hollandaise_court_v2.mp4 {"voix_brute_s": 9.1, "tempo": 1.0, "video_s": 9.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 21, "minutage": "3 phrases, 4 coups, 0 pauses"}
### commandes/perso_test_petrov_court_v2.json
    voix générée : 109 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_petrov_court_v2.mp4 {"voix_brute_s": 9.5, "tempo": 1.0, "video_s": 9.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 20, "minutage": "4 phrases, 4 coups, 0 pauses"}
### commandes/perso_test_russe_court_v2.json
    voix générée : 121 caractères
    OK /home/runner/work/blundercheck/blundercheck/sorties/test_russe_court_v2.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 24, "minutage": "4 phrases, 4 coups, 0 pauses"}
## 2026-12-08 00:05 UTC · run 47950183046
### commandes/perso_francaise_f2_mat_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 11.84 s -> 8.35 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_f2_mat_1.mp4 {"voix_brute_s": 8.3, "tempo": 1.0, "video_s": 8.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 28, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_francaise_f2_mat_1_fr.json
    voix générée : 150 caractères
    silences coupés : voix 11.84 s -> 9.88 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_f2_mat_1_fr.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 9.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 33, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_grec_mat_g6_1.json
    voix générée : 219 caractères
    silences coupés : voix 17.92 s -> 12.10 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/grec_mat_g6_1.mp4 {"voix_brute_s": 12.1, "tempo": 1.0, "video_s": 12.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 40, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_italienne_fourchette_b5_1.json
    voix générée : 220 caractères
    silences coupés : voix 18.88 s -> 12.94 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_fourchette_b5_1.mp4 {"voix_brute_s": 12.9, "tempo": 1.0, "video_s": 13.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 40, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_moderne_badge_a6_1.json
    voix générée : 230 caractères
    silences coupés : voix 19.28 s -> 13.57 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/moderne_badge_a6_1.mp4 {"voix_brute_s": 13.6, "tempo": 1.0, "video_s": 13.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 43, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_moderne_badge_a6_1_fr.json
    voix générée : 230 caractères
    silences coupés : voix 16.16 s -> 13.90 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/moderne_badge_a6_1_fr.mp4 {"voix_brute_s": 13.9, "tempo": 1.0, "video_s": 13.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 45, "minutage": "7 phrases, 6 coups, 0 pauses"}
## 2026-12-08 00:13 UTC · run 47951563981
### commandes/perso_francaise_f2_mat_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.08 s -> 9.63 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_f2_mat_1.mp4 {"voix_brute_s": 9.6, "tempo": 1.0, "video_s": 9.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 32, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_francaise_f2_mat_1_fr.json
    voix réutilisée (0 crédit)
    silences coupés : voix 11.84 s -> 9.88 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_f2_mat_1_fr.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 9.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 33, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_grec_mat_g6_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 17.92 s -> 12.10 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/grec_mat_g6_1.mp4 {"voix_brute_s": 12.1, "tempo": 1.0, "video_s": 12.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 40, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_italienne_fourchette_b5_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 18.88 s -> 12.94 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_fourchette_b5_1.mp4 {"voix_brute_s": 12.9, "tempo": 1.0, "video_s": 13.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 40, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_moderne_badge_a6_1_fr.json
    voix générée : 210 caractères
    silences coupés : voix 15.84 s -> 13.19 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/moderne_badge_a6_1_fr.mp4 {"voix_brute_s": 13.2, "tempo": 1.0, "video_s": 13.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 43, "minutage": "7 phrases, 6 coups, 0 pauses"}
## 2026-12-08 00:22 UTC · run 47952721206
### commandes/perso_francaise_f2_mat_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.08 s -> 9.73 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_f2_mat_1.mp4 {"voix_brute_s": 9.7, "tempo": 1.0, "video_s": 9.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 32, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_francaise_f2_mat_1_fr.json
    voix réutilisée (0 crédit)
    silences coupés : voix 11.84 s -> 9.90 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_f2_mat_1_fr.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 9.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 33, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_grec_mat_g6_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 17.92 s -> 12.25 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/grec_mat_g6_1.mp4 {"voix_brute_s": 12.3, "tempo": 1.0, "video_s": 12.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 40, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_italienne_fourchette_b5_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 18.88 s -> 12.92 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_fourchette_b5_1.mp4 {"voix_brute_s": 12.9, "tempo": 1.0, "video_s": 13.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 40, "minutage": "9 phrases, 8 coups, 0 pauses"}
## 2026-12-09 00:06 UTC · run 48192782697
### commandes/perso_deux_cavaliers_mat_h5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 17.52 s -> 12.02 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_mat_h5_1.mp4 {"voix_brute_s": 12.0, "tempo": 1.0, "video_s": 12.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 37, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_englund_tour_a1_1.json
    voix générée : 217 caractères
    silences coupés : voix 18.48 s -> 12.90 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/englund_tour_a1_1.mp4 {"voix_brute_s": 12.9, "tempo": 1.0, "video_s": 12.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 41, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_indienne_mat_f1_1.json
    voix générée : 168 caractères
    silences coupés : voix 14.96 s -> 9.96 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/indienne_mat_f1_1.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_indienne_mat_f1_1_fr.json
    voix générée : 176 caractères
    silences coupés : voix 13.92 s -> 12.64 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/indienne_mat_f1_1_fr.mp4 {"voix_brute_s": 12.6, "tempo": 1.0, "video_s": 12.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 44, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_najdorf_badge_d5_1.json
    voix générée : 194 caractères
    silences coupés : voix 17.68 s -> 12.95 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/najdorf_badge_d5_1.mp4 {"voix_brute_s": 12.9, "tempo": 1.0, "video_s": 13.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 35, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_najdorf_badge_d5_1_fr.json
    voix générée : 198 caractères
    silences coupés : voix 16.40 s -> 12.94 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/najdorf_badge_d5_1_fr.mp4 {"voix_brute_s": 12.9, "tempo": 1.0, "video_s": 13.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 35, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-09 00:12 UTC · run 48193735412
### commandes/perso_indienne_mat_f1_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 12.56 s -> 10.90 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/indienne_mat_f1_1_fr.mp4 {"voix_brute_s": 10.9, "tempo": 1.0, "video_s": 10.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 37, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_najdorf_badge_d5_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 17.68 s -> 12.24 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/najdorf_badge_d5_1.mp4 {"voix_brute_s": 12.2, "tempo": 1.0, "video_s": 12.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 34, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_najdorf_badge_d5_1_fr.json
    voix réutilisée (0 crédit)
    silences coupés : voix 16.40 s -> 12.29 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/najdorf_badge_d5_1_fr.mp4 {"voix_brute_s": 12.3, "tempo": 1.0, "video_s": 12.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 35, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-10 00:04 UTC · run 48436175449
### commandes/perso_elephant_fou_b4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 20.96 s -> 13.62 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/elephant_fou_b4_1.mp4 {"voix_brute_s": 13.6, "tempo": 1.0, "video_s": 13.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 46, "minutage": "13 phrases, 8 coups, 0 pauses"}
### commandes/perso_fajarowicz_dame_d1_1.json
    voix générée : 215 caractères
    silences coupés : voix 18.16 s -> 12.67 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/fajarowicz_dame_d1_1.mp4 {"voix_brute_s": 12.7, "tempo": 1.0, "video_s": 12.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 42, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_fajarowicz_dame_d1_1_fr.json
    voix générée : 217 caractères
    silences coupés : voix 18.88 s -> 13.88 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/fajarowicz_dame_d1_1_fr.mp4 {"voix_brute_s": 13.9, "tempo": 1.0, "video_s": 13.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 42, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_gambit_from_mat_g3_1.json
    voix générée : 172 caractères
    silences coupés : voix 15.44 s -> 10.03 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/gambit_from_mat_g3_1.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 34, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_gambit_from_mat_g3_1_fr.json
    voix générée : 186 caractères
    silences coupés : voix 15.12 s -> 13.42 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/gambit_from_mat_g3_1_fr.mp4 {"voix_brute_s": 13.4, "tempo": 1.0, "video_s": 13.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 48, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_magnus_smith_fou_f7_1.json
    voix générée : 167 caractères
    silences coupés : voix 14.88 s -> 10.05 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/magnus_smith_fou_f7_1.mp4 {"voix_brute_s": 10.1, "tempo": 1.0, "video_s": 10.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 34, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-10 00:10 UTC · run 48437080578
### commandes/perso_elephant_fou_b4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 19.04 s -> 12.65 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/elephant_fou_b4_1.mp4 {"voix_brute_s": 12.6, "tempo": 1.0, "video_s": 12.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 42, "minutage": "12 phrases, 8 coups, 0 pauses"}
### commandes/perso_fajarowicz_dame_d1_1_fr.json
    voix réutilisée (0 crédit)
    silences coupés : voix 18.88 s -> 14.43 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/fajarowicz_dame_d1_1_fr.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 43, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_magnus_smith_fou_f7_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 14.88 s -> 10.15 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/magnus_smith_fou_f7_1.mp4 {"voix_brute_s": 10.1, "tempo": 1.0, "video_s": 10.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 34, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-10 00:15 UTC · run 48437921449
### commandes/perso_fajarowicz_dame_d1_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 18.88 s -> 14.43 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/fajarowicz_dame_d1_1_fr.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 43, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_gambit_from_mat_g3_1_fr.json
    voix réutilisée (0 crédit)
    silences coupés : voix 15.12 s -> 12.67 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/gambit_from_mat_g3_1_fr.mp4 {"voix_brute_s": 12.7, "tempo": 1.0, "video_s": 12.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 44, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-10 00:26 UTC · run 48439541828
### commandes/perso_gambit_from_mat_g3_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 15.12 s -> 13.42 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/gambit_from_mat_g3_1_fr.mp4 {"voix_brute_s": 13.4, "tempo": 1.0, "video_s": 13.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 48, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-10 00:28 UTC · pièges · run 48439931485
### commandes/pieges/2026-12-10.json
    OK stock/pieges-candidats.md : 11 nouveaux pièges ajoutés, 46 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 20, 'variété': 186, 'gain < 3 pions': 1, 'pas une faute': 2}
## 2026-12-11 00:04 UTC · run 48678132677
### commandes/perso_busch_mat_f2_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.72 s -> 12.10 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/busch_mat_f2_1_fr.mp4 {"voix_brute_s": 12.1, "tempo": 1.0, "video_s": 12.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 37, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_caro_fourchette_pion_d4_1.json
    voix générée : 207 caractères
    silences coupés : voix 18.08 s -> 11.70 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/caro_fourchette_pion_d4_1.mp4 {"voix_brute_s": 11.7, "tempo": 1.0, "video_s": 11.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 38, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_evans_double_sacrifice_d8_1.json
    voix générée : 238 caractères
    silences coupés : voix 22.56 s -> 14.65 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/evans_double_sacrifice_d8_1.mp4 {"voix_brute_s": 14.6, "tempo": 1.0, "video_s": 14.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 46, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_londres_dame_piegee_d8_1.json
    voix générée : 233 caractères
    silences coupés : voix 22.00 s -> 14.42 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/londres_dame_piegee_d8_1.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 46, "minutage": "12 phrases, 8 coups, 0 pauses"}
### commandes/perso_londres_dame_piegee_d8_1_fr.json
    voix générée : 249 caractères
    silences coupés : voix 22.96 s -> 17.69 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/londres_dame_piegee_d8_1_fr.mp4 {"voix_brute_s": 17.7, "tempo": 1.0, "video_s": 17.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 55, "minutage": "12 phrases, 8 coups, 0 pauses"}
### commandes/perso_site_busch_mat_f2_1.json
    voix générée : 179 caractères
    silences coupés : voix 15.76 s -> 10.75 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/site_busch_mat_f2_1.mp4 {"voix_brute_s": 10.7, "tempo": 1.0, "video_s": 10.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 33, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-11 00:11 UTC · run 48679114394
### commandes/perso_busch_mat_f2_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 13.28 s -> 10.76 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/busch_mat_f2_1_fr.mp4 {"voix_brute_s": 10.8, "tempo": 1.0, "video_s": 10.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 32, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_evans_double_sacrifice_d8_1.json
    voix générée : 199 caractères
    silences coupés : voix 19.12 s -> 12.39 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/evans_double_sacrifice_d8_1.mp4 {"voix_brute_s": 12.4, "tempo": 1.0, "video_s": 12.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 37, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_londres_dame_piegee_d8_1_fr.json
    voix générée : 221 caractères
    silences coupés : voix 19.76 s -> 15.12 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/londres_dame_piegee_d8_1_fr.mp4 {"voix_brute_s": 15.1, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 50, "minutage": "12 phrases, 8 coups, 0 pauses"}
### commandes/perso_site_busch_mat_f2_1.json
    voix générée : 158 caractères
    silences coupés : voix 15.36 s -> 9.95 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/site_busch_mat_f2_1.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 28, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-11 00:15 UTC · run 48679791043
### commandes/perso_londres_dame_piegee_d8_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 19.76 s -> 14.87 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/londres_dame_piegee_d8_1_fr.mp4 {"voix_brute_s": 14.9, "tempo": 1.0, "video_s": 14.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 46, "minutage": "12 phrases, 8 coups, 0 pauses"}
### commandes/perso_site_busch_mat_f2_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 15.36 s -> 9.99 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/site_busch_mat_f2_1.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 28, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-12 00:05 UTC · run 48902930886
### commandes/perso_deux_cavaliers_mat_h5_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 18.00 s -> 14.27 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_mat_h5_1_fr.mp4 {"voix_brute_s": 14.3, "tempo": 1.0, "video_s": 14.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 43, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_grec_mat_g6_1_fr.json
    voix générée : 236 caractères
    silences coupés : voix 20.08 s -> 20.08 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/grec_mat_g6_1_fr.mp4 {"voix_brute_s": 20.1, "tempo": 1.0, "video_s": 20.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 42, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_halosar_cavalier_c7_1.json
    voix générée : 167 caractères
    silences coupés : voix 15.04 s -> 9.84 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/halosar_cavalier_c7_1.mp4 {"voix_brute_s": 9.8, "tempo": 1.0, "video_s": 9.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 29, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_petrov_fourchette_e5_1.json
    voix générée : 133 caractères
    silences coupés : voix 12.16 s -> 8.02 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/petrov_fourchette_e5_1.mp4 {"voix_brute_s": 8.0, "tempo": 1.0, "video_s": 8.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 25, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_stafford_dame_e4_1.json
    voix générée : 191 caractères
    silences coupés : voix 16.24 s -> 10.35 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/stafford_dame_e4_1.mp4 {"voix_brute_s": 10.3, "tempo": 1.0, "video_s": 10.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 34, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_tennison_dame_d8_1.json
    voix générée : 175 caractères
    silences coupés : voix 16.00 s -> 10.60 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/tennison_dame_d8_1.mp4 {"voix_brute_s": 10.6, "tempo": 1.0, "video_s": 10.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 33, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-12 00:10 UTC · run 48903546825
### commandes/perso_deux_cavaliers_mat_h5_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 16.96 s -> 13.64 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_mat_h5_1_fr.mp4 {"voix_brute_s": 13.6, "tempo": 1.0, "video_s": 13.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 37, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_grec_mat_g6_1_fr.json
    voix générée : 202 caractères
    silences coupés : voix 17.84 s -> 15.23 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/grec_mat_g6_1_fr.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 40, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_petrov_fourchette_e5_1.json
    voix générée : 170 caractères
    silences coupés : voix 13.76 s -> 9.36 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/petrov_fourchette_e5_1.mp4 {"voix_brute_s": 9.4, "tempo": 1.0, "video_s": 9.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-12-12 00:14 UTC · run 48904123808
### commandes/perso_deux_cavaliers_mat_h5_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 16.96 s -> 11.57 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_mat_h5_1_fr.mp4 {"voix_brute_s": 11.6, "tempo": 1.0, "video_s": 11.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 34, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_grec_mat_g6_1_fr.json
    voix réutilisée (0 crédit)
    silences coupés : voix 17.84 s -> 15.15 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/grec_mat_g6_1_fr.mp4 {"voix_brute_s": 15.1, "tempo": 1.0, "video_s": 15.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 40, "minutage": "8 phrases, 6 coups, 0 pauses"}
## 2026-12-12 00:18 UTC · pièges · run 48904660557
### commandes/pieges/recherche_12_12.json
    OK stock/pieges-candidats.md : 10 nouveaux pièges ajoutés, 56 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 31, 'variété': 178, 'pas une faute': 1}
## 2026-12-13 00:04 UTC · run 49043560086
### commandes/perso_carokann_fou_enferme_a4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 12.32 s -> 8.87 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/carokann_fou_enferme_a4_1.mp4 {"voix_brute_s": 8.9, "tempo": 1.0, "video_s": 8.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 30, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_catalane_fou_f2_1.json
    voix générée : 164 caractères
    silences coupés : voix 15.04 s -> 10.52 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/catalane_fou_f2_1.mp4 {"voix_brute_s": 10.5, "tempo": 1.0, "video_s": 10.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 33, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_deux_cavaliers_mat_g3_1.json
    voix générée : 199 caractères
    silences coupés : voix 18.64 s -> 11.47 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_mat_g3_1.mp4 {"voix_brute_s": 11.5, "tempo": 1.0, "video_s": 11.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 34, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_elephant_fou_b4_1_fr.json
    voix générée : 239 caractères
    silences coupés : voix 19.36 s -> 14.77 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/elephant_fou_b4_1_fr.mp4 {"voix_brute_s": 14.8, "tempo": 1.0, "video_s": 14.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 54, "minutage": "12 phrases, 8 coups, 0 pauses"}
### commandes/perso_magnus_smith_fou_f7_1_fr.json
    voix générée : 198 caractères
    silences coupés : voix 15.76 s -> 14.32 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/magnus_smith_fou_f7_1_fr.mp4 {"voix_brute_s": 14.3, "tempo": 1.0, "video_s": 14.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 45, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_site_dame_decouverte_d4_1.json
    voix générée : 171 caractères
    silences coupés : voix 14.24 s -> 9.13 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/site_dame_decouverte_d4_1.mp4 {"voix_brute_s": 9.1, "tempo": 1.0, "video_s": 9.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 30, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-13 00:10 UTC · run 49044097337
### commandes/perso_carokann_fou_enferme_a4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.80 s -> 10.28 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/carokann_fou_enferme_a4_1.mp4 {"voix_brute_s": 10.3, "tempo": 1.0, "video_s": 10.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 33, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_catalane_fou_f2_1.json
    voix générée : 140 caractères
    silences coupés : voix 12.80 s -> 8.74 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/catalane_fou_f2_1.mp4 {"voix_brute_s": 8.7, "tempo": 1.0, "video_s": 8.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 29, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_elephant_fou_b4_1_fr.json
    voix générée : 208 caractères
    silences coupés : voix 15.76 s -> 11.53 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/elephant_fou_b4_1_fr.mp4 {"voix_brute_s": 11.5, "tempo": 1.0, "video_s": 11.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 39, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_magnus_smith_fou_f7_1_fr.json
    voix générée : 168 caractères
    silences coupés : voix 14.16 s -> 14.13 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/magnus_smith_fou_f7_1_fr.mp4 {"voix_brute_s": 14.1, "tempo": 1.0, "video_s": 14.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 40, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-13 00:15 UTC · run 49044480361
### commandes/perso_catalane_fou_f2_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.48 s -> 9.60 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/catalane_fou_f2_1.mp4 {"voix_brute_s": 9.6, "tempo": 1.0, "video_s": 9.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 33, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-14 00:04 UTC · run 49182427739
### commandes/perso_alapin_clouage_d7_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 22.72 s -> 14.39 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/alapin_clouage_d7_1.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 49, "minutage": "13 phrases, 8 coups, 0 pauses"}
### commandes/perso_gambit_dame_coin_f3_1.json
    voix générée : 223 caractères
    silences coupés : voix 18.96 s -> 12.54 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/gambit_dame_coin_f3_1.mp4 {"voix_brute_s": 12.5, "tempo": 1.0, "video_s": 12.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 43, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_halosar_cavalier_c7_1_fr.json
    voix générée : 190 caractères
    silences coupés : voix 15.76 s -> 13.25 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/halosar_cavalier_c7_1_fr.mp4 {"voix_brute_s": 13.2, "tempo": 1.0, "video_s": 13.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 40, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_petrov_fourchette_e5_1_fr.json
    voix générée : 168 caractères
    silences coupés : voix 15.20 s -> 11.43 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/petrov_fourchette_e5_1_fr.mp4 {"voix_brute_s": 11.4, "tempo": 1.0, "video_s": 11.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 34, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_philidor_mat_f7_1.json
    voix générée : 182 caractères
    silences coupés : voix 14.72 s -> 9.93 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/philidor_mat_f7_1.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 35, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_stafford_dame_d1_1.json
    voix générée : 209 caractères
    silences coupés : voix 18.72 s -> 12.29 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/stafford_dame_d1_1.mp4 {"voix_brute_s": 12.3, "tempo": 1.0, "video_s": 12.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 39, "minutage": "10 phrases, 6 coups, 0 pauses"}
## 2026-12-14 00:10 UTC · run 49183077306
### commandes/perso_alapin_clouage_d7_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 22.72 s -> 14.39 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/alapin_clouage_d7_1.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 49, "minutage": "13 phrases, 8 coups, 0 pauses"}
### commandes/perso_petrov_fourchette_e5_1_fr.json
    voix générée : 155 caractères
    silences coupés : voix 12.96 s -> 9.86 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/petrov_fourchette_e5_1_fr.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 9.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 30, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_philidor_mat_f7_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 14.72 s -> 9.93 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/philidor_mat_f7_1.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 35, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-14 00:13 UTC · run 49183434822
### commandes/perso_petrov_fourchette_e5_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 12.96 s -> 10.60 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/petrov_fourchette_e5_1_fr.mp4 {"voix_brute_s": 10.6, "tempo": 1.0, "video_s": 10.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-12-15 00:03 UTC · run 49425281025
### commandes/perso_deux_cavaliers_mat_g3_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 18.80 s -> 14.70 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_mat_g3_1_fr.mp4 {"voix_brute_s": 14.7, "tempo": 1.0, "video_s": 14.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 43, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_englund_tour_a1_1_fr.json
    voix générée : 236 caractères
    silences coupés : voix 17.60 s -> 14.30 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/englund_tour_a1_1_fr.mp4 {"voix_brute_s": 14.3, "tempo": 1.0, "video_s": 14.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 48, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_mortimer_fourchette_e5_1.json
    voix générée : 199 caractères
    silences coupés : voix 17.12 s -> 11.19 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/mortimer_fourchette_e5_1.mp4 {"voix_brute_s": 11.2, "tempo": 1.0, "video_s": 11.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 38, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_philidor_intermediaire_e7_1.json
    voix générée : 201 caractères
    silences coupés : voix 17.52 s -> 11.24 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/philidor_intermediaire_e7_1.mp4 {"voix_brute_s": 11.2, "tempo": 1.0, "video_s": 11.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 39, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_russe_fourchette_pion_b5_1.json
    voix générée : 228 caractères
    silences coupés : voix 20.00 s -> 12.68 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/russe_fourchette_pion_b5_1.mp4 {"voix_brute_s": 12.7, "tempo": 1.0, "video_s": 12.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 42, "minutage": "12 phrases, 8 coups, 0 pauses"}
### commandes/perso_sicilienne_deux_fous_d3_1.json
    voix générée : 148 caractères
    silences coupés : voix 13.92 s -> 8.74 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_deux_fous_d3_1.mp4 {"voix_brute_s": 8.7, "tempo": 1.0, "video_s": 8.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 26, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-15 00:09 UTC · run 49426124949
### commandes/perso_deux_cavaliers_mat_g3_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 18.80 s -> 14.24 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/deux_cavaliers_mat_g3_1_fr.mp4 {"voix_brute_s": 14.2, "tempo": 1.0, "video_s": 14.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 41, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_englund_tour_a1_1_fr.json
    voix générée : 208 caractères
    silences coupés : voix 15.20 s -> 12.41 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/englund_tour_a1_1_fr.mp4 {"voix_brute_s": 12.4, "tempo": 1.0, "video_s": 12.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 44, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_sicilienne_deux_fous_d3_1.json
    voix générée : 177 caractères
    silences coupés : voix 15.04 s -> 10.13 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_deux_fous_d3_1.mp4 {"voix_brute_s": 10.1, "tempo": 1.0, "video_s": 10.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 31, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-15 21:35 UTC · pièges · run 49653101080
### commandes/pieges/recherche_15_12.json
    OK stock/pieges-candidats.md : 8 nouveaux pièges ajoutés, 64 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 41, 'variété': 169, 'gain < 3 pions': 1, 'pas une faute': 1}
## 2026-12-16 00:03 UTC · run 49679574708
### commandes/perso_blackmar_dame_donnee_d5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 17.36 s -> 11.17 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/blackmar_dame_donnee_d5_1.mp4 {"voix_brute_s": 11.2, "tempo": 1.0, "video_s": 11.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 38, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_englund_mat_e3_1.json
    voix générée : 156 caractères
    silences coupés : voix 14.00 s -> 9.38 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/englund_mat_e3_1.mp4 {"voix_brute_s": 9.4, "tempo": 1.0, "video_s": 9.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 29, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_gambit_dame_coin_f3_1_fr.json
    voix générée : 228 caractères
    silences coupés : voix 16.08 s -> 15.22 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/gambit_dame_coin_f3_1_fr.mp4 {"voix_brute_s": 15.2, "tempo": 1.0, "video_s": 15.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 49, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_italienne_fourchette_pion_b4_1.json
    voix générée : 215 caractères
    silences coupés : voix 19.76 s -> 12.82 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_fourchette_pion_b4_1.mp4 {"voix_brute_s": 12.8, "tempo": 1.0, "video_s": 12.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 39, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_mustang_dame_d1_1.json
    voix générée : 217 caractères
    silences coupés : voix 18.96 s -> 12.66 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/mustang_dame_d1_1.mp4 {"voix_brute_s": 12.7, "tempo": 1.0, "video_s": 12.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 43, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_philidor_mat_f7_1_fr.json
    voix générée : 186 caractères
    silences coupés : voix 16.40 s -> 11.92 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/philidor_mat_f7_1_fr.mp4 {"voix_brute_s": 11.9, "tempo": 1.0, "video_s": 12.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 45, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-16 00:08 UTC · run 49680389957
### commandes/perso_englund_mat_e3_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.00 s -> 9.32 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/englund_mat_e3_1.mp4 {"voix_brute_s": 9.3, "tempo": 1.0, "video_s": 9.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 29, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_gambit_dame_coin_f3_1_fr.json
    voix générée : 213 caractères
    silences coupés : voix 20.40 s -> 18.58 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/gambit_dame_coin_f3_1_fr.mp4 {"voix_brute_s": 18.6, "tempo": 1.0, "video_s": 18.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 52, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_philidor_mat_f7_1_fr.json
    voix générée : 176 caractères
    silences coupés : voix 14.08 s -> 10.35 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/philidor_mat_f7_1_fr.mp4 {"voix_brute_s": 10.3, "tempo": 1.0, "video_s": 10.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 33, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-16 00:12 UTC · run 49680915845
### commandes/perso_gambit_dame_coin_f3_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 18.40 s -> 12.18 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/gambit_dame_coin_f3_1_fr.mp4 {"voix_brute_s": 12.2, "tempo": 1.0, "video_s": 12.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 37, "minutage": "11 phrases, 6 coups, 0 pauses"}
## 2026-12-16 21:34 UTC · pièges · run 49910497407
### commandes/pieges/recherche_16_12.json
    OK stock/pieges-candidats.md : 8 nouveaux pièges ajoutés, 72 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 49, 'variété': 161, 'gain < 3 pions': 1, 'pas une faute': 1}
## 2026-12-17 00:04 UTC · run 49937496479
### commandes/perso_alapin_clouage_d7_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 19.76 s -> 14.67 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/alapin_clouage_d7_1_fr.mp4 {"voix_brute_s": 14.7, "tempo": 1.0, "video_s": 14.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 48, "minutage": "13 phrases, 8 coups, 0 pauses"}
### commandes/perso_cavaliers_fourchette_dame_c4_1.json
    voix générée : 207 caractères
    silences coupés : voix 18.88 s -> 11.85 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/cavaliers_fourchette_dame_c4_1.mp4 {"voix_brute_s": 11.8, "tempo": 1.0, "video_s": 11.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 39, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_scandinave_dame_piegee_a4_1.json
    voix générée : 178 caractères
    silences coupés : voix 14.72 s -> 9.84 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/scandinave_dame_piegee_a4_1.mp4 {"voix_brute_s": 9.8, "tempo": 1.0, "video_s": 9.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 34, "minutage": "9 phrases, 4 coups, 0 pauses"}
### commandes/perso_sicilienne_clouage_saut_d7_1.json
    voix générée : 227 caractères
    silences coupés : voix 20.32 s -> 12.96 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_clouage_saut_d7_1.mp4 {"voix_brute_s": 13.0, "tempo": 1.0, "video_s": 13.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 43, "minutage": "12 phrases, 6 coups, 0 pauses"}
### commandes/perso_sicilienne_deux_fous_d3_1_fr.json
    voix générée : 183 caractères
    silences coupés : voix 10.96 s -> 9.52 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_deux_fous_d3_1_fr.mp4 {"voix_brute_s": 9.5, "tempo": 1.0, "video_s": 9.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 34, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_winawer_dame_prend_b5_1.json
    voix générée : 192 caractères
    silences coupés : voix 16.24 s -> 10.55 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/winawer_dame_prend_b5_1.mp4 {"voix_brute_s": 10.5, "tempo": 1.0, "video_s": 10.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 36, "minutage": "9 phrases, 4 coups, 0 pauses"}
## 2026-12-18 00:05 UTC · run 50188927701
### commandes/perso_francaise_grec_mat_h7_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 16.64 s -> 11.02 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_grec_mat_h7_1.mp4 {"voix_brute_s": 11.0, "tempo": 1.0, "video_s": 11.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_francaise_tour_donnee_c1_1.json
    voix générée : 182 caractères
    silences coupés : voix 15.68 s -> 10.49 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_tour_donnee_c1_1.mp4 {"voix_brute_s": 10.5, "tempo": 1.0, "video_s": 10.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 35, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_italienne_echec_intermediaire_e7_1.json
    voix générée : 191 caractères
    silences coupés : voix 17.68 s -> 10.81 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_echec_intermediaire_e7_1.mp4 {"voix_brute_s": 10.8, "tempo": 1.0, "video_s": 10.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 37, "minutage": "12 phrases, 6 coups, 0 pauses"}
### commandes/perso_italienne_fourchette_b5_1_fr.json
    voix générée : 230 caractères
    silences coupés : voix 22.64 s -> 15.91 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_fourchette_b5_1_fr.mp4 {"voix_brute_s": 15.9, "tempo": 1.0, "video_s": 16.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 49, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_mustang_dame_d1_1_fr.json
    voix générée : 226 caractères
    silences coupés : voix 18.16 s -> 14.64 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/mustang_dame_d1_1_fr.mp4 {"voix_brute_s": 14.6, "tempo": 1.0, "video_s": 14.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 53, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_queens_pawn_fourchette_dame_a5_1.json
    voix générée : 169 caractères
    silences coupés : voix 16.00 s -> 16.00 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/queens_pawn_fourchette_dame_a5_1.mp4 {"voix_brute_s": 16.0, "tempo": 1.0, "video_s": 16.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 33, "minutage": "11 phrases, 6 coups, 0 pauses"}
## 2026-12-18 00:10 UTC · run 50189704947
### commandes/perso_italienne_fourchette_b5_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 22.64 s -> 15.91 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_fourchette_b5_1_fr.mp4 {"voix_brute_s": 15.9, "tempo": 1.0, "video_s": 16.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 49, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_mustang_dame_d1_1_fr.json
    voix réutilisée (0 crédit)
    silences coupés : voix 18.16 s -> 14.64 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/mustang_dame_d1_1_fr.mp4 {"voix_brute_s": 14.6, "tempo": 1.0, "video_s": 14.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 53, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_queens_pawn_fourchette_dame_a5_1.json
    voix générée : 142 caractères
    silences coupés : voix 12.40 s -> 8.65 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/queens_pawn_fourchette_dame_a5_1.mp4 {"voix_brute_s": 8.6, "tempo": 1.0, "video_s": 8.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 26, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-18 00:14 UTC · run 50190291270
### commandes/perso_queens_pawn_fourchette_dame_a5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 13.20 s -> 9.47 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/queens_pawn_fourchette_dame_a5_1.mp4 {"voix_brute_s": 9.5, "tempo": 1.0, "video_s": 9.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 28, "minutage": "10 phrases, 6 coups, 0 pauses"}
## 2026-12-19 00:09 UTC · run 50415598613
### commandes/perso_caro_chasse_roi_h3_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 21.84 s -> 14.46 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/caro_chasse_roi_h3_1.mp4 {"voix_brute_s": 14.5, "tempo": 1.0, "video_s": 14.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 41, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_evans_double_sacrifice_d8_1_fr.json
    voix générée : 187 caractères
    silences coupés : voix 12.56 s -> 12.35 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/evans_double_sacrifice_d8_1_fr.mp4 {"voix_brute_s": 12.3, "tempo": 1.0, "video_s": 12.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 41, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_kid_averbakh_pin_f6_1.json
    voix générée : 253 caractères
    silences coupés : voix 23.84 s -> 15.30 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/kid_averbakh_pin_f6_1.mp4 {"voix_brute_s": 15.3, "tempo": 1.0, "video_s": 15.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 50, "minutage": "15 phrases, 10 coups, 0 pauses"}
### commandes/perso_scandinave_dame_piegee_a4_1_fr.json
    voix générée : 181 caractères
    silences coupés : voix 12.88 s -> 10.18 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/scandinave_dame_piegee_a4_1_fr.mp4 {"voix_brute_s": 10.2, "tempo": 1.0, "video_s": 10.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 36, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_schliemann_dame_h2_1.json
    voix générée : 221 caractères
    silences coupés : voix 19.84 s -> 13.03 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/schliemann_dame_h2_1.mp4 {"voix_brute_s": 13.0, "tempo": 1.0, "video_s": 13.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 42, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_vienne_decouverte_dame_e7_1.json
    voix générée : 218 caractères
    silences coupés : voix 18.32 s -> 12.72 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/vienne_decouverte_dame_e7_1.mp4 {"voix_brute_s": 12.7, "tempo": 1.0, "video_s": 12.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 42, "minutage": "11 phrases, 8 coups, 0 pauses"}
## 2026-12-20 00:05 UTC · run 50557217549
### commandes/perso_berlin_decouverte_dame_d8_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 13.76 s -> 9.79 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/berlin_decouverte_dame_d8_1.mp4 {"voix_brute_s": 9.8, "tempo": 1.0, "video_s": 9.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 34, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_dragon_acc_fou_f7_1.json
    voix générée : 173 caractères
    silences coupés : voix 14.08 s -> 9.96 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/dragon_acc_fou_f7_1.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 33, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_levenfish_roi_f8_1.json
    voix générée : 161 caractères
    silences coupés : voix 13.84 s -> 9.31 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/levenfish_roi_f8_1.mp4 {"voix_brute_s": 9.3, "tempo": 1.0, "video_s": 9.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 32, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_moderne_fou_f7_mat_1.json
    voix générée : 210 caractères
    silences coupés : voix 18.72 s -> 12.09 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/moderne_fou_f7_mat_1.mp4 {"voix_brute_s": 12.1, "tempo": 1.0, "video_s": 12.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 40, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_mortimer_fourchette_e5_1_fr.json
    voix générée : 188 caractères
    silences coupés : voix 16.24 s -> 13.88 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/mortimer_fourchette_e5_1_fr.mp4 {"voix_brute_s": 13.9, "tempo": 1.0, "video_s": 13.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 44, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_tennison_dame_d8_1_fr.json
    voix générée : 199 caractères
    silences coupés : voix 17.20 s -> 12.28 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/tennison_dame_d8_1_fr.mp4 {"voix_brute_s": 12.3, "tempo": 1.0, "video_s": 12.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 39, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-20 00:10 UTC · run 50557679201
### commandes/perso_levenfish_roi_f8_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 13.12 s -> 8.84 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/levenfish_roi_f8_1.mp4 {"voix_brute_s": 8.8, "tempo": 1.0, "video_s": 8.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 30, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_moderne_fou_f7_mat_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 18.72 s -> 12.09 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/moderne_fou_f7_mat_1.mp4 {"voix_brute_s": 12.1, "tempo": 1.0, "video_s": 12.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 40, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_mortimer_fourchette_e5_1_fr.json
    voix générée : 195 caractères
    silences coupés : voix 16.80 s -> 11.66 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/mortimer_fourchette_e5_1_fr.mp4 {"voix_brute_s": 11.7, "tempo": 1.0, "video_s": 11.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 36, "minutage": "10 phrases, 6 coups, 0 pauses"}
## 2026-12-20 00:13 UTC · run 50557997009
### commandes/perso_levenfish_roi_f8_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.88 s -> 10.36 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/levenfish_roi_f8_1.mp4 {"voix_brute_s": 10.4, "tempo": 1.0, "video_s": 10.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 35, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-21 00:10 UTC · run 50698915707
### commandes/perso_benko_pin_cavalier_d6_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 13.04 s -> 8.64 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/benko_pin_cavalier_d6_1.mp4 {"voix_brute_s": 8.6, "tempo": 1.0, "video_s": 8.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 31, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_cambridge_fourchette_c4_1.json
    voix générée : 202 caractères
    silences coupés : voix 17.20 s -> 12.22 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/cambridge_fourchette_c4_1.mp4 {"voix_brute_s": 12.2, "tempo": 1.0, "video_s": 12.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 38, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_kgd_fourchette_tour_h1_1.json
    voix générée : 162 caractères
    silences coupés : voix 13.84 s -> 8.84 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/kgd_fourchette_tour_h1_1.mp4 {"voix_brute_s": 8.8, "tempo": 1.0, "video_s": 8.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 30, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_kid_averbakh_pin_f6_1_fr.json
    voix générée : 301 caractères
    silences coupés : voix 22.64 s -> 16.45 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/kid_averbakh_pin_f6_1_fr.mp4 {"voix_brute_s": 16.4, "tempo": 1.0, "video_s": 16.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 53, "minutage": "15 phrases, 10 coups, 0 pauses"}
### commandes/perso_vienne_decouverte_dame_e7_1_fr.json
    voix générée : 239 caractères
    silences coupés : voix 17.84 s -> 13.75 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/vienne_decouverte_dame_e7_1_fr.mp4 {"voix_brute_s": 13.8, "tempo": 1.0, "video_s": 13.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 45, "minutage": "11 phrases, 8 coups, 0 pauses"}
## 2026-12-21 00:15 UTC · run 50699456180
### commandes/perso_benko_pin_cavalier_d6_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.48 s -> 9.12 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/benko_pin_cavalier_d6_1.mp4 {"voix_brute_s": 9.1, "tempo": 1.0, "video_s": 9.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 34, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_kgd_fourchette_tour_h1_1.json
    voix générée : 182 caractères
    silences coupés : voix 15.60 s -> 10.12 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/kgd_fourchette_tour_h1_1.mp4 {"voix_brute_s": 10.1, "tempo": 1.0, "video_s": 10.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 34, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-21 00:17 UTC · run 50699511340
### commandes/perso_cambridge_fourchette_c4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 17.20 s -> 12.16 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/cambridge_fourchette_c4_1.mp4 {"voix_brute_s": 12.2, "tempo": 1.0, "video_s": 12.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 38, "minutage": "10 phrases, 6 coups, 0 pauses"}
## 2026-12-23 00:19 UTC · run 51206778656
### commandes/perso_francaise_avance_fou_b5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 16.88 s -> 10.43 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_avance_fou_b5_1.mp4 {"voix_brute_s": 10.4, "tempo": 1.0, "video_s": 10.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 30, "minutage": "10 phrases, 6 coups, 0 pauses"}
### commandes/perso_francaise_classique_na4_1.json
    voix générée : 140 caractères
    silences coupés : voix 12.88 s -> 8.79 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_classique_na4_1.mp4 {"voix_brute_s": 8.8, "tempo": 1.0, "video_s": 8.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 26, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_kgd_fourchette_tour_h1_1_fr.json
    voix générée : 201 caractères
    silences coupés : voix 15.60 s -> 11.78 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/kgd_fourchette_tour_h1_1_fr.mp4 {"voix_brute_s": 11.8, "tempo": 1.0, "video_s": 11.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 40, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_levenfish_roi_f8_1_fr.json
    voix générée : 183 caractères
    silences coupés : voix 12.32 s -> 10.52 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/levenfish_roi_f8_1_fr.mp4 {"voix_brute_s": 10.5, "tempo": 1.0, "video_s": 10.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 40, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_ruy_tarrasch_tour_e4_1.json
    voix générée : 175 caractères
    silences coupés : voix 14.88 s -> 10.01 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/ruy_tarrasch_tour_e4_1.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 34, "minutage": "8 phrases, 6 coups, 0 pauses"}
## 2026-12-23 00:25 UTC · run 51207775549
### commandes/perso_francaise_classique_na4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.80 s -> 10.05 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_classique_na4_1.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 31, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-12-24 00:04 UTC · run 51469249285
### commandes/perso_berlin_decouverte_dame_d8_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 15.20 s -> 11.17 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/berlin_decouverte_dame_d8_1_fr.mp4 {"voix_brute_s": 11.2, "tempo": 1.0, "video_s": 11.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 37, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_caro_chasse_roi_h3_1_fr.json
    voix générée : 223 caractères
    silences coupés : voix 19.52 s -> 14.87 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/caro_chasse_roi_h3_1_fr.mp4 {"voix_brute_s": 14.9, "tempo": 1.0, "video_s": 14.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 40, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_francaise_winawer_grec_h7_1.json
    voix générée : 219 caractères
    silences coupés : voix 19.60 s -> 12.36 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_winawer_grec_h7_1.mp4 {"voix_brute_s": 12.4, "tempo": 1.0, "video_s": 12.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 39, "minutage": "10 phrases, 8 coups, 0 pauses"}
## 2026-12-24 00:11 UTC · run 51470458693
### commandes/perso_caro_chasse_roi_h3_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 23.12 s -> 18.23 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/caro_chasse_roi_h3_1_fr.mp4 {"voix_brute_s": 18.2, "tempo": 1.0, "video_s": 15.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 46, "minutage": "11 phrases, 8 coups, 0 pauses"}
## 2026-12-24 00:14 UTC · run 51470866793
### commandes/perso_caro_chasse_roi_h3_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 23.12 s -> 18.23 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/caro_chasse_roi_h3_1_fr.mp4 {"voix_brute_s": 18.2, "tempo": 1.0, "video_s": 15.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "investigations.mp3", "mots_transcrits": 46, "minutage": "11 phrases, 8 coups, 0 pauses"}
## 2026-12-24 00:24 UTC · pièges · run 51472531343
### commandes/pieges/recherche_24_12b.json
    OK stock/pieges-candidats.md : 8 nouveaux pièges ajoutés, 80 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 57, 'variété': 153, 'gain < 3 pions': 1, 'pas une faute': 1}
## 2026-12-24 00:51 UTC · run 51476683627
### commandes/perso_berlin_dame_piegee_g4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.16 s -> 9.32 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/berlin_dame_piegee_g4_1.mp4 {"voix_brute_s": 9.3, "tempo": 1.0, "video_s": 9.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 31, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_bowdler_clouage_d7_1.json
    voix générée : 187 caractères
    silences coupés : voix 17.68 s -> 11.26 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/bowdler_clouage_d7_1.mp4 {"voix_brute_s": 11.3, "tempo": 1.0, "video_s": 11.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 36, "minutage": "11 phrases, 6 coups, 0 pauses"}
### commandes/perso_marshall_def_colonne_d1_1.json
    voix générée : 168 caractères
    silences coupés : voix 13.92 s -> 9.98 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/marshall_def_colonne_d1_1.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 33, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-24 21:44 UTC · pièges · run 51672353861
### commandes/pieges/reserve_6.json
    OK stock/pieges-candidats.md : 8 nouveaux pièges ajoutés, 88 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 65, 'variété': 145, 'gain < 3 pions': 1, 'pas une faute': 1}
## 2026-12-25 00:06 UTC · run 51691114871
### commandes/perso_francaise_fourchette_a4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 17.36 s -> 11.53 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_fourchette_a4_1.mp4 {"voix_brute_s": 11.5, "tempo": 1.0, "video_s": 11.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 38, "minutage": "9 phrases, 7 coups, 0 pauses"}
### commandes/perso_francaise_fourchette_a4_1_fr.json
    voix générée : 221 caractères
    silences coupés : voix 16.64 s -> 13.98 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_fourchette_a4_1_fr.mp4 {"voix_brute_s": 14.0, "tempo": 1.0, "video_s": 14.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 44, "minutage": "9 phrases, 7 coups, 0 pauses"}
### commandes/perso_london_dame_piegee_e6_1.json
    voix générée : 245 caractères
    silences coupés : voix 20.40 s -> 13.55 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/london_dame_piegee_e6_1.mp4 {"voix_brute_s": 13.5, "tempo": 1.0, "video_s": 13.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 46, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_mikenas_fou_h5_1.json
    voix générée : 156 caractères
    silences coupés : voix 13.76 s -> 9.49 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/mikenas_fou_h5_1.mp4 {"voix_brute_s": 9.5, "tempo": 1.0, "video_s": 9.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 32, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_mikenas_fou_h5_1_fr.json
    voix générée : 186 caractères
    silences coupés : voix 16.24 s -> 12.46 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/mikenas_fou_h5_1_fr.mp4 {"voix_brute_s": 12.5, "tempo": 1.0, "video_s": 12.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 41, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_zukertort_deviation_f7_1.json
    voix générée : 169 caractères
    silences coupés : voix 14.72 s -> 9.75 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/zukertort_deviation_f7_1.mp4 {"voix_brute_s": 9.8, "tempo": 1.0, "video_s": 9.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 32, "minutage": "8 phrases, 4 coups, 0 pauses"}
## 2026-12-25 21:37 UTC · pièges · run 51851679540
### commandes/pieges/reserve_7.json
    OK stock/pieges-candidats.md : 6 nouveaux pièges ajoutés, 94 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 73, 'variété': 138, 'gain < 3 pions': 2, 'pas une faute': 1}
## 2026-12-26 00:06 UTC · run 51868327661
### commandes/perso_alapin_clouage_cavalier_e5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 16.32 s -> 11.21 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/alapin_clouage_cavalier_e5_1.mp4 {"voix_brute_s": 11.2, "tempo": 1.0, "video_s": 11.3, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 39, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_alapin_clouage_cavalier_e5_1_fr.json
    voix générée : 209 caractères
    silences coupés : voix 19.36 s -> 13.17 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/alapin_clouage_cavalier_e5_1_fr.mp4 {"voix_brute_s": 13.2, "tempo": 1.0, "video_s": 13.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 46, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_bishops_pion_dame_d6_1.json
    voix générée : 118 caractères
    silences coupés : voix 11.12 s -> 6.95 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/bishops_pion_dame_d6_1.mp4 {"voix_brute_s": 7.0, "tempo": 1.0, "video_s": 7.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 23, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_bishops_pion_dame_d6_1_fr.json
    voix générée : 126 caractères
    silences coupés : voix 13.36 s -> 11.39 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/bishops_pion_dame_d6_1_fr.mp4 {"voix_brute_s": 11.4, "tempo": 1.0, "video_s": 11.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 33, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_italienne_fourchette_pion_b4_1.json
    voix générée : 175 caractères
    silences coupés : voix 15.76 s -> 9.99 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_fourchette_pion_b4_1.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_stgeorge_mat_g6_1.json
    voix générée : 173 caractères
    silences coupés : voix 17.44 s -> 10.79 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/stgeorge_mat_g6_1.mp4 {"voix_brute_s": 10.8, "tempo": 1.0, "video_s": 10.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 31, "minutage": "9 phrases, 8 coups, 0 pauses"}
## 2026-12-26 00:12 UTC · run 51869009737
### commandes/perso_alapin_clouage_cavalier_e5_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 17.44 s -> 13.13 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/alapin_clouage_cavalier_e5_1_fr.mp4 {"voix_brute_s": 13.1, "tempo": 1.0, "video_s": 13.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 39, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_bishops_pion_dame_d6_1.json
    voix générée : 169 caractères
    silences coupés : voix 14.16 s -> 9.48 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/bishops_pion_dame_d6_1.mp4 {"voix_brute_s": 9.5, "tempo": 1.0, "video_s": 9.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 33, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_bishops_pion_dame_d6_1_fr.json
    voix réutilisée (0 crédit)
    silences coupés : voix 13.36 s -> 10.63 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/bishops_pion_dame_d6_1_fr.mp4 {"voix_brute_s": 10.6, "tempo": 1.0, "video_s": 10.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 27, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_stgeorge_mat_g6_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 17.44 s -> 10.51 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/stgeorge_mat_g6_1.mp4 {"voix_brute_s": 10.5, "tempo": 1.0, "video_s": 10.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 31, "minutage": "9 phrases, 8 coups, 0 pauses"}
## 2026-12-26 00:17 UTC · run 51869480052
### commandes/perso_alapin_clouage_cavalier_e5_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 17.44 s -> 13.25 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/alapin_clouage_cavalier_e5_1_fr.mp4 {"voix_brute_s": 13.2, "tempo": 1.0, "video_s": 13.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "chicago.mp3", "mots_transcrits": 39, "minutage": "8 phrases, 6 coups, 0 pauses"}
## 2026-12-26 21:42 UTC · pièges · run 52012801468
### commandes/pieges/reserve_8.json
    OK stock/pieges-candidats.md : 6 nouveaux pièges ajoutés, 100 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 79, 'variété': 133, 'gain < 3 pions': 1, 'pas une faute': 1}
## 2026-12-26 22:07 UTC · pièges · run 52015681034
### commandes/pieges/reserve_9.json
    OK stock/pieges-candidats.md : 5 nouveaux pièges ajoutés, 105 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 85, 'variété': 128, 'gain < 3 pions': 1, 'pas une faute': 1}
## 2026-12-27 00:05 UTC · run 52028822553
### commandes/perso_qgd_clouage_dame_b3_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 17.20 s -> 11.97 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/qgd_clouage_dame_b3_1.mp4 {"voix_brute_s": 12.0, "tempo": 1.0, "video_s": 12.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 39, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_qgd_clouage_dame_b3_1_fr.json
    voix générée : 222 caractères
    silences coupés : voix 16.24 s -> 13.23 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/qgd_clouage_dame_b3_1_fr.mp4 {"voix_brute_s": 13.2, "tempo": 1.0, "video_s": 13.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 40, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_tennison_double_sacrifice_f7_1.json
    voix générée : 166 caractères
    silences coupés : voix 15.36 s -> 10.78 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/tennison_double_sacrifice_f7_1.mp4 {"voix_brute_s": 10.8, "tempo": 1.0, "video_s": 10.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 30, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_zukertort_fourchette_a5_1.json
    voix générée : 200 caractères
    silences coupés : voix 17.36 s -> 11.43 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/zukertort_fourchette_a5_1.mp4 {"voix_brute_s": 11.4, "tempo": 1.0, "video_s": 11.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 38, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_zukertort_mustang_f2_1.json
    voix générée : 249 caractères
    silences coupés : voix 21.60 s -> 15.14 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/zukertort_mustang_f2_1.mp4 {"voix_brute_s": 15.1, "tempo": 1.0, "video_s": 15.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 46, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_zukertort_mustang_f2_1_fr.json
    voix générée : 251 caractères
    silences coupés : voix 21.12 s -> 17.46 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/zukertort_mustang_f2_1_fr.mp4 {"voix_brute_s": 17.5, "tempo": 1.0, "video_s": 17.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 47, "minutage": "9 phrases, 8 coups, 0 pauses"}
## 2026-12-27 00:10 UTC · run 52029486315
### commandes/perso_qgd_clouage_dame_b3_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 17.20 s -> 11.97 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/qgd_clouage_dame_b3_1.mp4 {"voix_brute_s": 12.0, "tempo": 1.0, "video_s": 12.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 39, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_qgd_clouage_dame_b3_1_fr.json
    voix réutilisée (0 crédit)
    silences coupés : voix 16.24 s -> 13.23 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/qgd_clouage_dame_b3_1_fr.mp4 {"voix_brute_s": 13.2, "tempo": 1.0, "video_s": 13.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 40, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_zukertort_fourchette_a5_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 17.36 s -> 11.72 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/zukertort_fourchette_a5_1.mp4 {"voix_brute_s": 11.7, "tempo": 1.0, "video_s": 11.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 38, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_zukertort_mustang_f2_1_fr.json
    voix générée : 212 caractères
    silences coupés : voix 20.64 s -> 15.08 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/zukertort_mustang_f2_1_fr.mp4 {"voix_brute_s": 15.1, "tempo": 1.0, "video_s": 15.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 37, "minutage": "10 phrases, 8 coups, 0 pauses"}
## 2026-12-27 21:40 UTC · pièges · run 52175542135
### commandes/pieges/reserve_10.json
    OK stock/pieges-candidats.md : 6 nouveaux pièges ajoutés, 111 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 90, 'variété': 122, 'gain < 3 pions': 1, 'pas une faute': 1}
## 2026-12-28 00:05 UTC · run 52192177944
### commandes/perso_bishops_boi_clouage_e4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 16.48 s -> 11.04 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/bishops_boi_clouage_e4_1.mp4 {"voix_brute_s": 11.0, "tempo": 1.0, "video_s": 11.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "got_him_from_behind.mp3", "mots_transcrits": 37, "minutage": "7 phrases, 6 coups, 0 pauses"}
### commandes/perso_orthoschnapp_double_attaque_b7_1.json
    voix générée : 186 caractères
    silences coupés : voix 14.80 s -> 10.72 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/orthoschnapp_double_attaque_b7_1.mp4 {"voix_brute_s": 10.7, "tempo": 1.0, "video_s": 10.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 37, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pirc_fou_f7_dame_piegee_1.json
    voix générée : 213 caractères
    silences coupés : voix 19.52 s -> 12.60 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/pirc_fou_f7_dame_piegee_1.mp4 {"voix_brute_s": 12.6, "tempo": 1.0, "video_s": 12.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 37, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_pirc_fou_f7_dame_piegee_1_fr.json
    voix générée : 230 caractères
    silences coupés : voix 21.20 s -> 14.56 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/pirc_fou_f7_dame_piegee_1_fr.mp4 {"voix_brute_s": 14.6, "tempo": 1.0, "video_s": 14.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 41, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_qgd_marshall_decouverte_d4_1.json
    voix générée : 175 caractères
    silences coupés : voix 15.36 s -> 9.99 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/qgd_marshall_decouverte_d4_1.mp4 {"voix_brute_s": 10.0, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 33, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_qgd_marshall_decouverte_d4_1_fr.json
    voix générée : 189 caractères
    silences coupés : voix 17.92 s -> 12.19 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/qgd_marshall_decouverte_d4_1_fr.mp4 {"voix_brute_s": 12.2, "tempo": 1.0, "video_s": 12.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 32, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-28 00:11 UTC · run 52192823314
### commandes/perso_orthoschnapp_double_attaque_b7_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.80 s -> 10.70 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/orthoschnapp_double_attaque_b7_1.mp4 {"voix_brute_s": 10.7, "tempo": 1.0, "video_s": 10.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 37, "minutage": "6 phrases, 4 coups, 0 pauses"}
### commandes/perso_pirc_fou_f7_dame_piegee_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 19.52 s -> 12.64 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/pirc_fou_f7_dame_piegee_1.mp4 {"voix_brute_s": 12.6, "tempo": 1.0, "video_s": 12.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 37, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_pirc_fou_f7_dame_piegee_1_fr.json
    voix générée : 216 caractères
    silences coupés : voix 21.84 s -> 14.73 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/pirc_fou_f7_dame_piegee_1_fr.mp4 {"voix_brute_s": 14.7, "tempo": 1.0, "video_s": 14.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 37, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_qgd_marshall_decouverte_d4_1_fr.json
    voix générée : 176 caractères
    silences coupés : voix 15.76 s -> 10.41 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/qgd_marshall_decouverte_d4_1_fr.mp4 {"voix_brute_s": 10.4, "tempo": 1.0, "video_s": 10.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 32, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-28 21:54 UTC · pièges · run 52393587550
### commandes/pieges/reserve_11.json
    OK stock/pieges-candidats.md : 5 nouveaux pièges ajoutés, 116 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 96, 'variété': 117, 'gain < 3 pions': 1, 'pas une faute': 1}
## 2026-12-29 00:03 UTC · run 52413390217
### commandes/perso_blackburne_dame_menace_mat_g5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.88 s -> 10.37 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/blackburne_dame_menace_mat_g5_1.mp4 {"voix_brute_s": 10.4, "tempo": 1.0, "video_s": 10.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_italienne_cavalier_a4_pion_fourchette_1.json
    voix générée : 188 caractères
    silences coupés : voix 17.52 s -> 11.48 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_cavalier_a4_pion_fourchette_1.mp4 {"voix_brute_s": 11.5, "tempo": 1.0, "video_s": 11.5, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 35, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_italienne_cavalier_a4_pion_fourchette_1_fr.json
    voix générée : 210 caractères
    silences coupés : voix 20.32 s -> 13.64 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/italienne_cavalier_a4_pion_fourchette_1_fr.mp4 {"voix_brute_s": 13.6, "tempo": 1.0, "video_s": 13.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 36, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_mcdonnell_fourchette_roi_fou_d4_1.json
    voix générée : 153 caractères
    silences coupés : voix 12.96 s -> 9.38 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/mcdonnell_fourchette_roi_fou_d4_1.mp4 {"voix_brute_s": 9.4, "tempo": 1.0, "video_s": 9.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 30, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_modern_dame_sacrifice_mat_d8_1.json
    voix générée : 176 caractères
    silences coupés : voix 16.56 s -> 10.53 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/modern_dame_sacrifice_mat_d8_1.mp4 {"voix_brute_s": 10.5, "tempo": 1.0, "video_s": 10.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "losing_your_marbles.mp3", "mots_transcrits": 31, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_modern_dame_sacrifice_mat_d8_1_fr.json
    voix générée : 187 caractères
    silences coupés : voix 20.08 s -> 14.11 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/modern_dame_sacrifice_mat_d8_1_fr.mp4 {"voix_brute_s": 14.1, "tempo": 1.0, "video_s": 14.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 34, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-29 00:08 UTC · run 52414114585
### commandes/perso_blackburne_dame_menace_mat_g5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.88 s -> 10.37 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/blackburne_dame_menace_mat_g5_1.mp4 {"voix_brute_s": 10.4, "tempo": 1.0, "video_s": 10.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_modern_dame_sacrifice_mat_d8_1_fr.json
    voix générée : 168 caractères
    silences coupés : voix 18.64 s -> 12.60 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/modern_dame_sacrifice_mat_d8_1_fr.mp4 {"voix_brute_s": 12.6, "tempo": 1.0, "video_s": 12.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 29, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-29 00:12 UTC · run 52414706006
### commandes/perso_modern_dame_sacrifice_mat_d8_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 18.64 s -> 12.52 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/modern_dame_sacrifice_mat_d8_1_fr.mp4 {"voix_brute_s": 12.5, "tempo": 1.0, "video_s": 12.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 29, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-29 00:26 UTC · run 52414736964
### commandes/perso_blackburne_dame_menace_mat_g5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.88 s -> 10.37 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/blackburne_dame_menace_mat_g5_1.mp4 {"voix_brute_s": 10.4, "tempo": 1.0, "video_s": 10.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 32, "minutage": "7 phrases, 4 coups, 0 pauses"}
## 2026-12-29 21:52 UTC · pièges · run 52620762333
### commandes/pieges/reserve_12.json
    OK stock/pieges-candidats.md : 4 nouveaux pièges ajoutés, 120 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 101, 'variété': 114, 'pas une faute': 1}
## 2026-12-30 00:05 UTC · run 52642273493
### commandes/perso_berlin_double_sacrifice_f2_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 19.36 s -> 13.13 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/berlin_double_sacrifice_f2_1.mp4 {"voix_brute_s": 13.1, "tempo": 1.0, "video_s": 13.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 38, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_berlin_double_sacrifice_f2_1_fr.json
    voix générée : 255 caractères
    silences coupés : voix 22.08 s -> 16.37 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/berlin_double_sacrifice_f2_1_fr.mp4 {"voix_brute_s": 16.4, "tempo": 1.0, "video_s": 16.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 46, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_carokann_decouverte_f7_1.json
    voix générée : 164 caractères
    silences coupés : voix 14.00 s -> 10.11 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/carokann_decouverte_f7_1.mp4 {"voix_brute_s": 10.1, "tempo": 1.0, "video_s": 10.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 30, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_carokann_fou_pendu_a4_1.json
    voix générée : 159 caractères
    silences coupés : voix 13.76 s -> 9.81 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/carokann_fou_pendu_a4_1.mp4 {"voix_brute_s": 9.8, "tempo": 1.0, "video_s": 9.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 31, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_sicilienne_deux_dames_f7_1.json
    voix générée : 182 caractères
    silences coupés : voix 16.80 s -> 10.64 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_deux_dames_f7_1.mp4 {"voix_brute_s": 10.6, "tempo": 1.0, "video_s": 10.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 31, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_sicilienne_deux_dames_f7_1_fr.json
    voix générée : 207 caractères
    silences coupés : voix 18.16 s -> 14.07 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_deux_dames_f7_1_fr.mp4 {"voix_brute_s": 14.1, "tempo": 1.0, "video_s": 14.1, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 40, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-30 00:11 UTC · run 52643192451
### commandes/perso_berlin_double_sacrifice_f2_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 19.36 s -> 13.17 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/berlin_double_sacrifice_f2_1.mp4 {"voix_brute_s": 13.2, "tempo": 1.0, "video_s": 13.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 38, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_berlin_double_sacrifice_f2_1_fr.json
    voix générée : 243 caractères
    silences coupés : voix 22.08 s -> 16.19 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/berlin_double_sacrifice_f2_1_fr.mp4 {"voix_brute_s": 16.2, "tempo": 1.0, "video_s": 16.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 40, "minutage": "11 phrases, 8 coups, 0 pauses"}
### commandes/perso_carokann_decouverte_f7_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 14.00 s -> 9.87 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/carokann_decouverte_f7_1.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 9.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "fluffing_a_duck.mp3", "mots_transcrits": 30, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_sicilienne_deux_dames_f7_1.json
    voix réutilisée (0 crédit)
    silences coupés : voix 16.80 s -> 10.66 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_deux_dames_f7_1.mp4 {"voix_brute_s": 10.7, "tempo": 1.0, "video_s": 10.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 31, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_sicilienne_deux_dames_f7_1_fr.json
    voix générée : 196 caractères
    silences coupés : voix 16.72 s -> 14.65 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_deux_dames_f7_1_fr.mp4 {"voix_brute_s": 14.7, "tempo": 1.0, "video_s": 14.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 37, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-30 00:15 UTC · run 52643918264
### commandes/perso_berlin_double_sacrifice_f2_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 23.12 s -> 16.72 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/berlin_double_sacrifice_f2_1_fr.mp4 {"voix_brute_s": 16.7, "tempo": 1.0, "video_s": 16.8, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 39, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_sicilienne_deux_dames_f7_1_fr.json
    voix générée : 182 caractères
    silences coupés : voix 15.28 s -> 12.60 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/sicilienne_deux_dames_f7_1_fr.mp4 {"voix_brute_s": 12.6, "tempo": 1.0, "video_s": 12.6, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "got_him_from_behind.mp3", "mots_transcrits": 35, "minutage": "8 phrases, 6 coups, 0 pauses"}
## 2026-12-30 00:20 UTC · run 52644580505
### commandes/perso_berlin_double_sacrifice_f2_1_fr.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 18.40 s -> 13.27 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/berlin_double_sacrifice_f2_1_fr.mp4 {"voix_brute_s": 13.3, "tempo": 1.0, "video_s": 13.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 37, "minutage": "8 phrases, 8 coups, 0 pauses"}
## 2026-12-30 21:49 UTC · pièges · run 52846813990
### commandes/pieges/reserve_13.json
    OK stock/pieges-candidats.md : 4 nouveaux pièges ajoutés, 124 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 105, 'variété': 110, 'pas une faute': 1}
## 2026-12-31 00:07 UTC · run 52867507383
### commandes/perso_cozio_fou_cloue_nxe5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 17.76 s -> 12.34 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/cozio_fou_cloue_nxe5_1.mp4 {"voix_brute_s": 12.3, "tempo": 1.0, "video_s": 12.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "investigations.mp3", "mots_transcrits": 39, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_cozio_fou_cloue_nxe5_1_fr.json
    voix générée : 247 caractères
    silences coupés : voix 19.44 s -> 14.50 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/cozio_fou_cloue_nxe5_1_fr.mp4 {"voix_brute_s": 14.5, "tempo": 1.0, "video_s": 14.5, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 49, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_francaise_fou_a6_fourchette_1.json
    voix générée : 138 caractères
    silences coupés : voix 12.80 s -> 8.17 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_fou_a6_fourchette_1.mp4 {"voix_brute_s": 8.2, "tempo": 1.0, "video_s": 8.2, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 25, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_london_grec_h7_dame_1.json
    voix générée : 185 caractères
    silences coupés : voix 16.32 s -> 13.62 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/london_grec_h7_dame_1.mp4 {"voix_brute_s": 13.6, "tempo": 1.0, "video_s": 13.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 31, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_london_grec_h7_dame_1_fr.json
    voix générée : 197 caractères
    silences coupés : voix 19.52 s -> 14.37 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/london_grec_h7_dame_1_fr.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 45, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_nimzo_larsen_roque_intermezzo_1.json
    voix générée : 173 caractères
    silences coupés : voix 15.52 s -> 10.06 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/nimzo_larsen_roque_intermezzo_1.mp4 {"voix_brute_s": 10.1, "tempo": 1.0, "video_s": 10.1, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 33, "minutage": "9 phrases, 8 coups, 0 pauses"}
## 2026-12-31 00:13 UTC · run 52868294699
### commandes/perso_francaise_fou_a6_fourchette_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 13.44 s -> 9.57 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_fou_a6_fourchette_1.mp4 {"voix_brute_s": 9.6, "tempo": 1.0, "video_s": 9.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 31, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_london_grec_h7_dame_1.json
    voix générée : 171 caractères
    silences coupés : voix 15.36 s -> 9.67 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/london_grec_h7_dame_1.mp4 {"voix_brute_s": 9.7, "tempo": 1.0, "video_s": 9.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "sneaky_spelunking.mp3", "mots_transcrits": 29, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_london_grec_h7_dame_1_fr.json
    voix générée : 170 caractères
    silences coupés : voix 15.92 s -> 11.64 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/london_grec_h7_dame_1_fr.mp4 {"voix_brute_s": 11.6, "tempo": 1.0, "video_s": 11.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "losing_your_marbles.mp3", "mots_transcrits": 29, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2026-12-31 21:42 UTC · pièges · run 53042820457
### commandes/pieges/reserve_14.json
    OK stock/pieges-candidats.md : 5 nouveaux pièges ajoutés, 129 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 109, 'variété': 104, 'gain < 3 pions': 1, 'pas une faute': 1}
## 2027-01-01 00:05 UTC · run 53059453197
### commandes/perso_horwitz_pion_f6_dame_h5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 11.76 s -> 7.71 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/horwitz_pion_f6_dame_h5_1.mp4 {"voix_brute_s": 7.7, "tempo": 1.0, "video_s": 7.8, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 25, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_horwitz_pion_f6_dame_h5_1_fr.json
    voix générée : 172 caractères
    silences coupés : voix 14.88 s -> 11.28 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/horwitz_pion_f6_dame_h5_1_fr.mp4 {"voix_brute_s": 11.3, "tempo": 1.0, "video_s": 11.3, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 32, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_qgd_echange_c4_diagonale_1.json
    voix générée : 165 caractères
    silences coupés : voix 16.16 s -> 10.36 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/qgd_echange_c4_diagonale_1.mp4 {"voix_brute_s": 10.4, "tempo": 1.0, "video_s": 10.4, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 31, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_qgd_echange_c4_diagonale_1_fr.json
    voix générée : 196 caractères
    silences coupés : voix 17.68 s -> 13.65 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/qgd_echange_c4_diagonale_1_fr.mp4 {"voix_brute_s": 13.6, "tempo": 1.0, "video_s": 13.7, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "baby_animals_playing.mp3", "mots_transcrits": 39, "minutage": "9 phrases, 8 coups, 0 pauses"}
### commandes/perso_scandinave_fou_f4_clouage_1.json
    voix générée : 177 caractères
    silences coupés : voix 17.04 s -> 10.53 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/scandinave_fou_f4_clouage_1.mp4 {"voix_brute_s": 10.5, "tempo": 1.0, "video_s": 10.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 32, "minutage": "10 phrases, 8 coups, 0 pauses"}
### commandes/perso_smith_morra_cavalier_e7_fourchette_1.json
    voix générée : 169 caractères
    silences coupés : voix 16.48 s -> 9.93 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/smith_morra_cavalier_e7_fourchette_1.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 10.0, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 30, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2027-01-01 00:10 UTC · run 53060023112
### commandes/perso_horwitz_pion_f6_dame_h5_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 13.76 s -> 9.57 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/horwitz_pion_f6_dame_h5_1.mp4 {"voix_brute_s": 9.6, "tempo": 1.0, "video_s": 9.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "corny_candy.mp3", "mots_transcrits": 32, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_horwitz_pion_f6_dame_h5_1_fr.json
    voix générée : 154 caractères
    silences coupés : voix 15.20 s -> 11.19 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/horwitz_pion_f6_dame_h5_1_fr.mp4 {"voix_brute_s": 11.2, "tempo": 1.0, "video_s": 11.2, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "corny_candy.mp3", "mots_transcrits": 29, "minutage": "8 phrases, 6 coups, 0 pauses"}
## 2027-01-01 21:40 UTC · pièges · run 53203756289
### commandes/pieges/reserve_15.json
    OK stock/pieges-candidats.md : 4 nouveaux pièges ajoutés, 133 en réserve ; écartés : {'export refusé': 3, 'déjà en réserve': 114, 'variété': 99, 'gain < 3 pions': 2, 'pas une faute': 1}
## 2027-01-02 00:08 UTC · run 53220618408
### commandes/perso_francaise_dame_b6_piegee_a4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.00 s -> 9.66 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_dame_b6_piegee_a4_1.mp4 {"voix_brute_s": 9.7, "tempo": 1.0, "video_s": 9.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 30, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_ruy_morphy_fou_g5_nxc6_1.json
    voix générée : 150 caractères
    silences coupés : voix 13.68 s -> 8.57 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/ruy_morphy_fou_g5_nxc6_1.mp4 {"voix_brute_s": 8.6, "tempo": 1.0, "video_s": 8.6, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 28, "minutage": "8 phrases, 6 coups, 0 pauses"}
### commandes/perso_scotch_boden_dame_h6_1.json
    voix générée : 140 caractères
    silences coupés : voix 12.32 s -> 8.88 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/scotch_boden_dame_h6_1.mp4 {"voix_brute_s": 8.9, "tempo": 1.0, "video_s": 8.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "zoobeedoo.mp3", "mots_transcrits": 27, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_scotch_boden_dame_h6_1_fr.json
    voix générée : 169 caractères
    silences coupés : voix 15.36 s -> 12.89 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/scotch_boden_dame_h6_1_fr.mp4 {"voix_brute_s": 12.9, "tempo": 1.0, "video_s": 12.9, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 30, "minutage": "7 phrases, 4 coups, 0 pauses"}
### commandes/perso_smith_morra_cavalier_e7_fourchette_1_fr.json
    voix générée : 203 caractères
    silences coupés : voix 19.68 s -> 14.37 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/smith_morra_cavalier_e7_fourchette_1_fr.mp4 {"voix_brute_s": 14.4, "tempo": 1.0, "video_s": 14.4, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "kitty_down_the_stairs.mp3", "mots_transcrits": 38, "minutage": "9 phrases, 6 coups, 0 pauses"}
## 2027-01-02 00:12 UTC · run 53221130692
### commandes/perso_francaise_dame_b6_piegee_a4_1.json
    Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
    silences coupés : voix 14.08 s -> 9.61 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/francaise_dame_b6_piegee_a4_1.mp4 {"voix_brute_s": 9.6, "tempo": 1.0, "video_s": 9.7, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "chicago.mp3", "mots_transcrits": 32, "minutage": "8 phrases, 4 coups, 0 pauses"}
### commandes/perso_ruy_morphy_fou_g5_nxc6_1.json
    voix générée : 168 caractères
    silences coupés : voix 14.72 s -> 9.86 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/ruy_morphy_fou_g5_nxc6_1.mp4 {"voix_brute_s": 9.9, "tempo": 1.0, "video_s": 9.9, "voice_id": "JBFqnCBsd6RMkjVDRZzb", "musique": "baby_animals_playing.mp3", "mots_transcrits": 32, "minutage": "9 phrases, 6 coups, 0 pauses"}
### commandes/perso_scotch_boden_dame_h6_1_fr.json
    voix générée : 152 caractères
    silences coupés : voix 10.64 s -> 9.00 s
    OK /home/runner/work/blundercheck/blundercheck/sorties/scotch_boden_dame_h6_1_fr.mp4 {"voix_brute_s": 9.0, "tempo": 1.0, "video_s": 9.0, "voice_id": "ecxPjiGTvAfpGEams6ec", "musique": "zoobeedoo.mp3", "mots_transcrits": 24, "minutage": "6 phrases, 4 coups, 0 pauses"}

"""Encode the curated clips as silent web loops + WebP posters.

Usage: python tools/encode_clips.py <ffmpeg> <out-dir> [--posters-only]
Sources are read from ~/Downloads (the original masters stay untouched).
Each entry: id, source, start (s), duration (s), width (px).
"""
import os, subprocess, sys

FF, OUT = sys.argv[1], sys.argv[2]
D = os.path.expanduser('~/Downloads')
A = f'{D}/VIDEO REEL/ASSETS'
P = f'{D}/PACKAGING PORTFOLIO'
CLIPS = [
    # hero + reel
    ('reel-hero', f'{P}/showreel/assets/reel-720.mp4', 8, 12, 1280),
    # 01 Brawl3rs
    ('brawlers-turbo', f'{A}/TURBO INTRO.mp4', 0.5, 6, 1280),
    ('brawlers-neiro', f'{A}/Neiro.mp4', 0, 6, 720),
    ('brawlers-b3', f'{A}/Comp 3_1.mp4', 0, 3.8, 720),
    ('brawlers-pepe', f'{A}/brawl3rs_pepe_trailer (Original).mp4', 13, 6, 720),
    # 02 Bear Fruits
    ('bearfruits-launch', f'{A}/PRGA_8710_BearFruits_Launch_Video_MAIN_09-2 (2).mp4', 48, 7, 1280),
    ('bearfruits-hearts', f'{A}/INSTA3.mp4', 0, 3.4, 720),
    ('bearfruits-wave', f'{A}/INSTA14_B.mp4', 0, 4.1, 720),
    ('bearfruits-avocado', f'{A}/BF_AVOCADO_STOP-MO-02.mp4', 0, 4.7, 720),
    ('bearfruits-story', f'{A}/Comp 2_2.mp4', 0, 7, 540),
    # 03 Namma Farm
    ('namma-film', f'{P}/Namma Farm - Brand showreel.mp4', 8, 8, 1280),
    ('namma-case', f'{P}/Namma Farm - LinkedIn case study 15s.mp4', 4, 8, 540),
    ('namma-culture', f'{A}/Namma.mp4', 0, 8, 720),
    # 04 Make Haven FOF
    ('fof-program', f'{D}/Make Haven_FOF/FOF Motion/FOF Program Intro.mp4', 0, 10, 1280),
    ('fof-logo', f'{D}/Make Haven_FOF/FOF Motion/FOF Logo Intro.mp4', 0, 10, 720),
    ('fof-type', f'{A}/dc3ffa95-3f4b-4938-ac60-b8a591a417d9.mp4', 0, 7.8, 600),
    # 05 Esports & gaming promos
    ('esports-estaz', f'{A}/ESTAZ PRO MINI_Updated_1.mp4', 12, 7, 1280),
    ('esports-codashop', f'{A}/Codashop Trailer_Final_1.mp4', 7, 7, 720),
    ('esports-coda-story', f'{A}/Comp 7_3.mp4', 0, 5.6, 540),
    ('esports-mvp', f'{A}/mvp_1.mp4', 0, 6, 720),
    # 06 Web3 brand motion
    ('web3-real', f'{A}/FINAL VIDEO MONTAGE RWG.mp4', 8, 8, 1280),
    ('web3-wallet', f'{A}/OZoMro8gRfJVUIQLdH7Qzz7E8s.mp4', 0, 5, 720),
    ('web3-brick', f'{A}/BRICK WALL.mp4', 0, 5.5, 720),
    ('web3-sticker', f'{A}/Comp 8.mp4', 0, 5.1, 720),
    ('web3-token', f'{A}/bzr token black animated 01.mp4', 0, 6, 720),
    # 07 Product films
    ('product-nrj', f'{A}/export-2025-11-22 at 10.45.42.mp4', 0, 8, 1280),
    ('product-downy', f'{A}/DOWNY.mp4', 0, 10, 720),
    ('product-hs', f'{A}/NEWARABIC EDIT_H&S.mp4', 12.5, 6, 720),
    ('product-br', f'{A}/Boxes animation.mp4', 0, 5, 720),
    ('product-twistails', f'{A}/D1TgNow9vLS.mp4', 15, 7, 720),
    # 08 Brand idents & launch films
    ('idents-squizify', f'{A}/Squizify.mp4', 2, 8, 1280),
    ('idents-quantum', f'{A}/NEW QUANTUM.mp4', 0, 7, 720),
    ('idents-oro', f'{A}/Comp 1 2.mp4', 0, 4.7, 720),
    ('idents-given', f'{A}/Comp 1.mp4', 15, 8, 720),
    ('idents-getlost', f'{A}/GS_FINAL COMP _1920X1080.mp4', 0, 9.5, 720),
    ('idents-imagineers', f'{A}/Imagineers.mp4', 0, 8, 720),
    # Lab
    ('lab-camera', f'{A}/camera.mp4', 0, 6, 600),
    ('lab-spinner', f'{A}/spinner.mp4', 0, 4.2, 600),
    ('lab-ladder', f'{A}/Ladder.mp4', 0, 6, 600),
    ('lab-blocks', f'{A}/left align.mp4', 0, 8, 600),
    ('lab-toast', f'{A}/toastedfinal.mp4', 0, 6, 600),
    ('lab-cube', f'{A}/cube.mp4', 0, 3.8, 600),
    ('lab-pringles-kling', f'{A}/weavy-Kling First & Last Frame-2025-12-13 at 12.43.04.mp4', 0, 5.1, 720),
    ('lab-pringles-sora', f'{A}/weavy-Sora 2-2025-12-13 at 12.42.45.mp4', 0, 4, 720),
    ('lab-vivlo', f'{A}/VIVLO CHARACTER_Seedance 2.0_2026-07-01_14-22-38.mp4', 0, 5, 600),
    ('lab-portrait', f'{A}/Seedance 2.5_0001.mp4', 0, 5, 720),
    ('lab-cat', f'{A}/41496c8d-b190-44b1-94b5-853aaca0d249.mp4', 0, 8, 600),
    ('lab-health-ui', f'{A}/2 ready screen anim.mp4', 0, 6, 450),
    ('lab-agent-brimstone', f'{A}/Afu_wQHFnNU_720.mp4', 0, 8, 720),
    ('lab-agent-phoenix', f'{A}/PtjsTLfFrok_720.mp4', 0, 8, 720),
    ('lab-icons', f'{A}/Thumbnail05.mp4', 0, 2.6, 720),
    ('lab-triennale', f'{A}/Sound of Triennale 2025-Final_5_1.mp4', 140, 7, 720),
    # Rest of work covers
    ('work-netflix', f'{A}/WhatsApp Video 2026-07-01 at 02.25.09.mp4', 0, 8, 720),
]

POSTERS_ONLY = '--posters-only' in sys.argv
for cid, src, ss, dur, w in CLIPS:
    out = f'{OUT}/{cid}.mp4'
    if POSTERS_ONLY:  # poster from 40% into the clip (first frames are often a fade from black)
        subprocess.run([FF, '-y', '-v', 'error', '-ss', f'{dur * 0.4:.2f}', '-i', out, '-frames:v', '1',
                        '-c:v', 'libwebp', '-quality', '72', f'{OUT}/{cid}.webp'], check=True)
        continue
    vf = f"scale='min({w},iw)':-2:flags=lanczos,fps='min(30,source_fps)'"
    subprocess.run([FF, '-y', '-v', 'error', '-ss', str(ss), '-t', str(dur), '-i', src, '-an',
                    '-vf', vf, '-c:v', 'libx264', '-preset', 'slow', '-crf', '27', '-profile:v', 'high',
                    '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], check=True)
    subprocess.run([FF, '-y', '-v', 'error', '-ss', f'{dur * 0.4:.2f}', '-i', out, '-frames:v', '1',
                    '-c:v', 'libwebp', '-quality', '72', f'{OUT}/{cid}.webp'], check=True)
    print(f'{cid}: {os.path.getsize(out)//1024} KB')

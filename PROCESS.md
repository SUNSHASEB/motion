# Process log

The skills, plugins, tools and libraries used for each round, so the work can be reproduced or continued. (V3, the design portfolio, has its own log in the sunshaseb.github.io repo.)

## V4 round 1: motion-first portfolio (2026-12-17)

Brief: be inspired by therawmaterials.com and make V4 with motion and animation first, then the rest of the work. Separate repo, to send for motion design roles.

| Kind | Name | Used for |
|---|---|---|
| Tool | Claude built-in browser | Studying the Raw Materials reference (structure, motion, colour-coded sections), then previewing V4 at desktop and phone sizes |
| Tool | Python + OpenCV (`opencv-python-headless`) | Probing 80 local clips (length, size) and making frame contact sheets to curate them and write captions from what's visible |
| Tool | `imageio-ffmpeg` (bundled ffmpeg, libx264) | Encoding 53 silent web loops + WebP posters (`tools/encode_clips.py`) |
| Tool | Python + Pillow | Poster and link-preview images |
| Library | GSAP 3.13 + ScrollTrigger + SplitText, Lenis 1.3 (jsDelivr) | All motion: rail, counters, reveals, stacked cards, marquees, cursor |
| Font | Urbanist (Google Fonts), at Sunil's request; Kirgina Extra Bold for accents | Type |
| Service | git + GitHub | New repo, GitHub Pages |

Decisions made with Sunil: separate repo · look closer to Raw Materials (cream, grotesk, rounded cards) with his colours · motion sources: 2026 showreel + chapters, Namma Farm, Make Haven FOF, client clips · self-hosted short loops, full reel on YouTube · Urbanist.

Left out on purpose: a political-figure puzzle clip (risky for applications), the LNY Sage stills (barely move), Herbal Essences (role unclear).

Bugs found in review and fixed: reel bleeding through the cream around the hero letters (now a white screen layer plus a cream multiply layer); rail tabs frozen off-screen when ScrollTrigger.refresh ran during their intro (now refresh first, then intro, with clearProps); black posters from fade-in first frames (posters now 40% into each clip). Found after going live: the phone dock overflowed at 360–382px because hidden tab names still reserved width (now removed from layout when inactive).

Published: github.com/SUNSHASEB/motion → https://sunshaseb.github.io/motion/ (commits use the GitHub noreply address).

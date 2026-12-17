"""Render index.html from src/content.json.

Usage:  python3 tools/build.py
Standard library only. Edit copy, order and links in src/content.json, then re-run.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
C = json.loads((ROOT / 'src/content.json').read_text())
e = html.escape

SECTIONS = [  # id, label, colour token
    ('index', 'Index', 'index'),
    ('hello', 'Hello', 'hello'),
    ('reel', 'Reel', 'reel'),
    ('motion', 'Motion', 'motion'),
    ('lab', 'Lab', 'lab'),
    ('design', 'Design', 'design'),
    ('about', 'About', 'about'),
    ('contact', 'Contact', 'contact'),
]


def video(cid, cls='', ratio='16x9', lazy=True, label=None):
    """Silent looping clip with its poster; played by JS when in view."""
    lab = f' data-cursor="{e(label)}"' if label else ''
    return (f'<figure class="clip r{ratio} {cls}"{lab}>'
            f'<video muted loop playsinline preload="none" '
            f'data-src="assets/video/{cid}.mp4" aria-hidden="true"></video>'
            f'<img src="assets/video/{cid}.webp" alt="" {"loading=lazy" if lazy else ""} decoding="async">'
            f'</figure>')


def enter(num, name, total):
    return (f'<div class="enter" data-total="{total}">'
            f'<span>You are now entering <b>( {e(name)} )</b> section</span>'
            f'<span class="count"><i class="dot"></i><span class="roll"><span class="cur">{num}</span></span> / '
            f'<span class="step">01</span></span></div>')


def foot(name, num, step):
    return f'<footer class="card-foot"><span>({e(name)})</span><span><i class="dot"></i>{num} / {step:02d}</span></footer>'


def title_card(num, name, sub=''):
    s = f'<p class="title-sub">{e(sub)}</p>' if sub else ''
    return (f'<article class="card title-card" data-step>'
            f'<p class="title-num" data-count="{num}">{num}</p>{s}'
            f'<h2 class="title-word" data-split>{e(name)}</h2></article>')


p, L, h, r = C['person'], C['links'], C['hello'], C['reel']
out = []
w = out.append

# ---------- 00 Index (hero) ----------
w(f'''<section id="index" class="section" data-section="index" data-num="00">
  <article class="card hero" data-step>
    {video('reel-hero', 'hero-media', lazy=False)}
    <div class="hero-knock" aria-hidden="true"><span data-split="chars">MOTION</span></div>
    <div class="hero-tint" aria-hidden="true"></div>
    <div class="hero-ui">
      <p class="corner tl">{e(p["first"])}<br>{e(p["last"])}</p>
      <p class="corner tr">{e(p["role_a"])}<br>{e(p["role_b"])}</p>
      <h1 class="sr-only">{e(p["first"])} {e(p["last"])}: {e(p["role_a"])} {e(p["role_b"])}. Motion design portfolio.</h1>
      <a class="corner bl pill" href="#reel" data-cursor="Reel">Showreel {e(r["year"])} · {e(r["length"])}</a>
      <p class="corner br">Scroll <span class="arrow">↓</span></p>
    </div>
  </article>
</section>''')

# ---------- 01 Hello ----------
pts = ''.join(f'<li><span class="n">0{i+1}</span><p data-split="lines">{e(t)}</p></li>' for i, t in enumerate(h['points']))
w(f'''<section id="hello" class="section" data-section="hello" data-num="01">
  {enter('01', 'Hello', 4)}
  {title_card('01', 'Hello')}
  <article class="card outline statement" data-step>
    <p class="lead" data-split="lines">{e(h["intro"])}</p>
    <h2 class="stack"><span class="row ink" data-split>I'm</span><span class="row accent" data-split>{e(p["first"])}</span><span class="row accent" data-split>{e(p["last"])}</span></h2>
    {foot('Hello', '01', 2)}
  </article>
  <article class="card outline points" data-step>
    <ol>{pts}</ol>
    {foot('Hello', '01', 3)}
  </article>
  <div class="marquee" data-step aria-hidden="true"><div class="marquee-track">{''.join(f'<span>( {e(p["first"])} ) {e(h["marquee"])} ( {e(p["last"])} )</span>' for _ in range(4))}</div></div>
</section>''')

# ---------- 02 Reel ----------
chs = ''.join(
    f'<a class="chapter" href="{e(L["reel"])}" target="_blank" rel="noopener" data-cursor="Watch {e(c["t"])}">'
    f'{video(f"chapter-{i+1}", ratio="16x9")}'
    f'<p class="ch-meta"><span>{e(c["t"])}</span><span>0{i+1}</span></p>'
    f'<h3>{e(c["title"])}</h3><p class="ch-line">{e(c["line"])}</p></a>'
    for i, c in enumerate(r['chapters']))
w(f'''<section id="reel" class="section" data-section="reel" data-num="02">
  {enter('02', 'Reel', 3)}
  {title_card('02', 'Reel', 'One minute of motion. Games, brands, 3D and live action.')}
  <article class="card outline reel-card" data-step>
    <a class="reel-frame" href="{e(L["reel"])}" target="_blank" rel="noopener" data-cursor="Play with sound">
      {video('reel-hero', 'reel-media', ratio='16x9')}
      <span class="play-btn"><span class="tri"></span>Play full reel <small>{e(r["length"])} · sound on</small></span>
    </a>
    <dl class="facts"><div><dt>Length</dt><dd>{e(r["length"])}</dd></div><div><dt>Year</dt><dd>{e(r["year"])}</dd></div><div><dt>Mix</dt><dd>{e(r["mix"])}</dd></div><div><dt>Best with</dt><dd>Sound on</dd></div></dl>
    {foot('Reel', '02', 2)}
  </article>
  <article class="card outline chapters" data-step>
    <header class="row-head"><h3 data-split="lines">Six worlds. One minute.</h3><p>Hover to preview. Click to watch with sound.</p></header>
    <div class="chapter-grid">{chs}</div>
    {foot('Reel', '02', 3)}
  </article>
</section>''')

# ---------- 03 Motion ----------
projs = []
n = len(C['projects'])
for i, pj in enumerate(C['projects']):
    tags = ''.join(f'<li>{e(t)}</li>' for t in pj['tags'])
    clips = ''.join(video(cid, 'small', ratio) for cid, ratio in pj['clips'])
    projs.append(f'''<article class="card project" id="work-{pj["id"]}" data-step style="--i:{i}">
      <header class="proj-head">
        <p class="proj-index">03.{i+1}</p>
        <div class="proj-titles"><h3 data-split>{e(pj["title"])}</h3><p class="client">{e(pj["client"])}</p></div>
        <ul class="tags">{tags}</ul>
      </header>
      <div class="proj-body">
        {video(pj["hero"], 'big', label=pj["title"])}
        <div class="proj-side"><p data-split="lines">{e(pj["blurb"])}</p>
          <div class="strip">{clips}</div></div>
      </div>
      {foot(pj["client"].split(" · ")[0], '03', i + 2)}
    </article>''')
w(f'''<section id="motion" class="section" data-section="motion" data-num="03">
  {enter('03', 'Motion', n + 1)}
  {title_card('03', 'Motion', 'Selected work, 2018–2026')}
  <div class="stack-cards">{''.join(projs)}</div>
</section>''')

# ---------- 04 Lab ----------
tiles = ''.join(
    f'<li class="tile t{lb["ratio"]}">{video(lb["id"], ratio=lb["ratio"], label=lb["title"])}'
    f'<p class="tile-meta"><span>04.{i+1:02d}</span><span>{e(lb["kind"])}</span></p><h3>{e(lb["title"])}</h3></li>'
    for i, lb in enumerate(C['lab']))
w(f'''<section id="lab" class="section" data-section="lab" data-num="04">
  {enter('04', 'Lab', 2)}
  {title_card('04', 'Lab', '3D loops, kinetic type, UI motion and AI-assisted experiments.')}
  <article class="card outline lab-card" data-step>
    <ul class="lab-grid">{tiles}</ul>
    {foot('Lab', '04', 2)}
  </article>
</section>''')

# ---------- 05 Design (rest of work) ----------
works = ''.join(
    f'<a class="work-tile" href="{e(wk["href"])}" target="_blank" rel="noopener" data-cursor="Open deck">'
    f'{video(wk["cover"], ratio="16x9")}<p class="tile-meta"><span>05.{i+1:02d}</span><span>Figma deck ↗</span></p>'
    f'<h3>{e(wk["title"])}</h3></a>'
    for i, wk in enumerate(C['work']))
clients = ''.join(f'<li>{e(c)}</li>' for c in C['clients'])
w(f'''<section id="design" class="section" data-section="design" data-num="05">
  {enter('05', 'Design', 3)}
  {title_card('05', 'Design', 'The rest of the work: brand, product, games UI, experiential and campaigns.')}
  <article class="card outline work-card" data-step>
    <div class="work-grid">{works}</div>
    {foot('Design', '05', 2)}
  </article>
  <article class="card outline clients-card" data-step>
    <p class="label">( Brands I've worked with )</p>
    <ul class="clients">{clients}</ul>
    <a class="pill" href="{e(L["full_portfolio"])}" target="_blank" rel="noopener" data-magnetic>Full design portfolio ↗</a>
    {foot('Design', '05', 3)}
  </article>
</section>''')

# ---------- 06 About ----------
about = ''.join(f'<p data-split="lines">{e(t)}</p>' for t in C['about'])
w(f'''<section id="about" class="section" data-section="about" data-num="06">
  {enter('06', 'About', 2)}
  {title_card('06', 'About')}
  <article class="card outline about-card" data-step>
    <figure class="about-art"><img src="assets/img/portrait-binoculars.webp" alt="Illustrated self-portrait of Sunil looking through binoculars" loading="lazy"></figure>
    <div class="about-copy">{about}
      <p class="avail"><i class="dot live"></i>{e(p["availability"])}<br><span>{e(p["authorization"])}</span></p></div>
    {foot('About', '06', 2)}
  </article>
</section>''')

# ---------- 07 Contact ----------
w(f'''<section id="contact" class="section" data-section="contact" data-num="07">
  {enter('07', 'Contact', 1)}
  <article class="card contact-card" data-step>
    <p class="title-num">07</p>
    <h2 class="contact-big" data-split="chars">LET'S MAKE IT MOVE</h2>
    <ul class="contact-links">
      <li><a href="{e(L["linkedin"])}" target="_blank" rel="noopener" data-magnetic>LinkedIn ↗</a></li>
      <li><a href="{e(L["behance"])}" target="_blank" rel="noopener" data-magnetic>Behance ↗</a></li>
      <li><a href="{e(L["instagram"])}" target="_blank" rel="noopener" data-magnetic>Instagram ↗</a></li>
      <li><a href="{e(L["reel"])}" target="_blank" rel="noopener" data-magnetic>Showreel ↗</a></li>
    </ul>
    <div class="marquee name" aria-hidden="true"><div class="marquee-track">{''.join(f'<span><i class="dot big"></i>{e(p["first"]).upper()} {e(p["last"]).upper()}</span>' for _ in range(4))}</div></div>
    <p class="fine">© 2026 {e(p["first"])} {e(p["last"])} · Motion portfolio · Built with GSAP</p>
  </article>
</section>''')

rail = ''.join(
    f'<a class="tab tab-{key}" href="#{sid}" data-target="{sid}" style="--n:{i}">'
    f'<span class="tab-num">{i:02d}</span>'
    + ('<img class="tab-logo" src="assets/img/logo-s.svg" alt="">' if sid == 'index' else '')
    + f'<span class="tab-name">{e(label)}</span></a>'
    for i, (sid, label, key) in enumerate(SECTIONS))

page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(p["first"])} {e(p["last"])} — Motion &amp; Brand Art Director</title>
  <meta name="description" content="Motion design portfolio of {e(p["first"])} {e(p["last"])}: game trailers, product films, character animation, 3D loops and brand idents.">
  <meta name="theme-color" content="#efe9e2">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{e(p["first"])} {e(p["last"])} — Motion portfolio">
  <meta property="og:description" content="Game trailers, product films, character animation, 3D loops and brand idents.">
  <meta property="og:url" content="https://sunshaseb.github.io/motion/">
  <meta property="og:image" content="https://sunshaseb.github.io/motion/assets/img/og.jpg">
  <link rel="canonical" href="https://sunshaseb.github.io/motion/">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="assets/img/logo-s.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Urbanist:wght@300..700&display=swap" rel="stylesheet">
  <link rel="preload" href="assets/fonts/Kirgina-ExtraBold.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="src/tokens.css">
  <link rel="stylesheet" href="src/site.css">
  <script>document.documentElement.classList.add('js')</script>
  <script defer src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/ScrollTrigger.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/SplitText.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/lenis@1.3.4/dist/lenis.min.js"></script>
  <script defer src="src/main.js"></script>
</head>
<body>
  <a class="skip" href="#motion">Skip to work</a>
  <nav class="rail" aria-label="Sections">{rail}</nav>
  <div class="cursor" aria-hidden="true"><span class="cursor-label"></span></div>
  <main class="main">
{chr(10).join(out)}
  </main>
</body>
</html>
'''
(ROOT / 'index.html').write_text(page)
print(f'index.html written ({len(page)//1024} KB)')

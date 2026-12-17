// V4 motion layer. GSAP 3.13 (ScrollTrigger, SplitText) + Lenis smooth scroll.
// Everything degrades: without JS the page is fully readable; with reduced
// motion there is no smooth scroll, no reveals, and clips play on click.
(() => {
  const root = document.documentElement;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(pointer: fine)').matches;
  const { gsap, ScrollTrigger, SplitText, Lenis } = window;
  const G = !!(gsap && ScrollTrigger);
  if (G) gsap.registerPlugin(ScrollTrigger, ...(SplitText ? [SplitText] : []));

  /* ---------- Clips: load + play only while visible ---------- */
  const clips = [...document.querySelectorAll('.clip')];
  const play = (f) => {
    const v = f.querySelector('video');
    if (!v.src) v.src = v.dataset.src;
    const p = v.play();
    if (p) p.then(() => f.classList.add('playing')).catch(() => {});
  };
  const pause = (f) => { const v = f.querySelector('video'); if (v.src && !v.paused) v.pause(); };
  // Grids with many tiles play on hover (desktop) so only one decodes at a time.
  const hoverHost = (f) => (fine ? f.closest('.tile, .chapter, .work-tile') : null);

  if (reduced) {
    clips.forEach((f) => f.addEventListener('click', (ev) => {
      if (f.closest('a')) return;
      ev.preventDefault();
      const v = f.querySelector('video');
      v.paused ? play(f) : pause(f);
    }));
  } else {
    const io = new IntersectionObserver((entries) => entries.forEach(({ target, isIntersecting }) => {
      if (hoverHost(target)) { if (!isIntersecting) pause(target); return; }
      isIntersecting ? play(target) : pause(target);
    }), { threshold: 0.3 });
    clips.forEach((f) => {
      io.observe(f);
      const host = hoverHost(f);
      if (host) {
        host.addEventListener('pointerenter', () => play(f));
        host.addEventListener('pointerleave', () => pause(f));
      }
    });
  }

  /* ---------- Smooth scroll + anchors ---------- */
  let lenis = null;
  if (G && Lenis && !reduced) {
    lenis = new Lenis({ lerp: 0.1, smoothWheel: true });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add((t) => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }
  const goTo = (id) => {
    const el = document.getElementById(id);
    if (!el) return;
    if (lenis) lenis.scrollTo(el, { offset: -16, duration: 1.4 });
    else el.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth' });
    history.replaceState(null, '', id === 'index' ? location.pathname : `#${id}`);
  };
  document.querySelectorAll('a[href^="#"]').forEach((a) => a.addEventListener('click', (ev) => {
    const id = a.getAttribute('href').slice(1);
    if (!id) return;
    ev.preventDefault();
    goTo(id);
  }));

  /* ---------- Rail: the tab for the section in view grows ---------- */
  const tabs = new Map([...document.querySelectorAll('.tab')].map((t) => [t.dataset.target, t]));
  const sections = [...document.querySelectorAll('.section')];
  let current = null;
  const setActive = (id) => {
    if (id === current) return;
    current = id;
    tabs.forEach((t, key) => t.classList.toggle('is-active', key === id));
    if (id !== 'index' && location.hash !== `#${id}`) history.replaceState(null, '', `#${id}`);
  };
  if (G) {
    sections.forEach((s) => ScrollTrigger.create({
      trigger: s, start: 'top 45%', end: 'bottom 45%',
      onToggle: (self) => self.isActive && setActive(s.id),
    }));
  } else {
    const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && setActive(e.target.id)), { rootMargin: '-45% 0px -54% 0px' });
    sections.forEach((s) => io.observe(s));
  }
  setActive(location.hash.slice(1) || 'index');

  if (!G) { root.classList.add('no-gsap'); return; }

  /* ---------- "Entering" bar counters roll as cards pass ---------- */
  sections.forEach((s) => {
    const bar = s.querySelector('.enter .step');
    if (!bar) return;
    const steps = [...s.querySelectorAll('[data-step]')];
    let shown = 1;
    const show = (n) => {
      if (n === shown) return;
      const dir = n > shown ? 1 : -1;
      shown = n;
      if (reduced) { bar.textContent = String(n).padStart(2, '0'); return; }
      gsap.to(bar, { yPercent: -100 * dir, opacity: 0, duration: 0.18, ease: 'power2.in', onComplete: () => {
        bar.textContent = String(n).padStart(2, '0');
        gsap.fromTo(bar, { yPercent: 100 * dir, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.3, ease: 'power3.out' });
      } });
    };
    steps.forEach((el, i) => ScrollTrigger.create({
      trigger: el, start: 'top 55%', end: 'bottom 55%',
      onToggle: (self) => self.isActive && show(i + 1),
    }));
  });

  if (reduced) return;

  /* ---------- Cursor + magnetic buttons ---------- */
  if (fine) {
    root.classList.add('has-cursor');
    const cur = document.querySelector('.cursor');
    const label = cur.querySelector('.cursor-label');
    const x = gsap.quickTo(cur, 'x', { duration: 0.35, ease: 'power3' });
    const y = gsap.quickTo(cur, 'y', { duration: 0.35, ease: 'power3' });
    addEventListener('pointermove', (e) => { x(e.clientX); y(e.clientY); }, { passive: true });
    document.querySelectorAll('[data-cursor]').forEach((el) => {
      el.addEventListener('pointerenter', () => { label.textContent = el.dataset.cursor; cur.classList.add('on'); });
      el.addEventListener('pointerleave', () => cur.classList.remove('on'));
    });
    document.querySelectorAll('[data-magnetic]').forEach((el) => {
      const mx = gsap.quickTo(el, 'x', { duration: 0.5, ease: 'power3' });
      const my = gsap.quickTo(el, 'y', { duration: 0.5, ease: 'power3' });
      el.addEventListener('pointermove', (e) => {
        const r = el.getBoundingClientRect();
        mx((e.clientX - r.left - r.width / 2) * 0.3);
        my((e.clientY - r.top - r.height / 2) * 0.4);
      });
      el.addEventListener('pointerleave', () => { mx(0); my(0); });
    });
  }

  /* ---------- Marquees: drift, speed up with scroll, flip direction ---------- */
  document.querySelectorAll('.marquee-track').forEach((track) => {
    const loop = gsap.to(track, { xPercent: -50, duration: track.closest('.name') ? 22 : 34, ease: 'none', repeat: -1 });
    let dir = 1;
    ScrollTrigger.create({
      trigger: track.parentElement, start: 'top bottom', end: 'bottom top',
      onUpdate: (self) => {
        dir = self.direction;
        const boost = 1 + Math.min(Math.abs(self.getVelocity()) / 350, 5);
        gsap.to(loop, { timeScale: dir * boost, duration: 0.2, overwrite: true });
        gsap.to(loop, { timeScale: dir, duration: 1.2, delay: 0.2, ease: 'power2.out' });
      },
    });
  });

  /* ---------- Hero ---------- */
  const heroWord = document.querySelector('.hero-knock > span');
  gsap.to(heroWord, { yPercent: -10, scaleY: 1.22, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });
  gsap.to('.hero', { scale: 0.94, borderRadius: 56, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });

  /* ---------- Stacked project cards: previous card sinks as the next arrives ---------- */
  const cards = [...document.querySelectorAll('.project')];
  const stickable = () => innerWidth > 860;
  const fits = (c) => c.offsetHeight <= innerHeight - parseFloat(getComputedStyle(c).top) - 16;
  cards.forEach((c) => c.classList.toggle('no-stick', !stickable() || !fits(c)));
  cards.forEach((c, i) => {
    const next = cards[i + 1];
    if (!next || c.classList.contains('no-stick')) return;
    gsap.to(c, {
      scale: 0.93, '--dim': 0.35, ease: 'none',
      scrollTrigger: { trigger: next, start: 'top bottom', end: 'top top+=80', scrub: true },
    });
  });

  /* ---------- Text reveals (after fonts so line breaks are final) ---------- */
  document.fonts.ready.then(() => {
    if (SplitText) {
      document.querySelectorAll('[data-split]').forEach((el) => {
        const mode = el.dataset.split || 'chars';
        const inHero = !!el.closest('.hero');
        const split = SplitText.create(el, { type: mode === 'lines' ? 'lines' : 'words,chars', mask: mode === 'lines' ? 'lines' : 'words' });
        const targets = mode === 'lines' ? split.lines : split.chars;
        gsap.from(targets, {
          yPercent: 110, duration: mode === 'lines' ? 1 : 1.1, ease: 'expo.out',
          stagger: mode === 'lines' ? 0.08 : 0.025,
          delay: inHero ? 0.25 : 0,
          scrollTrigger: inHero ? undefined : { trigger: el, start: 'top 88%', once: true },
        });
      });
    }
    // Refresh BEFORE the intros: a refresh mid-tween bakes the in-between
    // transform into the element (seen as rail tabs stuck off-screen).
    ScrollTrigger.refresh();
    gsap.from('.hero-ui .corner', { opacity: 0, y: 14, duration: 0.9, stagger: 0.08, ease: 'power3.out', delay: 0.5, clearProps: 'transform,opacity' });
    gsap.from('.rail .tab', { xPercent: -110, duration: 0.9, stagger: 0.05, ease: 'expo.out', delay: 0.15, clearProps: 'transform' });
  });

  /* ---------- Clip entrances ---------- */
  gsap.utils.toArray('.chapter, .tile, .work-tile, .strip .clip').forEach((el) => {
    gsap.from(el, { y: 40, opacity: 0, duration: 0.9, ease: 'power3.out', scrollTrigger: { trigger: el, start: 'top 92%', once: true } });
  });
  gsap.utils.toArray('.clip.big, .reel-frame, .about-art').forEach((el) => {
    gsap.fromTo(el, { clipPath: 'inset(12% 8% 12% 8% round 28px)' }, {
      clipPath: 'inset(0% 0% 0% 0% round 20px)', ease: 'none',
      scrollTrigger: { trigger: el, start: 'top 95%', end: 'top 45%', scrub: true },
    });
  });
})();

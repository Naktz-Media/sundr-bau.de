// S&R Bau GmbH – small, dependency-free interactions.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Split hero headline into words for the rise animation
  $$('[data-split]').forEach((h) => {
    let i = 0;
    h.innerHTML = h.innerHTML.split(/(<br\s*\/?>)/).map((part) => (/^<br/.test(part) ? part
      : part.split(/(\s+)/).map((w) => (w.trim() ? `<span class="w"><span style="--i:${i++}">${w}</span></span>` : w)).join(''))).join('');
  });

  // Leistungen dropdown (click / keyboard)
  $$('.nav__drop').forEach((d) => {
    const b = $('button', d);
    b.addEventListener('click', () => { const o = d.classList.toggle('is-open'); b.setAttribute('aria-expanded', o); });
    document.addEventListener('click', (ev) => { if (!d.contains(ev.target)) { d.classList.remove('is-open'); b.setAttribute('aria-expanded', 'false'); } });
  });

  // Full-screen menu
  const ov = $('#overlay');
  const burger = $('.nav__burger');
  const openMenu = (o) => {
    ov.hidden = !o; burger.setAttribute('aria-expanded', o);
    document.documentElement.style.overflow = o ? 'hidden' : '';
    if (o) { $$('.overlay__nav a', ov).forEach((a, i) => a.style.setProperty('--i', i)); $('.overlay__close', ov).focus(); } else burger.focus();
  };
  burger?.addEventListener('click', () => openMenu(true));
  $('.overlay__close')?.addEventListener('click', () => openMenu(false));
  ov?.addEventListener('click', (ev) => { if (ev.target === ov) openMenu(false); });

  // Reveal on scroll
  const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } }), { threshold: 0.12, rootMargin: '0px 0px -40px' });
  $$('[data-reveal]').forEach((el) => (reduce ? el.classList.add('is-in') : io.observe(el)));

  // Count-up numbers
  const cio = new IntersectionObserver((es) => es.forEach((en) => {
    if (!en.isIntersecting) return; cio.unobserve(en.target);
    const el = en.target; const to = +el.dataset.count; if (reduce) return;
    const t0 = performance.now();
    const tick = (t) => { const p = Math.min(1, (t - t0) / 1400); el.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))); if (p < 1) requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  }), { threshold: 0.6 });
  $$('[data-count]').forEach((el) => cio.observe(el));

  // Service timeline: progress line follows the active item, auto-advances until the user hovers
  $$('[data-timeline]').forEach((tl) => {
    const items = $$('.tl__item', tl); const line = $('.tl__line', tl);
    let cur = items.findIndex((x) => x.classList.contains('is-on')); let timer;
    const set = (i) => { cur = i; items.forEach((x, k) => x.classList.toggle('is-on', k === i)); line.style.setProperty('--p', `${(i / (items.length - 1)) * 100}%`); };
    set(cur < 0 ? 0 : cur);
    const run = () => { if (!reduce) timer = setInterval(() => set((cur + 1) % items.length), 2600); };
    items.forEach((x, i) => { x.addEventListener('mouseenter', () => { clearInterval(timer); set(i); }); x.addEventListener('focus', () => { clearInterval(timer); set(i); }); });
    tl.addEventListener('mouseleave', run);
    run();
  });

  // Process steps and review cards: one active card that follows hover/focus
  const group = (sel) => $$(sel).forEach((wrap) => {
    const cards = $$(':scope > *', wrap).filter((c) => !c.classList.contains('rcard--cta'));
    cards.forEach((c) => ['mouseenter', 'focus'].forEach((ev) => c.addEventListener(ev, () => cards.forEach((o) => o.classList.toggle('is-on', o === c)))));
  });
  group('.steps'); group('.rcards');

  // Floating thumbnails drift with scroll
  const floats = $$('[data-par]');
  if (floats.length && !reduce) {
    const onScroll = () => floats.forEach((f) => { const r = f.parentElement.getBoundingClientRect(); f.style.transform = `translateY(${(r.top - innerHeight / 2) * f.dataset.par}px)`; });
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  // PV estimate (850 kWh per kWp, ~430 W modules)
  $$('[data-calc]').forEach((c) => {
    const r = $('[data-calc-range]', c); const fmt = new Intl.NumberFormat('de-DE');
    const upd = () => { const k = +r.value; $('[data-calc-kwp]', c).textContent = `${k} kWp`; $('[data-calc-kwh]', c).textContent = fmt.format(Math.round(k * 850 / 50) * 50); $('[data-calc-mod]', c).textContent = Math.ceil(k / 0.43); };
    r.addEventListener('input', upd); upd();
  });

  // Map pin toggles its card
  $$('.map__pin').forEach((p) => p.addEventListener('click', () => p.classList.toggle('is-open')));

  // Before/after sliders
  $$('.compare').forEach((c) => { const r = $('input', c); r.addEventListener('input', () => c.style.setProperty('--pos', `${r.value}%`)); });

  // Gallery filter
  $$('.filters').forEach((f) => {
    const gal = f.closest('.panel').querySelector('.gal');
    $$('[data-filter]', f).forEach((b) => b.addEventListener('click', () => {
      $$('[data-filter]', f).forEach((x) => x.classList.toggle('is-on', x === b));
      $$('.gal__item', gal).forEach((it) => it.classList.toggle('is-hidden', b.dataset.filter !== 'all' && it.dataset.cat !== b.dataset.filter));
    }));
  });

  // Lightbox
  const lb = $('.lightbox');
  if (lb) {
    let list = []; let idx = 0;
    const show = (i) => { idx = (i + list.length) % list.length; const a = list[idx]; const im = $('img', lb); im.src = a.href; im.alt = $('img', a).alt; $('figcaption', lb).textContent = `${$('img', a).alt} · ${idx + 1} / ${list.length}`; };
    const close = () => { lb.hidden = true; document.documentElement.style.overflow = ''; };
    document.addEventListener('click', (ev) => {
      const a = ev.target.closest('[data-lightbox]'); if (!a) return;
      ev.preventDefault();
      list = $$('[data-lightbox]', a.closest('.gal')).filter((x) => !x.classList.contains('is-hidden'));
      show(list.indexOf(a)); lb.hidden = false; document.documentElement.style.overflow = 'hidden'; $('.lightbox__close', lb).focus();
    });
    $('.lightbox__close', lb).addEventListener('click', close);
    $('.lightbox__prev', lb).addEventListener('click', () => show(idx - 1));
    $('.lightbox__next', lb).addEventListener('click', () => show(idx + 1));
    lb.addEventListener('click', (ev) => { if (ev.target === lb || ev.target.tagName === 'FIGURE') close(); });
    document.addEventListener('keydown', (ev) => {
      if (ev.key === 'Escape') { if (!lb.hidden) close(); else if (ov && !ov.hidden) openMenu(false); }
      if (lb.hidden) return;
      if (ev.key === 'ArrowLeft') show(idx - 1);
      if (ev.key === 'ArrowRight') show(idx + 1);
    });
  }

  // Forms: no server, so compose an e-mail to the company
  $$('form[data-mailto]').forEach((f) => f.addEventListener('submit', (ev) => {
    ev.preventDefault();
    const lines = [...new FormData(f)].filter(([, v]) => v).map(([k, v]) => `${k === 'kontakt' ? 'Bitte rufen Sie mich zurück' : k}: ${v}`);
    location.href = `mailto:info@sundr-bau.de?subject=${encodeURIComponent(f.dataset.mailto)}&body=${encodeURIComponent(lines.join('\n'))}`;
    f.classList.add('is-sent');
  }));
})();

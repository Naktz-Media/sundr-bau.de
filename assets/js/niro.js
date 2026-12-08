// S&R Bau GmbH – small, dependency-free interactions.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const root = document.documentElement;

  // Header turns solid once the page scrolls
  const top = $('[data-top]');
  const solid = () => top?.classList.toggle('is-solid', scrollY > 30);
  addEventListener('scroll', solid, { passive: true }); solid();

  // Leistungen dropdown (click / keyboard)
  $$('.drop').forEach((d) => {
    const b = $('button', d);
    b.addEventListener('click', () => { const o = d.classList.toggle('is-open'); b.setAttribute('aria-expanded', o); });
    document.addEventListener('click', (ev) => { if (!d.contains(ev.target)) { d.classList.remove('is-open'); b.setAttribute('aria-expanded', 'false'); } });
  });

  // Mobile drawer
  const drawer = $('#drawer');
  const burger = $('.burger');
  const openMenu = (o) => {
    drawer.hidden = !o; burger.setAttribute('aria-expanded', o);
    burger.setAttribute('aria-label', o ? 'Menü schließen' : 'Menü öffnen');
    root.style.overflow = o ? 'hidden' : '';
    top?.classList.toggle('is-solid', o || scrollY > 30);
  };
  burger?.addEventListener('click', () => openMenu(drawer.hidden));
  $$('a', drawer || document.createElement('div')).forEach((a) => a.addEventListener('click', () => openMenu(false)));
  addEventListener('resize', () => { if (drawer && !drawer.hidden && innerWidth > 1080) openMenu(false); });

  // Reveal on scroll
  const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); } }), { threshold: 0, rootMargin: '0px 0px -12% 0px' });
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

  // Projects accordion: one open panel, opens on click / Enter / hover (desktop)
  $$('[data-acc]').forEach((acc) => {
    const items = $$('.acc__item', acc);
    const set = (it) => items.forEach((x) => { const on = x === it; x.classList.toggle('is-on', on); x.setAttribute('aria-expanded', on); });
    items.forEach((it) => {
      it.addEventListener('click', () => set(it));
      it.addEventListener('keydown', (ev) => { if ((ev.key === 'Enter' || ev.key === ' ') && ev.target === it) { ev.preventDefault(); set(it); } });
    });
    set(items.find((x) => x.classList.contains('is-on')) || items[0]);
  });

  // Before/after sliders
  $$('.compare').forEach((c) => { const r = $('input', c); r.addEventListener('input', () => c.style.setProperty('--pos', `${r.value}%`)); });

  // Gallery filter
  $$('.chips').forEach((f) => {
    const gal = f.closest('section').querySelector('.gal');
    $$('[data-filter]', f).forEach((b) => b.addEventListener('click', () => {
      $$('[data-filter]', f).forEach((x) => { x.classList.toggle('is-on', x === b); x.setAttribute('aria-pressed', x === b); });
      $$('.gal__item', gal).forEach((it) => it.classList.toggle('is-hidden', b.dataset.filter !== 'all' && it.dataset.cat !== b.dataset.filter));
    }));
  });

  // Lightbox
  const lb = $('.lightbox');
  let lbOpen = false;
  if (lb) {
    let list = []; let idx = 0; let back = null;
    const show = (i) => { idx = (i + list.length) % list.length; const a = list[idx]; const im = $('img', lb); im.src = a.href; im.alt = $('img', a).alt; $('figcaption', lb).textContent = `${$('img', a).alt} · ${idx + 1} / ${list.length}`; };
    const close = () => { lb.hidden = true; lbOpen = false; root.style.overflow = ''; back?.focus(); };
    document.addEventListener('click', (ev) => {
      const a = ev.target.closest('[data-lightbox]'); if (!a) return;
      ev.preventDefault(); back = a;
      list = $$('[data-lightbox]', a.closest('.gal, .strip') || document).filter((x) => !x.classList.contains('is-hidden'));
      show(list.indexOf(a)); lb.hidden = false; lbOpen = true; root.style.overflow = 'hidden'; $('.lightbox__close', lb).focus();
    });
    $('.lightbox__close', lb).addEventListener('click', close);
    $('.lightbox__prev', lb).addEventListener('click', () => show(idx - 1));
    $('.lightbox__next', lb).addEventListener('click', () => show(idx + 1));
    lb.addEventListener('click', (ev) => { if (ev.target === lb || ev.target.tagName === 'FIGURE') close(); });
    let x0 = null;
    lb.addEventListener('touchstart', (ev) => { x0 = ev.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', (ev) => { if (x0 === null) return; const dx = ev.changedTouches[0].clientX - x0; if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1)); x0 = null; });
    document.addEventListener('keydown', (ev) => {
      if (!lbOpen) return;
      if (ev.key === 'Escape') close();
      if (ev.key === 'ArrowLeft') show(idx - 1);
      if (ev.key === 'ArrowRight') show(idx + 1);
    });
  }
  document.addEventListener('keydown', (ev) => { if (ev.key === 'Escape' && !lbOpen && drawer && !drawer.hidden) { openMenu(false); burger.focus(); } });

  // Forms: no server, so compose an e-mail to the company
  $$('form[data-mailto]').forEach((f) => f.addEventListener('submit', (ev) => {
    ev.preventDefault();
    const lines = [...new FormData(f)].filter(([, v]) => v).map(([k, v]) => `${k === 'kontakt' ? 'Bitte rufen Sie mich zurück' : k}: ${v}`);
    location.href = `mailto:info@sundr-bau.de?subject=${encodeURIComponent(f.dataset.mailto)}&body=${encodeURIComponent(lines.join('\n'))}`;
    f.classList.add('is-sent');
  }));
})();

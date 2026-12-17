/* Kukuletta Organizasyon — hafif, bağımlılıksız arayüz betiği */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  document.documentElement.classList.remove('no-js');

  /* Header: kaydırınca dolgu, mobil menü */
  const hdr = $('.hdr');
  const burger = $('.burger');
  const onScroll = () => hdr.classList.toggle('is-solid', window.scrollY > 40);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  const setMenu = open => {
    hdr.classList.toggle('is-open', open);
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Menüyü kapat' : 'Menüyü aç');
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => setMenu(!hdr.classList.contains('is-open')));
  $$('.nav a').forEach(a => a.addEventListener('click', () => setMenu(false)));
  window.addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });
  window.matchMedia('(min-width:961px)').addEventListener('change', () => setMenu(false));

  /* Scroll reveal */
  const rv = $$('.rv');
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    rv.forEach(el => io.observe(el));
  } else rv.forEach(el => el.classList.add('in'));

  /* Galeri: filtre + lightbox */
  const grid = $('.masonry');
  if (grid) {
    const items = $$('.g', grid);
    $$('.filters button').forEach(btn => btn.addEventListener('click', () => {
      $$('.filters button').forEach(b => b.setAttribute('aria-pressed', b === btn));
      const f = btn.dataset.f;
      items.forEach(it => {
        const show = f === 'all' || it.dataset.cat.split(' ').includes(f);
        if (show) { it.hidden = false; requestAnimationFrame(() => it.classList.remove('is-out')); }
        else { it.classList.add('is-out'); setTimeout(() => { if (it.classList.contains('is-out')) it.hidden = true; }, 350); }
      });
    }));

    const lb = $('.lb'), lbImg = $('.lb__stage img', lb), lbCap = $('.lb__cap', lb), lbCount = $('.lb__count', lb);
    let cur = 0, last = null;
    const vis = () => items.filter(i => !i.hidden);
    const show = i => {
      const list = vis(); cur = (i + list.length) % list.length;
      const it = list[cur], im = $('img', it);
      lbImg.src = im.dataset.full || im.currentSrc || im.src;
      lbImg.alt = im.alt;
      lbCap.innerHTML = `${$('b', it).textContent}<small>${$('small', it).textContent}</small>`;
      lbCount.textContent = `${cur + 1} / ${list.length}`;
    };
    const open = it => { last = it; show(vis().indexOf(it)); lb.classList.add('is-on'); lb.setAttribute('aria-hidden', 'false'); document.body.style.overflow = 'hidden'; $('.lb__close', lb).focus(); };
    const close = () => { lb.classList.remove('is-on'); lb.setAttribute('aria-hidden', 'true'); document.body.style.overflow = ''; last && last.focus(); };
    items.forEach(it => it.addEventListener('click', () => open(it)));
    $('.lb__close', lb).addEventListener('click', close);
    $('.lb__prev', lb).addEventListener('click', () => show(cur - 1));
    $('.lb__next', lb).addEventListener('click', () => show(cur + 1));
    lb.addEventListener('click', e => { if (e.target === lb || e.target.classList.contains('lb__stage')) close(); });
    window.addEventListener('keydown', e => {
      if (!lb.classList.contains('is-on')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') show(cur - 1);
      if (e.key === 'ArrowRight') show(cur + 1);
    });
    let sx = 0;
    lb.addEventListener('touchstart', e => { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) show(cur + (dx < 0 ? 1 : -1)); });
  }

  /* Teklif formu — yalnızca görsel demo (backend yok) */
  const form = $('#teklif-form');
  if (form) {
    form.addEventListener('submit', e => {
      e.preventDefault();
      let ok = true;
      $$('[required]', form).forEach(el => {
        const bad = !el.value.trim() || (el.type === 'tel' && el.value.replace(/\D/g, '').length < 10);
        el.closest('.f').classList.toggle('is-bad', bad);
        if (bad) ok = false;
      });
      if (!ok) { $('.is-bad input, .is-bad select', form)?.focus(); return; }
      form.hidden = true;
      const done = $('#teklif-ok'); done.classList.add('is-on'); done.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
    form.addEventListener('input', e => e.target.closest('.f')?.classList.remove('is-bad'));
  }
})();

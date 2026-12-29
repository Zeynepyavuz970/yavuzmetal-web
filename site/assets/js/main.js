{
  const WA = '905325597340';

  // mobil menü
  const btn = document.querySelector('.menu-btn');
  const nav = document.querySelector('nav.main');
  if (btn && nav) btn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open);
  });

  document.querySelectorAll('[data-year]').forEach(e => e.textContent = new Date().getFullYear());


}

// iletişim formu
{
  const f = document.getElementById('form');
  if (f) {
    const t = document.getElementById('f-t'); const t0 = performance.now();
    const st = f.querySelector('.fstatus');
    const say = (m, ok) => { st.textContent = m; st.className = 'fstatus ' + (ok ? 'ok' : 'err'); };
    f.addEventListener('submit', async e => {
      e.preventDefault();
      if (!f.ad.value.trim() || !f.telefon.value.trim() || !f.konum.value.trim()) return say('Lütfen yıldızlı alanları doldurun.');
      if (!f.kvkk.checked) return say('Devam etmek için KVKK metnini onaylayın.');
      const files = f.querySelector('#f-foto').files;
      if (files.length > 3) return say('En fazla 3 fotoğraf ekleyebilirsiniz.');
      for (const x of files) if (x.size > 5 * 1024 * 1024) return say('Her fotoğraf en fazla 5 MB olabilir.');
      if (t) t.value = Math.round(performance.now() - t0); // sayfada gecen sure (ms), saat farkindan etkilenmez
      const b = f.querySelector('button[type=submit]'); b.disabled = true; say('Gönderiliyor…', true);
      try {
        const r = await fetch(f.action, {method: 'POST', body: new FormData(f), headers: {'Accept': 'application/json'}});
        const j = await r.json();
        if (j.ok) { f.reset(); say('Mesajınız bize ulaştı, en kısa sürede dönüş yapacağız. Teşekkürler!', true); }
        else say(j.hata || 'Mesaj gönderilemedi, lütfen bizi telefonla arayın.');
      } catch (err) { say('Mesaj şu an gönderilemedi. Lütfen 0532 559 73 40 numarasından bize ulaşın.'); }
      b.disabled = false;
    });
  }
}

// harita
{
  const m = document.getElementById('harita'), b = document.getElementById('harita-ac');
  const load = () => {
    const f = document.createElement('iframe');
    f.title = 'Yavuz Metal konumu, haritada'; f.src = m.dataset.src; f.loading = 'lazy';
    f.referrerPolicy = 'no-referrer-when-downgrade';
    m.replaceChildren(f);
  };
  if (m && b) {
    b.addEventListener('click', load);
    if (/hurdakablom\.com$/.test(location.hostname)) load(); // canlı sitede harita doğrudan açılır
  }
}

// giriş slaytı
{
  const root = document.querySelector('.slider');
  if (root) {
    const slides = [...root.querySelectorAll('.slide')], dots = [...root.querySelectorAll('.s-dots button')];
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    let i = 0, timer;
    const go = n => {
      i = (n + slides.length) % slides.length;
      slides.forEach((s, k) => { s.classList.toggle('is-active', k === i); s.setAttribute('aria-hidden', k !== i); });
      dots.forEach((d, k) => d.toggleAttribute('aria-current', k === i));
      const img = slides[i].querySelector('img'); if (img) img.loading = 'eager';
    };
    const play = () => { if (!still) { clearInterval(timer); timer = setInterval(() => go(i + 1), 6500); } };
    root.querySelector('.prev').addEventListener('click', () => { go(i - 1); play(); });
    root.querySelector('.next').addEventListener('click', () => { go(i + 1); play(); });
    dots.forEach((d, k) => d.addEventListener('click', () => { go(k); play(); }));
    root.addEventListener('mouseenter', () => clearInterval(timer));
    root.addEventListener('mouseleave', play);
    root.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') { go(i - 1); play(); } if (e.key === 'ArrowRight') { go(i + 1); play(); } });
    let x0 = null;
    root.addEventListener('touchstart', e => x0 = e.touches[0].clientX, {passive: true});
    root.addEventListener('touchend', e => { if (x0 === null) return; const dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) { go(i + (dx < 0 ? 1 : -1)); play(); } x0 = null; });
    play();
  }
}

// galeri şeridi: oklar + yavaş otomatik kayma
document.querySelectorAll('.gal-wrap').forEach(w => {
  const g = w.querySelector('.gal');
  const step = () => (g.querySelector('figure')?.offsetWidth || 300) + 16;
  const move = d => {
    const end = g.scrollLeft + g.clientWidth >= g.scrollWidth - 5;
    if (d > 0 && end) g.scrollTo({left: 0}); else g.scrollBy({left: d * step()});
  };
  w.querySelector('.prev').addEventListener('click', () => { move(-1); play(); });
  w.querySelector('.next').addEventListener('click', () => { move(1); play(); });
  g.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') move(-1); if (e.key === 'ArrowRight') move(1); });
  let t;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const play = () => { clearInterval(t); if (!still) t = setInterval(() => move(1), 3500); };
  ['mouseenter', 'touchstart', 'focusin'].forEach(ev => w.addEventListener(ev, () => clearInterval(t), {passive: true}));
  w.addEventListener('mouseleave', play);
  play();
});

// tesis videolari: sadece ekranda gorunurken oynat (veri ve pil tasarrufu)
(() => {
  const vids = document.querySelectorAll('.vids video, .gal video');
  if (!vids.length) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) { vids.forEach(v => v.setAttribute('controls', '')); return; }
  const io = new IntersectionObserver(es => es.forEach(e => {
    const v = e.target;
    if (e.isIntersecting) { v.preload = 'auto'; v.play().catch(() => v.setAttribute('controls', '')); } else v.pause();
  }), {threshold: 0.35});
  vids.forEach(v => io.observe(v));
})();

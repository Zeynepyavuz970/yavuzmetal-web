// LME + döviz: üst şerit ve piyasa kartları
{
  const track = document.querySelector('.t-track');
  const boxes = document.querySelectorAll('[data-market]');
  if (track || boxes.length) {
    const ADLAR = {bakir: 'Bakır', aluminyum: 'Alüminyum'};
    const n = (v, d = 0) => Number(v).toLocaleString('tr-TR', {minimumFractionDigits: d, maximumFractionDigits: d});
    const ch = v => v == null ? '' : `<span class="${v > 0 ? 'up' : v < 0 ? 'down' : 'flat'}">${v > 0 ? '▲' : v < 0 ? '▼' : '•'} %${n(Math.abs(v), 2)}</span>`;
    const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
    const tarihTR = s => { const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || ''); return esc(m ? `${m[3]}.${m[2]}.${m[1]}` : (s || '')); };
    const get = async u => { const r = await fetch(u, {cache: 'no-store'}); if (!r.ok) throw 0; const j = await r.json(); if (!j.lme) throw 0; return j; };
    (async () => {
      let d;
      try { d = await get('api/piyasa.php'); } catch (e) { try { d = await get('assets/piyasa-yedek.json'); } catch (e2) { return; } }
      const metals = Object.keys(ADLAR).filter(k => d.lme[k] && d.lme[k].usd > 0);
      const kurlar = ['USD', 'EUR'].filter(k => d.kur && d.kur[k] > 0);
      if (track) {
        const one = metals.map(k => `<span class="t-item"><b>LME ${ADLAR[k]}</b> $${n(d.lme[k].usd)}<small>/ton</small> ${ch(d.lme[k].degisim)}</span>`).join('')
          + kurlar.map(k => `<span class="t-item"><b>${k}/TL</b> ${n(d.kur[k], 4)}</span>`).join('');
        track.innerHTML = one + one + one + one;
        track.style.setProperty('--dur', Math.max(30, (metals.length + kurlar.length) * 8) + 's');
      }
      boxes.forEach(b => {
        b.innerHTML = `<div class="mk-head"><b>Günlük LME fiyatları</b><span>LME: ${tarihTR(d.lmeTarih)} · Kur: TCMB ${esc(d.kur && d.kur.tarih || '')}</span></div>
        <div class="mk-grid">${metals.map(k => `<div class="mk ${k === 'bakir' || k === 'aluminyum' ? 'main' : ''}"><small>LME ${ADLAR[k]}</small><b>$${n(d.lme[k].usd)}</b><span>ton başına ${ch(d.lme[k].degisim)}</span></div>`).join('')}
        ${kurlar.map(k => `<div class="mk fx"><small>${k}/TL</small><b>${n(d.kur[k], 4)}</b><span>TCMB satış</span></div>`).join('')}</div>`;
      });
    })();
  }
}

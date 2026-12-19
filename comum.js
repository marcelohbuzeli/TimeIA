// Ícones (desenhados à mão), checkout com UTM, antes e depois do Revelar, barra fixa e animação ao rolar.
const P = {
  check: '<path d="M5 12.5l4.2 4.2L19 7"/>',
  x: '<path d="M6 6l12 12M18 6L6 18"/>',
  seta: '<path d="M5 12h14M13 6l6 6-6 6"/>',
  raio: '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
  escudo: '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
  relogio: '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
  dinheiro: '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/>',
  video: '<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3"/>',
  farol: '<path d="M10 21l1-12h2l1 12z"/><path d="M9 9h6l-1-3h-4z"/><path d="M4 5l4 2M20 5l-4 2M3 10h4M21 10h-4"/>',
  radar: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="M12 12l6-6"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
  social: '<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.6"/><circle cx="16.8" cy="7.2" r=".9" fill="currentColor"/>',
  foto: '<rect x="3" y="5" width="18" height="14" rx="2.5"/><circle cx="9" cy="10" r="1.8"/><path d="M21 16l-5-5-9 8"/>',
  pessoa: '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4.2-7 8-7s7 2.5 8 7"/>',
  grupo: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.8-4 3.4-6 6.5-6s5.7 2 6.5 6"/><circle cx="17" cy="9" r="2.8"/><path d="M16 14.2c2.8.2 4.8 2 5.5 5.3"/>',
  lupa: '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
  musica: '<path d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
  alvo: '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/>',
  doc: '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
  calendario: '<rect x="3" y="5" width="18" height="16" rx="2.5"/><path d="M3 10h18M8 3v4M16 3v4"/>',
  chat: '<path d="M4 5h16v11H9l-5 4z"/>',
  grafico: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
  estrela: '<path d="M12 3l2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
  magica: '<path d="M5 19L17 7M14 4l1 2 2 1-2 1-1 2-1-2-2-1 2-1zM19 12l.7 1.3 1.3.7-1.3.7-.7 1.3-.7-1.3-1.3-.7 1.3-.7z"/>',
  sol: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.4 1.4M17.6 17.6L19 19M5 19l1.4-1.4M17.6 6.4L19 5"/>',
  camadas: '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
  cadeado: '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
  celular: '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
  play: '<path d="M8 5.5v13l11-6.5z"/>',
  onda: '<path d="M3 12h2M7 8v8M11 5v14M15 9v6M19 7v10M21 12h0"/>',
  fogo: '<path d="M12 3c1 4 5 5.5 5 10a5 5 0 0 1-10 0c0-2.5 1.5-4 2.5-5 .3 2 1.3 3 2.5 3-1-3 0-6 0-8z"/>',
};
document.querySelectorAll('i[data-i]').forEach((el) => {
  el.innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${P[el.dataset.i] || ''}</svg>`;
  el.setAttribute('aria-hidden', 'true');
});

// checkout: leva a UTM da visita (anúncio, bio…) para a Kiwify. data-plano="x" vai direto; data-time leva à página do time.
const CHECKOUT = {
  time: 'https://pay.kiwify.com.br/8b31gPf',
  social: 'https://pay.kiwify.com.br/NVuYhNf',
  editor: 'https://pay.kiwify.com.br/Lh1R3L3',
  farol: 'https://pay.kiwify.com.br/0rvFe5O',
  radar: 'https://pay.kiwify.com.br/YmTi56l',
  revelar: 'https://pay.kiwify.com.br/kJ5B3G7',
};
const utm = new URLSearchParams(location.search);
const qs = [...utm].filter(([k]) => /^(utm_|src|sck)/.test(k)).map(([k, v]) => `${encodeURIComponent(k)}=${encodeURIComponent(v)}`).join('&');
const comQs = (url) => url + (qs ? (url.includes('?') ? '&' : '?') + qs : '');
document.querySelectorAll('[data-plano]').forEach((a) => {
  const url = CHECKOUT[a.dataset.plano]; if (!url) return;
  a.href = comQs(url); a.target = '_blank'; a.rel = 'noopener';
});
document.querySelectorAll('a[data-time]').forEach((a) => { a.href = comQs('timeia') + (a.dataset.time || ''); });

// antes e depois (Revelar)
document.querySelectorAll('.ba input').forEach((r) => {
  const ba = r.closest('.ba'); const f = () => ba.style.setProperty('--x', r.value + '%');
  r.addEventListener('input', f); f();
});

// barra fixa no celular depois do topo
const sticky = document.querySelector('.sticky'), hero = document.querySelector('.hero');
if (sticky && hero) addEventListener('scroll', () => sticky.classList.toggle('show', scrollY > hero.offsetHeight * 0.7), { passive: true });

// aparece ao rolar
const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
document.querySelectorAll('.rv').forEach((el) => io.observe(el));

// compra separada (página do time): soma o que foi marcado. Na Kiwify cada produto tem o seu próprio pagamento.
const resumo = document.querySelector('#resumo');
if (resumo) {
  const ops = [...document.querySelectorAll('.op input')], TIME = +resumo.dataset.time;
  const brl = (v) => 'R$ ' + v.toLocaleString('pt-BR');
  const pagar = (o, cls, txt) => `<a class="b ${cls}" href="${comQs(CHECKOUT[o.value])}" target="_blank" rel="noopener">${txt}</a>`;
  const desenhar = () => {
    const s = ops.filter((o) => o.checked), total = s.reduce((t, o) => t + +o.dataset.preco, 0);
    if (!s.length) { resumo.innerHTML = '<h3>Sua escolha</h3><p>Marque um especialista na lista para ver o valor e ir para o pagamento.</p>'; return; }
    const um = s.length === 1, falta = TIME - total;
    const dica = falta <= 0 ? `O time completo, com os cinco, custa ${brl(TIME)}: <b>${brl(-falta)} a menos</b> do que a sua escolha.`
      : falta <= 800 ? `Por mais ${brl(falta)} no ano, você leva os cinco especialistas.` : '';
    resumo.innerHTML = `<h3>${um ? s[0].dataset.nome : s.length + ' especialistas'}</h3><div class="tt">${brl(total)}<small> /ano</small></div>
      <p>${um ? `à vista, ou 12x de R$ ${s[0].dataset.parc} no cartão` : 'Cada um tem o seu pagamento, à vista ou em até 12x. Finalize um de cada vez, com o mesmo e-mail:'}</p>
      <div class="pg">${um ? pagar(s[0], 'lg', 'Comprar ' + s[0].dataset.nome) : s.map((o, i) => pagar(o, 'gh', `${i + 1}. Pagar ${o.dataset.nome} · ${brl(+o.dataset.preco)}`)).join('')}</div>
      ${dica ? `<div class="dica">${dica}<br><a href="${comQs(CHECKOUT.time)}" target="_blank" rel="noopener">Levar o time completo</a></div>` : ''}`;
  };
  ops.forEach((o) => o.addEventListener('change', desenhar)); desenhar();
}
// enquanto a pessoa escolhe separado, a barra fixa do time não cobre a lista
const avulso = document.querySelector('#avulso');
if (avulso && sticky) new IntersectionObserver(([e]) => { sticky.hidden = e.isIntersecting; sticky.style.display = e.isIntersecting ? 'none' : ''; }, { rootMargin: '-15% 0px -25% 0px' }).observe(avulso);

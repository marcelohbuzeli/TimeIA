// Artes do post e do carrossel (1080×1350), desenhadas no aparelho do cliente com as cores, a logo e a foto dele.
const L = 1080, A = 1350, M = 96;
const FONTES = { moderna: ['"Inter Tight"', 600, -0.03, 'Inter'], classica: ['"Playfair Display"', 600, -0.015, 'Inter'], forte: ['"Archivo Black"', 400, -0.02, 'Inter'] };
export const FONTES_CSS = 'https://fonts.googleapis.com/css2?family=Archivo+Black&family=Inter:wght@400;600&family=Inter+Tight:wght@600&family=Playfair+Display:wght@600&display=swap';
const NOMES = { preto: '#141414', branco: '#ffffff', cinza: '#8a8a8a', bege: '#e8dcc8', creme: '#f3ead9', nude: '#e3c9b5', marrom: '#5b3a29', dourado: '#c9a227', amarelo: '#f2c230', laranja: '#ee7b30', vermelho: '#c8323a', vinho: '#6d1f35', bordo: '#6d1f35', rosa: '#e88aa8', pink: '#e8408a', roxo: '#6b3fa0', lilas: '#b9a0dc', azul: '#2b62c4', marinho: '#16294d', turquesa: '#2bb3b0', verde: '#2f7d4f', oliva: '#6b7141', salmao: '#f2997f', coral: '#f2705c', prata: '#bfc3c7' };
// "verde-escuro, #C9A227" → ['#1d4d31', '#C9A227']
export function coresDe(txt) {
  const t = String(txt || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(), out = [];
  for (const m of t.matchAll(/#([0-9a-f]{6}|[0-9a-f]{3})\b|([a-z]+)(?:[ -]+(escuro|claro|escura|clara))?/g)) {
    if (m[1]) out.push('#' + (m[1].length === 3 ? [...m[1]].map((c) => c + c).join('') : m[1]));
    else { const k = NOMES[m[2]] ? m[2] : m[2].replace(/a$/, 'o'); if (NOMES[k]) out.push(m[3] ? misturar(NOMES[k], m[3].startsWith('esc') ? '#000000' : '#ffffff', 0.4) : NOMES[k]); }
  }
  return [...new Set(out)].slice(0, 2);
}
const rgb = (h) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));
const misturar = (a, b, p) => '#' + rgb(a).map((v, i) => Math.round(v + (rgb(b)[i] - v) * p).toString(16).padStart(2, '0')).join('');
const lum = (h) => { const [r, g, b] = rgb(h).map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
const contraste = (a, b) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m); return (x + 0.05) / (y + 0.05); };
const tinta = (f) => contraste(f, '#ffffff') >= contraste(f, '#141414') ? '#ffffff' : '#141414';
// o destaque só vale se der para ler sobre o fundo
const legivel = (c, f, min = 3) => contraste(c, f) >= min ? c : tinta(f);

// texto da arte → lâminas { titulo, apoio }
export function laminas(c) {
  const limpar = (s) => s.replace(/\[[^\]]*\]/g, '').replace(/\*\*/g, '').replace(/^\s*(t[íi]tulo|subt[íi]tulo|texto|capa|headline|apoio|cta)\s*:\s*/gim, '').trim();
  let p = String(c.roteiro || '').split(/^\s*L[âa]mina\s*\d+[^:\n]*:?\s*/gim).map(limpar).filter(Boolean);
  if (!p.length) p = [limpar(c.titulo || '')];
  return p.slice(0, 10).map((x) => {
    const ls = x.split(/\n+/).map((y) => y.trim()).filter(Boolean); let t = ls.shift() || '', r = ls.join('\n');
    if (!r && t.length > 80) { const m = t.match(/^(.{15,90}?[.!?:])\s+(.+)$/s); if (m) { t = m[1]; r = m[2]; } }
    return { titulo: t, apoio: r };
  });
}
function quebrar(x, t, larg) {
  const out = [];
  for (const par of t.split('\n')) { let l = ''; for (const p of par.split(/\s+/)) { const n = l ? l + ' ' + p : p; if (l && x.measureText(n).width > larg) { out.push(l); l = p; } else l = n; } out.push(l); }
  return out;
}
// maior tamanho em que o texto cabe na caixa, sem palavra passando da largura
function caber(x, t, fonte, max, min, larg, alt, ent) {
  for (let s = max; ; s -= 2) {
    x.font = fonte(s); const ls = quebrar(x, t, larg);
    if (s <= min || (ls.length * s * ent <= alt && ls.every((l) => x.measureText(l).width <= larg))) return { s, ls, h: ls.length * s * ent };
  }
}
const escrever = (x, b, px, y, ent) => { b.ls.forEach((l, i) => x.fillText(l, px, y + b.s * 0.82 + i * b.s * ent)); return y + b.h; };
export async function desenhar(cv, lam, i, n, o) {
  const [ft, peso, esp, fb] = FONTES[o.fonte] || FONTES.moderna;
  await Promise.all([document.fonts.load(`${peso} 80px ${ft}`), document.fonts.load(`400 40px ${fb}`), document.fonts.load(`600 40px ${fb}`)]).catch(() => {});
  cv.width = L; cv.height = A; const x = cv.getContext('2d');
  const capa = i === 0, fim = n > 1 && i === n - 1, foto = capa && o.foto;
  const fundo = foto ? '#141414' : capa || fim ? o.cor1 : o.claro ? misturar(o.cor1, '#ffffff', 0.93) : misturar(o.cor1, '#000000', 0.55);
  x.fillStyle = fundo; x.fillRect(0, 0, L, A);
  if (foto) {
    const k = Math.max(L / foto.width, A / foto.height), w = foto.width * k, h = foto.height * k; x.drawImage(foto, (L - w) / 2, (A - h) / 2, w, h);
    const g = x.createLinearGradient(0, A * 0.25, 0, A); g.addColorStop(0, 'rgba(10,10,10,0)'); g.addColorStop(0.55, 'rgba(10,10,10,.72)'); g.addColorStop(1, 'rgba(10,10,10,.9)'); x.fillStyle = g; x.fillRect(0, 0, L, A);
  }
  const cor = foto ? '#ffffff' : tinta(fundo), dest = legivel(o.cor2, fundo), larg = L - 2 * M;
  // logo ou nome da marca, e a posição no carrossel
  if (o.logo) { const k = Math.min(260 / o.logo.width, 84 / o.logo.height); x.drawImage(o.logo, M, 84, o.logo.width * k, o.logo.height * k); }
  else if (o.marca) { x.fillStyle = cor; x.font = `600 34px ${fb}`; x.fillText(o.marca.slice(0, 40), M, 124); }
  x.letterSpacing = '0px';
  if (n > 1) { x.fillStyle = cor; x.globalAlpha = 0.7; x.font = `400 30px ${fb}`; x.textAlign = 'right'; x.fillText(`${i + 1}/${n}`, L - M, 122); x.textAlign = 'left'; x.globalAlpha = 1; }
  // texto: o título usa até 60% da altura livre; o apoio, o resto
  const topo = 240, base = A - 150, util = base - topo, tf = (s) => { x.letterSpacing = `${(s * esp).toFixed(1)}px`; return `${peso} ${s}px ${ft}`; }, af = (s) => { x.letterSpacing = '0px'; return `400 ${s}px ${fb}`; };
  const t = caber(x, lam.titulo, tf, capa ? 132 : 92, 40, larg, lam.apoio ? util * 0.6 : util, 1.08);
  const p = lam.apoio ? caber(x, lam.apoio, af, 46, 24, larg, util - t.h - 48, 1.42) : { h: 0 };
  const total = t.h + (p.h ? 48 + p.h : 0);
  let y = capa ? base - total : fim ? topo + (util - total) / 2 : topo + Math.min(80, Math.max(0, (util - total) / 3));
  if (!capa && !fim) { x.fillStyle = dest; x.fillRect(M, y - 44, 72, 8); }
  x.fillStyle = cor; x.font = tf(t.s); y = escrever(x, t, M, y, 1.08);
  if (p.h) { x.globalAlpha = 0.88; x.font = af(p.s); escrever(x, p, M, y + 48, 1.42); x.globalAlpha = 1; }
  x.letterSpacing = '0px'; x.font = `400 30px ${fb}`; x.fillStyle = cor; x.globalAlpha = 0.75;
  if (o.arroba) x.fillText(o.arroba, M, A - 74);
  x.globalAlpha = 1; if (n > 1 && !fim) { x.strokeStyle = dest; x.lineWidth = 5; x.lineCap = 'round'; x.beginPath(); x.moveTo(L - M - 70, A - 84); x.lineTo(L - M, A - 84); x.moveTo(L - M - 20, A - 104); x.lineTo(L - M, A - 84); x.lineTo(L - M - 20, A - 64); x.stroke(); }
}
export const imagem = (f) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('Não consegui abrir esta imagem. Use JPG ou PNG.')); i.src = URL.createObjectURL(f); });

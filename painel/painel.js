// Painel do cliente. Tudo o que muda dados passa pela função "painel" do Supabase.
import { iniciar, sair, sbReq, sessao } from './login.js?v=1';
import { SECOES } from './perguntas.js?v=1';
import { LOGO } from './logos.js?v=1';
import { FONTES_CSS, coresDe, laminas, desenhar as desenharArte, imagem } from './arte.js?v=1';
const EDITOR = 'https://marcelohbuzeli.github.io/Editor/', REVELAR = 'https://marcelohbuzeli.github.io/Revelar/';
const CREDITOS = 'https://pay.kiwify.com.br/mJuCppG';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const e = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const link = (u, t, c = 'lig') => /^https:\/\//.test(u || '') ? `<a class="${c}" href="${e(u)}" target="_blank" rel="noopener">${t}</a>` : '';
const S = { aba: 'inicio', ps: [], creditos: 0, br: null, campos: {}, conteudos: [], estudos: [], passo: 0, qt: {}, mes: '' };
const tem = (p) => S.ps.includes(p), briefa = () => ['social', 'farol', 'radar'].some(tem);
const FORM = ['Reels', 'Carrossel', 'Post estático', 'Story'];
const diaBR = (d) => d ? d.split('-').reverse().slice(0, 2).join('/') : 'sem data';
const mesBR = (m) => new Date(m + '-15T12:00:00').toLocaleDateString('pt-BR', { month: 'long', year: 'numeric' });

let tt; function toast(m) { $('#toast')?.remove(); const d = document.createElement('div'); d.id = 'toast'; d.setAttribute('role', 'status'); d.textContent = m; (document.querySelector('dialog[open]') || document.body).append(d); clearTimeout(tt); tt = setTimeout(() => d.remove(), 4500); }
async function api(acao, dados = {}) {
  const r = await sbReq('/functions/v1/painel', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ acao, ...dados }) });
  return r.json();
}
const ler = async (q) => (await sbReq('/rest/v1/' + q)).json();
const relatar = (m) => api('erro', { motivo: String(m).slice(0, 300), pagina: S.aba }).catch(() => {});
addEventListener('error', (x) => relatar(x.message)); addEventListener('unhandledrejection', (x) => relatar(x.reason?.message || x.reason));
async function espera(bt, fn) {
  const t = bt.textContent; bt.disabled = true; bt.textContent = 'Aguarde…';
  try { return await fn(); } catch (x) { toast(x.message); } finally { if (bt.isConnected) { bt.disabled = false; bt.textContent = t; } }
}
function janela(html) {
  const d = document.createElement('dialog'); d.innerHTML = html; document.body.append(d); d.addEventListener('close', () => d.remove());
  d.addEventListener('click', (x) => { if (x.target === d || x.target.closest('[data-f]')) d.close(); }); d.showModal(); return d;
}
const copiar = async (t) => { try { await navigator.clipboard.writeText(t); toast('Copiado.'); } catch { toast('Não consegui copiar. Selecione o texto e copie.'); } };

async function carregar() {
  const [st, b, c, es] = await Promise.all([api('estado'), ler('briefings?select=campos,enviado_em'), tem('social') ? ler('conteudos?select=*&order=data.asc.nullslast,criado_em.asc') : [], ler('estudos?select=id,tipo,periodo,status,resultado,criado_em&order=criado_em.desc')]);
  Object.assign(S, { ps: st.produtos, creditos: st.creditos, nome: st.perfil?.nome, mesAtual: st.mes, semana: st.semana, br: b[0] || null, conteudos: c, estudos: es });
  S.campos = { ...(b[0]?.campos || {}) }; S.mes ||= st.mes;
}
const abas = () => [['inicio', 'Início'], briefa() && ['briefing', 'Briefing'], tem('social') && ['social', 'Conteúdos'], tem('farol') && ['farol', 'Farol'], tem('radar') && ['radar', 'Radar']].filter(Boolean);
function desenhar() {
  const a = $('#app'); a.hidden = false;
  a.innerHTML = `<header class="top"><div><span class="marca">${LOGO.time}Meu painel</span><button class="saldo" id="saldo">${S.creditos} crédito${S.creditos === 1 ? '' : 's'}<span> de IA</span></button><button class="lig" id="sair">Sair</button></div>
    <nav aria-label="Seções">${abas().map(([k, n]) => `<button data-a="${k}" class="${S.aba === k ? 'on' : ''}" ${S.aba === k ? 'aria-current="page"' : ''}>${n}</button>`).join('')}</nav></header><main></main><button class="b s sup" id="sup">Suporte</button>`;
  $$('[data-a]').forEach((b) => b.onclick = () => ir(b.dataset.a)); $('#sair').onclick = sair; $('#sup').onclick = suporte; $('#saldo').onclick = creditos;
  TELAS[S.aba]($('main'));
}
async function ir(a) { if (S.aba === 'briefing' && a !== 'briefing') await salvarBr().catch((x) => toast(x.message)); S.aba = a; desenhar(); scrollTo(0, 0); }
const cab = (t, s) => `<div class="cab"><h1>${t}</h1><p class="mut">${s}</p></div>`;
const faltaBr = () => S.br?.enviado_em ? '' : `<div class="card aviso pilha"><h2>Comece pelo briefing</h2><p class="mut">O time trabalha com base nas suas respostas. Leva uns 15 minutos e dá para salvar e continuar depois.</p><div><button class="b" data-ir="briefing">Preencher o briefing</button></div></div>`;
const ligarIr = (m) => $$('[data-ir]', m).forEach((b) => b.onclick = () => ir(b.dataset.ir));
const FASE = { na_fila: 'Na fila', pesquisando: 'Pesquisando', montando: 'Montando', pronto: 'Pronto', erro: 'Em verificação' };

const TELAS = {
  inicio(m) {
    const T = [['social', 'Social Media', () => `${S.conteudos.filter((c) => c.mes === S.mesAtual).length} conteúdos neste mês`, 'social'],
      ['farol', 'Farol', () => fase('farol'), 'farol'], ['radar', 'Radar', () => fase('radar'), 'radar'],
      ['editor', 'Meu Editor', () => 'Editor de vídeo com IA', EDITOR], ['revelar', 'Revelar', () => 'Editor de fotos', REVELAR]].filter(([p]) => tem(p));
    const fase = (t) => { const x = S.estudos.find((y) => y.tipo === t); return x ? (x.status === 'pronto' ? 'Novo resultado pronto' : FASE[x.status]) : S.br?.enviado_em ? 'Chega em breve' : 'Esperando o briefing'; };
    m.innerHTML = cab(S.nome ? `Olá, ${e(S.nome.split(' ')[0])}` : 'Olá', 'Escolha com quem do time você quer falar.') + `<div class="pilha">${briefa() ? faltaBr() : ''}<div class="grade">${T.map(([p, n, s, d]) => { const i = `${LOGO[p]}<h3>${n}</h3><span class="mut peq">${s()}</span>`;
      return d.startsWith('http') ? `<a class="card tile" style="--m:var(--c-${p})" href="${d}" target="_blank" rel="noopener">${i}</a>` : `<button class="card tile" style="--m:var(--c-${p})" data-ir="${d}">${i}</button>`; }).join('')}</div>
      ${tem('editor') || tem('revelar') ? '<p class="mut peq">Os aplicativos abrem em outra aba. Entre com o mesmo e-mail e a mesma senha.</p>' : ''}</div>`;
    ligarIr(m);
  },
  briefing(m) {
    const s = SECOES[S.passo], fim = S.passo === SECOES.length - 1;
    m.innerHTML = cab('Briefing', S.br?.enviado_em ? 'Enviado. Você pode atualizar quando quiser: os próximos conteúdos usam as respostas novas.' : 'Responda do seu jeito. Só as perguntas com * são obrigatórias.') +
      `<div class="passos">${SECOES.map((x, i) => `<button data-p="${i}" class="${i === S.passo ? 'on' : ''}" ${i === S.passo ? 'aria-current="step"' : ''}>${x.titulo}</button>`).join('')}</div>
      <form class="card" style="margin-top:14px"><h2>${s.titulo}</h2>${s.campos.map((f) => `<label class="q"><b>${f.l}${f.obr ? ' *' : ''}</b>${f.dica ? `<small>${f.dica}</small>` : ''}${f.rows === 1 ? `<input data-k="${f.k}" maxlength="3000" value="${e(S.campos[f.k])}">` : `<textarea data-k="${f.k}" maxlength="3000" rows="${f.rows || 3}">${e(S.campos[f.k])}</textarea>`}</label>`).join('')}
      <div class="acoes" style="margin-top:26px">${S.passo ? '<button type="button" class="b g" id="ant">Voltar</button>' : ''}<button class="b" id="prox">${fim ? (S.br?.enviado_em ? 'Salvar mudanças' : 'Enviar briefing') : 'Salvar e continuar'}</button></div></form>`;
    $$('[data-k]', m).forEach((i) => i.oninput = () => { S.campos[i.dataset.k] = i.value; S.sujo = true; });
    const passo = (n) => { S.passo = n; desenhar(); scrollTo(0, 0); };
    $$('[data-p]', m).forEach((b) => b.onclick = () => espera(b, async () => { await salvarBr(); passo(+b.dataset.p); }));
    if ($('#ant', m)) $('#ant', m).onclick = () => passo(S.passo - 1);
    $('form', m).onsubmit = (ev) => { ev.preventDefault(); espera($('#prox', m), async () => {
      if (!fim) { await salvarBr(); return passo(S.passo + 1); }
      const falta = SECOES.findIndex((x) => x.campos.some((f) => f.obr && !(S.campos[f.k] || '').trim()));
      if (falta >= 0) { toast('Falta responder: ' + SECOES[falta].campos.filter((f) => f.obr && !(S.campos[f.k] || '').trim()).map((f) => f.l).join(', ')); return passo(falta); }
      await api('briefing', { campos: S.campos, enviar: true }); S.sujo = false; await carregar(); S.passo = 0; S.aba = 'inicio'; desenhar(); scrollTo(0, 0); toast('Briefing enviado. O time já começou a trabalhar.');
    }); };
  },
  social(m) {
    const ms = [...new Set([S.mesAtual, proxMes(S.mesAtual), ...S.conteudos.map((c) => c.mes)])].sort(), L = S.conteudos.filter((c) => c.mes === S.mes), n = () => FORM.reduce((a, f) => a + (S.qt[f] || 0), 0);
    m.innerHTML = cab('Conteúdos', 'Escolha o que você quer no mês. Cada conteúdo criado ou refeito usa 1 crédito.') + `<div class="pilha">${faltaBr() || `<section class="card"><h2>Criar conteúdos</h2>
      <label class="q" style="max-width:280px"><b>Mês</b><select id="mes">${ms.map((x) => `<option value="${x}" ${x === S.mes ? 'selected' : ''}>${mesBR(x)}</option>`).join('')}</select></label>
      <div class="qt">${FORM.map((f) => `<div>${f}<span><button type="button" data-m="${f}" data-d="-1" aria-label="Menos ${f}">−</button><output>${S.qt[f] || 0}</output><button type="button" data-m="${f}" data-d="1" aria-label="Mais ${f}">+</button></span></div>`).join('')}</div>
      <label class="q" style="margin-top:0"><b>Algo especial neste mês?</b><textarea id="obs" rows="2" maxlength="1500" placeholder="Ex.: lançamento do dia 10, promoção de Natal">${e(S.obs)}</textarea></label>
      <div class="acoes" style="margin-top:18px"><button class="b" id="criar"></button><button class="lig" id="mais">Comprar créditos</button></div><p class="msg mut" id="prog" role="status" style="margin-top:10px"></p></section>`}
      <h2>${mesBR(S.mes)}</h2>${L.length ? `<div class="grade">${L.map((c) => `<button class="card tile cont" data-c="${c.id}"><span class="acoes"><span class="tag">${e(c.formato)}</span><span class="mut peq">${diaBR(c.data)}</span>${c.status !== 'novo' ? `<span class="tag ok">${c.status === 'aprovado' ? 'Aprovado' : 'Postado'}</span>` : ''}</span><h3>${e(c.titulo)}</h3><span class="mut peq">${e(c.gancho)}</span></button>`).join('')}</div>` : '<p class="mut">Nenhum conteúdo neste mês ainda.</p>'}</div>`;
    ligarIr(m); $$('[data-c]', m).forEach((b) => b.onclick = () => abrir(b.dataset.c));
    const bt = $('#criar', m); if (!bt) return;
    const atual = () => { const k = n(); bt.disabled = !k || k > S.creditos; bt.textContent = !k ? 'Escolha a quantidade' : k > S.creditos ? `Você tem ${S.creditos} crédito${S.creditos === 1 ? '' : 's'}` : `Criar ${k} conteúdo${k > 1 ? 's' : ''} · ${k} crédito${k > 1 ? 's' : ''}`; };
    atual(); $('#mais', m).onclick = creditos; $('#mes', m).onchange = (x) => { S.mes = x.target.value; desenhar(); }; $('#obs', m).oninput = (x) => S.obs = x.target.value;
    $$('[data-m]', m).forEach((b) => b.onclick = () => { const f = b.dataset.m; S.qt[f] = Math.min(20, Math.max(0, (S.qt[f] || 0) + +b.dataset.d)); b.parentElement.querySelector('output').textContent = S.qt[f]; atual(); });
    bt.onclick = () => criar(m);
  },
  farol(m) { estudos(m, 'farol', 'Farol', 'Todo mês, os anúncios que estão há mais tempo no ar no seu nicho e roteiros para a sua marca.', verFarol); },
  radar(m) { estudos(m, 'radar', 'Radar', 'Toda semana, os áudios e as trends que combinam com a sua marca.', verRadar); },
};
const proxMes = (m) => { const [a, b] = m.split('-').map(Number); return b === 12 ? `${a + 1}-01` : `${a}-${String(b + 1).padStart(2, '0')}`; };
async function salvarBr() { if (!S.sujo) return; await api('briefing', { campos: S.campos }); S.sujo = false; S.br = { ...(S.br || {}), campos: { ...S.campos } }; }
// espalha as datas do lote pelos dias que faltam no mês
function datas(mes, n) {
  const hj = new Date(), [a, b] = mes.split('-').map(Number), ult = new Date(a, b, 0).getDate(), ini = mes === S.mesAtual ? Math.min(hj.getDate() + 1, ult) : 1;
  return Array.from({ length: n }, (_, i) => `${mes}-${String(Math.min(ult, ini + Math.floor(i * (ult - ini + 1) / n))).padStart(2, '0')}`);
}
async function criar(m) {
  const fila = []; let sobrou = true; const q = { ...S.qt };   // intercala os formatos para o mês ficar variado
  while (sobrou) { sobrou = false; for (const f of FORM) if (q[f] > 0) { fila.push(f); q[f]--; sobrou = true; } }
  const ds = datas(S.mes, fila.length), lote = crypto.randomUUID(), mes = S.mes; let feitos = 0;
  $$('button,select,textarea', m).forEach((x) => x.disabled = true);
  try {
    for (let i = 0; i < fila.length; i += 3) {
      const p = fila.slice(i, i + 3); $('#prog', m).textContent = `Criando ${i + 1} a ${i + p.length} de ${fila.length}. Leva cerca de 1 minuto por parte. Deixe esta página aberta.`;
      const r = await api('criar', { formatos: p.reduce((o, f) => (o[f] = (o[f] || 0) + 1, o), {}), mes, obs: S.obs || '', datas: ds.slice(i, i + 3), lote });
      S.conteudos.push(...r.conteudos); S.creditos = r.creditos; feitos += r.conteudos.length;
    }
    S.qt = {}; toast('Conteúdos prontos. Eles estão logo abaixo.');
  } catch (x) { S.qt = {}; toast(feitos ? `${feitos} prontos. O restante parou: ${x.message}` : x.message); }
  S.conteudos.sort((a, b) => (a.data || '9').localeCompare(b.data || '9')); if (S.aba === 'social') desenhar();
}
function abrir(id) {
  const c = S.conteudos.find((x) => x.id === id), cp = {}; let n = 0;
  const bl = (t, v) => { if (!v) return ''; cp[++n] = v; return `<div class="bloco"><h3>${t}<button class="lig" data-cp="${n}">Copiar</button></h3><p class="pre">${e(v)}</p></div>`; };
  const leg = [c.legenda, (c.hashtags || []).map((h) => h.startsWith('#') ? h : '#' + h).join(' ')].filter(Boolean).join('\n\n');
  const d = janela(`<div class="pilha"><div class="acoes"><span class="tag">${e(c.formato)}</span><input type="date" value="${c.data || ''}" style="width:auto;min-height:40px;padding:6px 12px" aria-label="Data"><button class="lig" data-f style="margin-left:auto">Fechar</button></div><h2>${e(c.titulo)}</h2></div>
    ${bl('Gancho', c.gancho)}${bl(/Carrossel|Post/.test(c.formato) ? 'Texto da arte' : 'Roteiro', c.roteiro)}${bl('Legenda', leg)}${bl('Como fazer', c.orientacoes)}
    <div class="bloco"><label class="q" style="margin:0 0 12px"><b>Quer mudar algo?</b><textarea rows="2" maxlength="1500" placeholder="Ex.: mais curto, sem falar de preço"></textarea></label><div class="acoes">${/Carrossel|Post/.test(c.formato) ? '<button class="b s" id="arte">Fazer a arte</button>' : ''}<button class="b g s" id="ref">Refazer · 1 crédito</button><button class="b g s" id="st">${c.status === 'novo' ? 'Aprovar' : c.status === 'aprovado' ? 'Marcar como postado' : 'Voltar para aprovado'}</button></div></div>`);
  if ($('#arte', d)) $('#arte', d).onclick = () => { d.close(); arte(c); };
  $$('[data-cp]', d).forEach((b) => b.onclick = () => copiar(cp[b.dataset.cp]));
  const patch = async (v) => { await sbReq('/rest/v1/conteudos?id=eq.' + id, { method: 'PATCH', headers: { 'Content-Type': 'application/json', Prefer: 'return=minimal' }, body: JSON.stringify(v) }); Object.assign(c, v); desenhar(); };
  $('input[type=date]', d).onchange = (x) => patch({ data: x.target.value || null }).then(() => toast('Data salva.'), (x) => toast(x.message));
  $('#st', d).onclick = (x) => espera(x.target, async () => { await patch({ status: { novo: 'aprovado', aprovado: 'postado', postado: 'aprovado' }[c.status] }); d.close(); });
  $('#ref', d).onclick = (x) => espera(x.target, async () => { const r = await api('refazer', { id, obs: $('textarea', d).value }); Object.assign(c, r.conteudo); S.creditos = r.creditos; desenhar(); d.close(); abrir(id); });
}
// Arte: o cliente confere o texto, escolhe cores, letra, logo e foto, e baixa as imagens prontas
async function arte(c) {
  if (!$('#f-arte')) { const l = document.createElement('link'); l.id = 'f-arte'; l.rel = 'stylesheet'; l.href = FONTES_CSS; document.head.append(l); await new Promise((r) => { l.onload = l.onerror = r; setTimeout(r, 4000); }); }
  let g = {}; try { g = JSON.parse(localStorage.getItem('painel-arte') || '{}'); } catch { /* sem preferências */ }
  const cb = coresDe(S.campos.cores), ig = (S.campos.instagram || '').match(/[\w.]{2,30}(?=\/?$)/)?.[0];
  const o = { cor1: cb[0] || '#1f2a44', cor2: cb[1] || '#f2c266', fonte: 'moderna', claro: true, ...g, marca: S.campos.marca || '', arroba: ig ? '@' + ig : '', logo: S.logo || null, foto: null }, L = laminas(c); let i = 0;
  const d = janela(`<div class="pilha"><div class="acoes"><h2>Arte</h2><button class="lig" data-f style="margin-left:auto">Fechar</button></div>
    <div class="arte"><div><canvas aria-label="Prévia da arte"></canvas>${L.length > 1 ? '<div class="acoes" style="justify-content:center;margin-top:10px"><button class="b g s" id="a1" aria-label="Lâmina anterior">←</button><span id="pos"></span><button class="b g s" id="a2" aria-label="Próxima lâmina">→</button></div>' : ''}</div>
    <div class="pilha"><label class="q" style="margin:0"><b>Título</b><textarea id="ti" rows="3" maxlength="200"></textarea></label><label class="q" style="margin:0"><b>Texto</b><textarea id="ap" rows="4" maxlength="500"></textarea></label>
      <div class="dois"><label class="q" style="margin:0"><b>Cor principal</b><input type="color" id="c1" value="${o.cor1}"></label><label class="q" style="margin:0"><b>Cor de destaque</b><input type="color" id="c2" value="${o.cor2}"></label></div>
      <div class="dois"><label class="q" style="margin:0"><b>Letra</b><select id="fo"><option value="moderna">Moderna</option><option value="classica">Clássica</option><option value="forte">Forte</option></select></label><label class="q" style="margin:0"><b>Fundo do meio</b><select id="cl"><option value="1">Claro</option><option value="">Escuro</option></select></label></div>
      <label class="q" style="margin:0"><b>Logo</b><input type="file" id="lo" accept="image/png,image/jpeg,image/webp,image/svg+xml"></label><label class="q" style="margin:0"><b>Foto da capa</b><input type="file" id="fto" accept="image/png,image/jpeg,image/webp"></label>
      <button class="b" id="bx">${L.length > 1 ? `Baixar as ${L.length} imagens` : 'Baixar a imagem'}</button></div></div></div>`);
  d.classList.add('larga'); const cv = $('canvas', d); $('#fo', d).value = o.fonte; $('#cl', d).value = o.claro ? '1' : '';
  const ver = () => desenharArte(cv, L[i], i, L.length, o);
  const campos = () => { $('#ti', d).value = L[i].titulo; $('#ap', d).value = L[i].apoio; if ($('#pos', d)) $('#pos', d).textContent = `${i + 1} de ${L.length}`; ver(); };
  const muda = () => { Object.assign(o, { cor1: $('#c1', d).value, cor2: $('#c2', d).value, fonte: $('#fo', d).value, claro: !!$('#cl', d).value }); try { localStorage.setItem('painel-arte', JSON.stringify({ cor1: o.cor1, cor2: o.cor2, fonte: o.fonte, claro: o.claro })); } catch { /* sem espaço */ } ver(); };
  ['c1', 'c2', 'fo', 'cl'].forEach((k) => $('#' + k, d).oninput = muda);
  $('#ti', d).oninput = (x) => { L[i].titulo = x.target.value; ver(); }; $('#ap', d).oninput = (x) => { L[i].apoio = x.target.value; ver(); };
  if ($('#a1', d)) { $('#a1', d).onclick = () => { i = (i + L.length - 1) % L.length; campos(); }; $('#a2', d).onclick = () => { i = (i + 1) % L.length; campos(); }; }
  for (const [k, n] of [['lo', 'logo'], ['fto', 'foto']]) $('#' + k, d).onchange = async (x) => { const f = x.target.files[0]; try { o[n] = f ? await imagem(f) : null; if (n === 'logo') S.logo = o.logo; if (n === 'foto') { i = 0; campos(); } else ver(); } catch (er) { toast(er.message); } };
  $('#bx', d).onclick = (x) => espera(x.target, async () => {
    const t = document.createElement('canvas'), fs = [], base = (c.titulo || 'arte').normalize('NFD').replace(/[^\w ]/g, '').trim().replace(/ +/g, '-').toLowerCase().slice(0, 40) || 'arte';
    for (let k = 0; k < L.length; k++) { await desenharArte(t, L[k], k, L.length, o); fs.push(new File([await new Promise((r) => t.toBlob(r, 'image/png'))], `${base}-${k + 1}.png`, { type: 'image/png' })); }
    if (matchMedia('(hover: none) and (pointer: coarse)').matches && navigator.canShare?.({ files: fs })) { try { await navigator.share({ files: fs }); return; } catch (er) { if (er.name === 'AbortError') return; } }   // no celular vai direto para a galeria
    for (const f of fs) { const a = document.createElement('a'); a.href = URL.createObjectURL(f); a.download = f.name; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 9000); await new Promise((r) => setTimeout(r, 350)); }
    toast('Arte baixada.');
  });
  campos();
}
function estudos(m, tipo, t, s, ver) {
  const L = S.estudos.filter((x) => x.tipo === tipo), pr = L.filter((x) => x.status === 'pronto'), anda = L.find((x) => x.status !== 'pronto');
  const nome = (x) => tipo === 'farol' ? mesBR(x.periodo) : 'Semana de ' + diaBR(x.resultado?.dia);
  const at = pr.find((x) => x.id === S[tipo + 'Id']) || pr[0];
  m.innerHTML = cab(t, s) + `<div class="pilha">${faltaBr()}${anda ? `<div class="card"><span class="tag">${FASE[anda.status]}</span><p class="mut" style="margin-top:10px">${anda.status === 'erro' ? 'Tivemos um problema neste estudo e a nossa equipe já foi avisada.' : tipo === 'farol' ? 'A pesquisa do mês está em andamento. Pode levar até 2 dias e aparece aqui.' : 'O radar da semana está sendo montado e aparece aqui.'}</p></div>` : !at && S.br?.enviado_em ? `<div class="card"><p class="mut">${tipo === 'farol' ? 'O primeiro estudo entra na fila em instantes.' : 'O seu primeiro radar chega na próxima busca.'}</p></div>` : ''}
    ${pr.length > 1 ? `<label class="q" style="max-width:300px;margin:0"><b>Ver</b><select id="per">${pr.map((x) => `<option value="${x.id}" ${x === at ? 'selected' : ''}>${nome(x)}</option>`).join('')}</select></label>` : at ? `<p class="mut">${nome(at)}</p>` : ''}${at ? ver(at.resultado) : ''}</div>`;
  ligarIr(m); if ($('#per', m)) $('#per', m).onchange = (x) => { S[tipo + 'Id'] = x.target.value; desenhar(); };
}
const li = (a) => a?.length ? `<ul>${a.map((x) => `<li>${e(x)}</li>`).join('')}</ul>` : '';
const verFarol = (r) => `<div class="card"><h2>Resumo</h2><p class="pre" style="margin-top:8px">${e(r.resumo)}</p><p class="mut peq" style="margin-top:10px">${r.lidos} anúncios lidos</p></div>
  <h2>Referências</h2><div class="grade">${r.referencias.map((a) => `<div class="card tile"><h3>${e(a.pagina)}</h3><span class="mut peq">No ar há ${a.dias} dias · ${e(a.formato)}${a.copias > 1 ? ` · ${a.copias} cópias` : ''}</span><p class="peq">${e(a.gancho || a.texto.slice(0, 160))}</p><p class="mut peq">${e(a.por_que)}</p>${link(a.link, 'Ver o anúncio')}</div>`).join('')}</div>
  ${r.padroes.length ? `<h2>O que se repete</h2><div class="grade">${r.padroes.map((p) => `<div class="card tile"><span class="tag" style="justify-self:start">${e(p.quantos)}</span><h3>${e(p.padrao)}</h3><p class="mut peq">${e(p.explicacao)}</p></div>`).join('')}</div>` : ''}
  <h2>Roteiros para a sua marca</h2>${r.roteiros.map((x) => `<div class="card"><h3>${e(x.titulo)}</h3><div class="bloco" style="margin-top:14px"><h3>Ganchos para testar</h3>${li(x.ganchos)}</div><div class="bloco"><h3>Cenas</h3><ol>${x.cenas.map((c) => `<li><b>${e(c.tempo)}</b> ${e(c.imagem)}${c.fala ? `<br>Fala: “${e(c.fala)}”` : ''}${c.texto_tela ? `<br>Na tela: ${e(c.texto_tela)}` : ''}</li>`).join('')}</ol></div><div class="bloco"><p>Oferta: ${e(x.oferta)}</p><p>Chamada: ${e(x.cta)}</p><p class="mut">${e(x.gravacao)}</p>${link(x.referencia, 'Ver a referência')}</div></div>`).join('')}
  <div class="card"><h2>Plano de teste</h2>${li([r.plano.primeiros, r.plano.verba, r.plano.desligar, r.plano.escalar].filter(Boolean))}</div>`;
const exs = (a) => (a || []).map((u, i) => link(u, `Exemplo ${i + 1}`)).join(' ');
const verRadar = (r) => `<div class="card"><h2>Resumo da semana</h2><p class="pre" style="margin-top:8px">${e(r.resumo)}</p></div>
  ${r.trend ? `<div class="card pilha"><div><span class="tag">Trend para você</span><h2 style="margin-top:10px">${e(r.trend.titulo)}</h2><p class="mut">${e(r.trend.descricao)}</p></div><p><b>A sua versão:</b> ${e(r.trend.ideia)}</p><div><b>Passo a passo</b><ol>${r.trend.passos.map((x) => `<li>${e(x)}</li>`).join('')}</ol></div><p><b>Texto na tela:</b> ${e(r.trend.texto_tela)}</p><p class="pre"><b>Legenda:</b> ${e(r.trend.legenda)}</p><div class="acoes">${exs(r.trend.exemplos)}</div></div>` : ''}
  <h2>Áudios em alta</h2><div class="grade">${r.audios.map((a) => `<div class="card tile"><span class="mut peq">${a.rede === 'tiktok' ? 'TikTok' : 'Instagram'}${a.usos ? ` · ${a.usos.toLocaleString('pt-BR')} vídeos` : ''}${a.cresc_pct > 0 ? ` · +${a.cresc_pct}%` : ''}</span><h3>${e(a.nome)}</h3><p class="peq">${e(a.motivo)}</p><p class="mut peq">${e(a.como_usar)}</p>${link(a.link, 'Abrir o áudio')}</div>`).join('')}</div>
  ${r.outras?.length ? `<h2>Outras ideias</h2><div class="grade">${r.outras.map((o) => `<div class="card tile"><h3>${e(o.titulo)}</h3><p class="peq">${e(o.ideia)}</p><div class="acoes">${exs(o.exemplos)}</div></div>`).join('')}</div>` : ''}`;
function creditos() {
  janela(`<div class="pilha"><h2>Você tem ${S.creditos} crédito${S.creditos === 1 ? '' : 's'}</h2><p class="mut">Criar ou refazer um conteúdo usa 1 crédito. Editar um vídeo de até 1 minuto com IA usa cerca de 1. Os créditos do plano renovam todo mês. Os comprados não vencem.</p><p class="mut">Compre com o mesmo e-mail desta conta.</p><div class="acoes"><a class="b" href="${CREDITOS}" target="_blank" rel="noopener">Comprar 100 créditos</a><button class="b g" data-f>Fechar</button></div></div>`);
}
async function suporte() {
  const d = janela(`<form class="pilha"><h2>Suporte</h2><p class="mut">Conte o que aconteceu. A resposta aparece aqui na hora e, se precisar, a nossa equipe fala com você.</p>
    <label class="q" style="margin:0"><b>Nome</b><input id="n" maxlength="80" autocomplete="name" value="${e(S.nome)}" required></label><label class="q" style="margin:0"><b>WhatsApp com DDD</b><input id="t" type="tel" autocomplete="tel" maxlength="20" required></label>
    <label class="q" style="margin:0"><b>Como podemos ajudar?</b><textarea id="x" rows="4" minlength="5" maxlength="2000" required></textarea></label><div class="acoes"><button class="b">Enviar</button><button type="button" class="b g" data-f>Fechar</button></div><div id="antes"></div></form>`);
  ler('chamados?select=mensagem,resposta,criado_em&order=criado_em.desc&limit=3').then((L) => { if (L.length) $('#antes', d).innerHTML = `<div class="bloco"><h3>Mensagens anteriores</h3>${L.map((c) => `<p class="peq" style="margin-top:10px"><b>${e(c.mensagem.slice(0, 200))}</b><br><span class="mut pre">${e(c.resposta || 'Em análise')}</span></p>`).join('')}</div>`; }).catch(() => {});
  $('form', d).onsubmit = (ev) => { ev.preventDefault(); espera($('form .b', d), async () => {
    const r = await api('suporte', { nome: $('#n', d).value, telefone: $('#t', d).value, mensagem: $('#x', d).value, pagina: S.aba });
    d.innerHTML = `<div class="pilha"><h2>${r.chamado.status === 'com_marcelo' ? 'Mensagem recebida' : 'Resposta'}</h2><p class="pre">${e(r.chamado.resposta)}</p><div><button class="b" data-f>Fechar</button></div></div>`;
  }); };
}
addEventListener('beforeunload', (x) => { if (S.sujo) { x.preventDefault(); x.returnValue = ''; } });

S.ps = await iniciar({ nome: 'Meu painel', logo: LOGO.time });
async function abrirPainel() {
  try { await carregar(); desenhar(); }
  catch (x) { $('#app').hidden = false; $('#app').innerHTML = `<main class="pilha"><h1>Não conseguimos abrir o painel</h1><p class="mut">${e(x.message)}</p><div class="acoes"><button class="b" id="r">Tentar de novo</button><button class="b g" id="s">Sair</button></div></main>`; $('#r').onclick = abrirPainel; $('#s').onclick = sair; relatar(x.message); }
}
abrirPainel();
// enquanto há estudo em andamento, confere de tempos em tempos (sem atrapalhar quem está escrevendo)
setInterval(async () => {
  if (document.hidden || !['inicio', 'farol', 'radar'].includes(S.aba) || document.querySelector('dialog[open]') || !S.br?.enviado_em || !(await sessao())) return;
  const a = JSON.stringify(S.estudos.map((x) => [x.id, x.status])); S.estudos = await ler('estudos?select=id,tipo,periodo,status,resultado,criado_em&order=criado_em.desc').catch(() => S.estudos);
  if (a !== JSON.stringify(S.estudos.map((x) => [x.id, x.status]))) desenhar();
}, 60000);

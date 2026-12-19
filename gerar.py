# Gera as páginas do Time de Marketing IA em ~/TimeIA (index + 4 páginas individuais).
import os
OUT = os.path.expanduser('~/TimeIA')
V = '7'

# Endereço do site (troque aqui quando o domínio próprio estiver ligado).
BASE = 'https://marcelohbuzeli.com.br/'
PAGINA = dict(time='timeia', social='social-media', farol='farol', radar='radar', revelar='revelar')
GRANDES = ('farol', 'social', 'radar', 'revelar', 'editor')

def U(k, w=1600):
    # Fotos tratadas e hospedadas no próprio site (geradas por fotos.py).
    t = 's' if w <= 400 else ('l' if w > 1300 and k in GRANDES else 'm')
    return f'img/{k}-{t}.webp'

FOTO = {k: k for k in ('farol','farol2','social','social2','radar','radar2','revelar','revelar2','revelar_ba','editor','editor_tela')}

LOGO = dict(
    time='<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="3" y="3" width="11" height="11" rx="3.5" style="fill:var(--c-social)"/><rect x="18" y="3" width="11" height="11" rx="5.5" style="fill:var(--c-editor)"/><rect x="3" y="18" width="11" height="11" rx="5.5" style="fill:var(--c-farol)"/><rect x="18" y="18" width="11" height="11" rx="3.5" style="fill:var(--c-radar)"/><circle cx="16" cy="16" r="4.2" style="fill:var(--c-revelar);stroke:var(--bg)" stroke-width="2.4"/></svg>',
    social='<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3.5C9.1 3.5 3.5 8.6 3.5 15c0 3.1 1.3 5.9 3.6 8L6 28.5l6-2.7c1.2.4 2.6.6 4 .6 6.9 0 12.5-5.1 12.5-11.4S22.9 3.5 16 3.5z"/><path style="fill:var(--bg)" d="M16 20.6s-5.2-3-5.2-6.5c0-1.8 1.3-3.1 2.9-3.1 1 0 1.9.5 2.3 1.4.4-.9 1.3-1.4 2.3-1.4 1.6 0 2.9 1.3 2.9 3.1 0 3.5-5.2 6.5-5.2 6.5z"/></svg>',
    farol='<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M12.8 13h6.4l1.7 16h-9.8z"/><path fill="currentColor" d="M11.5 10.2h9v2.8h-9z"/><path fill="currentColor" d="M13.2 10.2V7.4L16 5l2.8 2.4v2.8z"/><path fill="currentColor" opacity=".4" d="M20.6 7.6 30 4v7.4zM11.4 7.6 2 4v7.4z"/><path style="fill:var(--bg)" opacity=".55" d="M12.4 19h7.2l.3 2.6h-7.8z"/></svg>',
    radar='<svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="currentColor"><circle cx="16" cy="16" r="12.5" stroke-width="2.2"/><circle cx="16" cy="16" r="6.8" stroke-width="2.2" opacity=".45"/><path d="M16 16 25 7" stroke-width="2.6" stroke-linecap="round"/><circle cx="16" cy="16" r="2.4" fill="currentColor" stroke="none"/><circle cx="21.6" cy="20.4" r="1.9" fill="currentColor" stroke="none"/></svg>',
    revelar='<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="13" fill="currentColor"/><path style="stroke:var(--bg)" stroke-width="1.7" fill="none" d="M16 3.5v8.6M26.8 9.8l-7.4 4.3M26.8 22.2l-7.4-4.3M16 28.5v-8.6M5.2 22.2l7.4-4.3M5.2 9.8l7.4 4.3"/><circle cx="16" cy="16" r="4.6" style="fill:var(--bg)"/></svg>',
    editor='<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="3" y="5" width="26" height="22" rx="7" fill="currentColor"/><path style="fill:var(--bg)" d="M13 11.2v9.6l8-4.8z"/></svg>',
)

FONTES = dict(
    time='family=Inter+Tight:wght@500;600&family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@700&family=Manrope:wght@700&family=Space+Grotesk:wght@600&family=Instrument+Serif:ital@0;1&family=Poppins:wght@700;800',
    social='family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Poppins:wght@800',
    farol='family=Manrope:wght@400;500;600;700;800&family=Poppins:wght@800',
    radar='family=Space+Grotesk:wght@500;600&family=Inter:wght@400;500;600&family=Poppins:wght@800',
    revelar='family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600&family=Poppins:wght@800',
)

def ic(n): return f'<i data-i="{n}"></i>'

# ---------- mockups (telas dos produtos) ----------
def mock_social(titulo='Janeiro', pill='No prazo'):
    P = [('Carrossel', '3 erros que travam suas vendas', 'ok', '#3a2430'), ('Reels', 'Bastidores da semana', 'ag', U(FOTO['social2'], 300)),
         ('Post', 'Antes e depois', 'ok', '#26303a'), ('Carrossel', 'Mito ou verdade?', 'rv', '#41302a'),
         ('Reels', 'Um dia comigo', 'ag', U(FOTO['editor'], 300)), ('Post', 'O que dizem nossos clientes', 'ok', '#2c2a3d'),
         ('Carrossel', 'Guia rápido em 5 passos', 'ok', '#3d2a33'), ('Post', 'Oferta da semana', 'rv', '#33302a'),
         ('Reels', 'Como funciona na prática', 'ag', U(FOTO['social'], 300)), ('Carrossel', 'Perguntas que você faz', 'ok', '#25323a'),
         ('Post', 'Checklist do mês', 'ok', '#3a2a2a'), ('Carrossel', 'Por que escolher a gente', 'ag', '#2e2a3a')]
    tiles = ''.join(
        f'<div class="post" style="--p:{"url(" + bg + ")" if bg.startswith("http") else bg}"><span class="st {st}"></span><em>{t}</em>{tt}</div>'
        for t, tt, st, bg in P)
    return (f'<div class="ui"><div class="ui-h"><div><b>Calendário · {titulo}</b><small>Planejamento do mês</small></div><span class="pill">{pill}</span></div>'
            f'<div class="ui-b"><div class="posts">{tiles}</div><div class="legenda"><span style="--d:var(--c-radar)">Aprovado</span><span style="--d:#6cb8ff">Agendado</span><span style="--d:var(--c-farol)">Em revisão</span></div></div></div>')

def mock_farol():
    linhas = [('Vídeo de depoimento', 'Rodando há 94 dias · Reels', 100), ('Antes e depois', 'Rodando há 71 dias · Carrossel', 76),
              ('Demonstração em 15 s', 'Rodando há 58 dias · Reels', 62), ('Oferta com prazo', 'Rodando há 41 dias · Imagem', 44)]
    rows = ''.join(f'<div class="row"><span class="v" style="width:22px;color:var(--mut)">#{i+1}</span><div class="k"><b>{a}</b><small>{b}</small></div><span class="bar"><i style="width:{w}%"></i></span></div>' for i, (a, b, w) in enumerate(linhas))
    return ('<div class="ui"><div class="ui-h"><div><b>Estudo de anúncios</b><small>Nicho: estética · Biblioteca de Anúncios da Meta</small></div><span class="pill">Pronto</span></div>'
            '<div class="ui-b"><div class="kpis"><div><b>64</b><small>anúncios lidos</small></div><div><b>8</b><small>referências</small></div><div><b>94 dias</b><small>o mais antigo</small></div></div>'
            f'{rows}<div class="nota"><b>Padrão que vende:</b> dor nos 3 primeiros segundos, demonstração e prova social.</div></div></div>')

def spark(pts): return f'<svg class="spark" viewBox="0 0 64 24"><polyline points="{pts}"/></svg>'

def mock_radar():
    A = [('Batida eletrônica acelerada', 'Reels · 18 mil vídeos', '+312%', '0,20 12,19 24,17 36,14 48,8 64,2'),
         ('Voz: “ninguém me contou que…”', 'TikTok · 41 mil vídeos', '+188%', '0,21 12,20 24,15 36,13 48,9 64,5'),
         ('Piano calmo para tutorial', 'Reels · 9 mil vídeos', '+96%', '0,19 12,18 24,16 36,15 48,11 64,9'),
         ('Funk instrumental lento', 'Reels · 26 mil vídeos', '+74%', '0,18 12,17 24,17 36,13 48,12 64,10')]
    rows = ''.join(f'<div class="row"><span class="disco">{ic("musica")}</span><div class="k"><b>{a}</b><small>{b}</small></div>{spark(p)}<span class="v up">{g}</span></div>' for a, b, g, p in A)
    return ('<div class="ui"><div class="ui-h"><div><b>Radar da semana</b><small>Áudios que mais cresceram em 7 dias</small></div><span class="pill">Atualizado</span></div>'
            f'<div class="ui-b">{rows}<div class="nota"><b>Para a sua marca:</b> use o nº 1 num “antes e depois” de 7 segundos.</div></div></div>')

def mock_revelar(interativo=True):
    inp = '<input type="range" min="0" max="100" value="46" aria-label="Arraste para comparar antes e depois">' if interativo else ''
    sl = [('Exposição', '+0,35', 62), ('Contraste', '+18', 59), ('Temperatura', '5.600', 55), ('Sombras', '+24', 62), ('Vibração', '+12', 56)]
    sls = ''.join(f'<div class="sl"><span>{a}</span><span class="tr" style="--p:{p}%"><i></i></span><b>{v}</b></div>' for a, v, p in sl)
    return (f'<div class="ui"><div class="ui-h"><div><b>Revelar</b><small>retrato-estudio.jpg</small></div><span class="pill">Preset: Estúdio</span></div>'
            f'<div class="ui-b"><div class="ba" style="--x:46%"><img class="antes" src="{U(FOTO["revelar_ba"], 900)}" alt="Foto antes da edição"><img class="depois" src="{U(FOTO["revelar_ba"], 900)}" alt="A mesma foto depois da edição no Revelar"><span class="linha"></span><span class="tag a">Antes</span><span class="tag d">Depois</span>{inp}</div>'
            f'<div style="margin-top:10px">{sls}</div><div class="presets"><span class="on">Estúdio</span><span>Quente</span><span>Filme</span><span>P&amp;B</span><span>Natural</span></div></div></div>')

def mock_editor():
    clips = '<div class="t">' + ''.join(f'<span style="flex:{f}"></span>' for f in (3, 2, 4, 1.5, 3, 2.5)) + '</div>'
    caps = '<div class="t cap">' + ''.join(f'<span style="flex:{f}"></span>' for f in (2, 2, 3, 2, 2, 3, 2)) + '</div>'
    mo = '<div class="t mo"><span style="flex:2;margin-left:22%"></span><span style="flex:1.4;margin-left:18%"></span><span style="flex:1;margin-left:8%"></span></div>'
    ondas = '<div class="onda">' + ''.join(f'<i class="{"c" if h < 3 else ""}" style="height:{h*9}%"></i>' for h in (6, 9, 4, 8, 10, 7, 2, 1, 5, 9, 6, 8, 3, 2, 7, 10, 8, 5, 9, 6, 2, 1, 7, 8, 10, 6, 4, 9, 5, 7)) + '</div>'
    return (f'<div class="ui"><div class="ui-h"><div><b>Meu Editor</b><small>reels-lancamento.mp4 · 0:42</small></div><span class="pill">Editado com IA</span></div>'
            f'<div class="ui-b"><div class="ed"><div class="tela" style="background-image:url({U(FOTO["editor_tela"], 300)})"><b>Isso muda <em>tudo</em> no seu negócio</b></div>'
            f'<div class="trilha">{clips}{mo}{caps}{ondas}<div class="chips"><span><b>14</b> silêncios cortados</span><span><b>38</b> legendas</span><span><b>6</b> zooms</span><span><b>3</b> motions</span></div></div></div></div></div>')

def ui_box(titulo, sub, pill, corpo):
    return f'<div class="ui"><div class="ui-h"><div><b>{titulo}</b><small>{sub}</small></div><span class="pill">{pill}</span></div><div class="ui-b">{corpo}</div></div>'

def linhas(rows):
    return ''.join(f'<div class="row"><div class="k"><b>{a}</b><small>{b}</small></div>{c}</div>' for a, b, c in rows)

# ---------- membros do time ----------
MEMBROS = [
    dict(id='social', nome='Social Media IA', papel='Social media', m='--c-social', preco=1497, mf="'Plus Jakarta Sans'", mw=700),
    dict(id='editor', nome='Meu Editor', papel='Editor de vídeo', m='--c-editor', preco=997, mf='Poppins', mw=800),
    dict(id='farol', nome='Farol', papel='Estrategista de anúncios', m='--c-farol', preco=697, mf='Manrope', mw=800),
    dict(id='radar', nome='Radar', papel='Analista de tendências', m='--c-radar', preco=497, mf="'Space Grotesk'", mw=600),
    dict(id='revelar', nome='Revelar', papel='Editor de fotos', m='--c-revelar', preco=97, mf="'Instrument Serif'", mw=400),
]
SOMA = sum(x['preco'] for x in MEMBROS)   # 3.785
TIME = 2497
# Parcela de 12x no cartão, com os juros da Kiwify (conferido nos checkouts em 18/12/2026).
PARC = dict(time='258,25', social='154,82', editor='103,11', farol='72,09', radar='51,40', revelar='10,03')
def brl(v): return f'{v:,.0f}'.replace(',', '.')

def icones(cls):
    # caminho absoluto: a página de erro (404) pode abrir em qualquer endereço. Arquivos gerados por icones.py
    return (f'<link rel="icon" href="/ico/{cls}-48.png?v={V}" sizes="48x48" type="image/png">\n'
            f'<link rel="icon" href="/ico/{cls}.svg?v={V}" sizes="any" type="image/svg+xml">\n'
            f'<link rel="apple-touch-icon" href="/ico/{cls}-180.png?v={V}">')

def head(cls, titulo, desc, img):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0c0c0b">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}img/{img}-og.jpg">
<meta property="og:url" content="{BASE}{PAGINA[cls]}">
<link rel="canonical" href="{BASE}{PAGINA[cls]}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
{icones(cls)}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{FONTES[cls]}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="estilo.css?v={V}">
</head>
<body class="{cls}">
'''

def nav(cls, nome, botao, alvo):
    return f'<header class="nav"><div class="wrap"><a class="logo" href="#topo">{LOGO[cls]}{nome}</a><a class="b" href="{alvo}">{botao} {ic("seta")}</a></div></header>\n'

def footer(cls, nome, botao, alvo, linha):
    return f'''<footer><div class="wrap"><div class="ft"><a class="logo" href="#topo">{LOGO[cls]}{nome}</a><span>{linha}</span><a class="b gh" href="{alvo}">{botao} {ic("seta")}</a></div>
<div class="wm" aria-hidden="true">{nome.split(" ")[0] if cls != "time" else "Time IA"}</div></div></footer>
<div class="sticky"><a class="b ac lg" href="{alvo}">{botao} {ic("seta")}</a></div>
<script src="comum.js?v={V}"></script>
</body>
</html>
'''

def faq(itens):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in itens) + '</div>'

def chk(itens):
    return '<ul class="chk">' + ''.join(f'<li>{ic("check")}<div><b>{a}</b>{" <span>" + b + "</span>" if b else ""}</div></li>' for a, b in itens) + '</ul>'

# ---------- página individual ----------
def pagina(d):
    cls = d['cls']; nome = d['nome']; me = next(x for x in MEMBROS if x['id'] == cls)
    h = head(cls, d['titulo'], d['desc'], FOTO[cls])
    h += nav(cls, nome, f'Quero o {d["curto"]}', '#planos')
    strip = ''.join(f'<div><b>{a}</b><small>{b}</small></div>' for a, b in d['strip'])
    over_l = f'<div class="over l">{d["over_l"]}</div>' if d.get('over_l') else ''
    h += f'''<main id="topo">
<section class="hero c"><div class="wrap">
  <span class="eb up">{d["eb"]}</span>
  <h1 class="t1">{d["h1"][0]}<span>{d["h1"][1]}</span></h1>
  <p class="lead">{d["lead"]}</p>
  <div class="ctas"><a class="b ac lg" href="#planos">Quero o {d["curto"]} {ic("seta")}</a><a class="b gh lg" href="#como">Como funciona</a></div>
  <div class="hero-art"><img src="{U(FOTO[cls], 2000)}" alt="{d["alt"]}" fetchpriority="high"><div class="over r">{d["over_r"]}</div>{over_l}</div>
  <div class="strip">{strip}</div>
</div></section>
'''
    dores = ''.join(f'<div class="card dor rv"><div class="ico">{ic("x")}</div><h3>{a}</h3><p>{b}</p></div>' for a, b in d['dores'])
    h += f'''<section><div class="wrap">
  <div class="sh"><div><span class="eb">O problema</span><h2 class="t2 rv">{d["dor_h"][0]}<span>{d["dor_h"][1]}</span></h2></div><p class="lead rv">{d["dor_lead"]}</p></div>
  <div class="g3">{dores}</div>
</div></section>
'''
    bento = ''.join(f'<div class="card {"w" if w else ""} rv"><div class="viz">{viz}</div><div class="tx"><h3>{a}</h3><p>{b}</p></div></div>' for w, viz, a, b in d['bento'])
    h += f'''<section style="padding-top:0"><div class="wrap">
  <div class="sh"><div><span class="eb">O que você recebe</span><h2 class="t2 rv">{d["rec_h"][0]}<span>{d["rec_h"][1]}</span></h2></div><p class="lead rv">{d["rec_lead"]}</p></div>
  <div class="bento">{bento}</div>
</div></section>
'''
    passos = ''.join(f'<li class="rv"><span class="n">{i+1:02d}</span><div><h3>{a}</h3><p>{b}</p></div></li>' for i, (a, b) in enumerate(d['passos']))
    h += f'''<section id="como" style="padding-top:0"><div class="wrap split">
  <div class="ph rv"><img src="{U(FOTO[cls + "2"], 1200)}" alt="{d["alt2"]}" loading="lazy"></div>
  <div><span class="eb">Como funciona</span><h2 class="t2 rv">{d["como_h"][0]}<span>{d["como_h"][1]}</span></h2><p class="lead rv">{d["como_lead"]}</p><ol class="passos">{passos}</ol></div>
</div></section>
'''
    # time completo antes do preço
    mbs = ''
    for x in MEMBROS:
        eu = x['id'] == cls
        mbs += f'<div class="mb{" eu" if eu else ""}" style="--m:var({x["m"]})">{LOGO[x["id"]]}{"<span class=voce>Você está aqui</span>" if eu else ""}<b>{x["nome"]}</b><small>{x["papel"]}</small></div>'
    h += f'''<section id="planos" style="padding-top:0"><div class="wrap">
  <div class="time-up rv">
    <div class="sh" style="margin-bottom:0"><div><span class="eb">Antes de escolher</span><h2 class="t2">O {d["curto"]} pode vir sozinho.<span>Ou com o time inteiro.</span></h2></div>
    <p class="lead">O {d["curto"]} é um dos cinco especialistas do <b style="color:var(--fg)">Time de Marketing IA</b>: social media, edição de vídeo, estratégia de anúncios, tendências e edição de fotos trabalhando juntos para a sua marca.</p></div>
    <div class="membros">{mbs}</div>
    <div class="conta">
      <div class="x"><small>Os cinco comprados separados</small><b><s>R$ {brl(SOMA)}</s></b><small style="margin:6px 0 0">por ano</small></div>
      <div class="x"><small>Time de Marketing IA completo</small><b>R$ {brl(TIME)}<span class="eco">economia de R$ {brl(SOMA - TIME)}</span></b><small style="margin:6px 0 0">por ano à vista, ou 12x de R$ {PARC['time']}</small></div>
      <div class="ctas"><a class="b lg" data-time="" href="timeia">Quero o time completo {ic("seta")}</a></div>
    </div>
  </div>
  <div class="plano rv">
    <div class="nome">{LOGO[cls]}{nome}</div>
    <div class="preco"><sup>R$</sup>{brl(me["preco"])}<small> /ano</small></div>
    <div class="obs">à vista, ou 12x de R$ {PARC[cls]} no cartão</div>
    {chk(d["inclui"])}
    <a class="b ac lg full" data-plano="{cls}" href="#">Quero só o {d["curto"]} {ic("seta")}</a>
    <div class="seguro"><span>{ic("escudo")}7 dias de garantia</span><span>{ic("cadeado")}Pagamento seguro pela Kiwify</span></div>
  </div>
</div></section>
'''
    h += f'''<section style="padding-top:0"><div class="wrap">
  <div class="c" style="margin-bottom:24px"><span class="eb">Dúvidas</span><h2 class="t2 rv">Perguntas<span>frequentes</span></h2></div>
  {faq(d["faq"])}
</div></section>
</main>
'''
    h += footer(cls, nome, f'Quero o {d["curto"]}', '#planos', f'© 2026 {nome} · Plassô')
    open(os.path.join(OUT, d['arquivo']), 'w').write(h)

GAR = ('E se eu não gostar?', 'Você tem 7 dias de garantia. Pediu o reembolso nesse prazo, devolvemos 100% do valor, sem perguntas.')

# ================= SOCIAL MEDIA =================
legenda_ui = ui_box('Legenda · Carrossel', 'Pronta para copiar', 'Aprovada',
    '<p style="margin:0 0 10px;font-size:12px;line-height:1.55;color:var(--fg)">Você não precisa de mais seguidores. Precisa que os seguidores certos confiem em você. 👇<br><br>Neste carrossel, os 3 erros que mais travam as vendas pelo Instagram, e o que fazer no lugar de cada um.</p>'
    '<p style="margin:0;font-size:12px;color:var(--ac)">Salve para consultar depois e mande para quem precisa ler isso.</p>')
roteiro_ui = ui_box('Roteiro de Reels', '30 segundos · fala para a câmera', 'Pronto',
    linhas([('Gancho · 0 a 3 s', '“O erro que eu mais vejo em quem vende pelo Instagram…”', ''),
            ('Desenvolvimento', 'Mostre o erro, o porquê e o que fazer no lugar', ''),
            ('Chamada', '“Comenta EU que eu te mando o passo a passo”', '')]))
aprov_ui = ui_box('Aprovação', 'Semana 2 de janeiro', '3 de 3',
    linhas([('Carrossel · 3 erros que travam…', 'Ajuste pedido e feito', '<span class="pill">Aprovado</span>'),
            ('Reels · Bastidores da semana', 'Roteiro e legenda', '<span class="pill">Aprovado</span>'),
            ('Post · Antes e depois', 'Arte e legenda', '<span class="pill n">Agendado</span>')]))
artes = '<div class="posts" style="grid-template-columns:repeat(3,1fr);margin-bottom:-1px">' + ''.join(
    f'<div class="post" style="--p:{bg};aspect-ratio:4/5;font-size:11px"><em>{t}</em>{tt}</div>' for t, tt, bg in
    [('Carrossel', '3 erros que travam suas vendas', 'linear-gradient(160deg,#ff6b9a,#7a2245)'), ('Post', 'O que dizem nossos clientes', '#2c2a3d'), ('Reels', 'Um dia comigo', f'url({U(FOTO["social2"], 300)})')]) + '</div>'

pagina(dict(cls='social', arquivo='social-media.html', nome='Social Media IA', curto='Social Media',
    titulo='Social Media IA · o Instagram da sua marca planejado e pronto para postar',
    desc='Planejamento, roteiros, legendas e artes na identidade da sua marca. Você escolhe o que quer no mês, aprova e posta.',
    eb='Social media para quem não tem tempo', h1=('Seu Instagram em dia.', 'Sem travar no que postar.'),
    lead='Você escolhe quantos posts, carrosséis e Reels quer no mês. O Social Media entrega planejamento, roteiro, legenda e arte na sua identidade visual. Você só aprova.',
    alt='Mulher gravando um conteúdo com microfone em um estúdio de luz rosa e roxa', over_r=mock_social(), over_l=None,
    strip=[('Você', 'escolhe quantos conteúdos quer'), ('3', 'formatos: post, carrossel e roteiro de Reels'), ('1', 'briefing para conhecer a sua marca'), ('12x', 'de R$ 154,82 no cartão')],
    dor_h=('Postar não é o problema.', 'Saber o que postar é.'), dor_lead='Instagram parado passa a impressão de empresa parada. E conteúdo feito na correria não traz cliente.',
    dores=[('Falta de tempo', 'Você cuida do negócio. Sobra pouco tempo para pensar em tema, escrever e fazer arte.'),
           ('Conteúdo sem estratégia', 'Post bonito que não fala com quem compra não vira mensagem no direct.'),
           ('Perfil sem padrão', 'Cada post de um jeito. Quem chega no perfil não entende o que você vende.')],
    rec_h=('Tudo pronto para postar.', 'Todo mês.'), rec_lead='Um mês inteiro de conteúdo planejado para o seu público e as suas ofertas, feito na identidade da sua marca.',
    bento=[(True, mock_social('Janeiro'), 'Planejamento do mês', 'Calendário com os conteúdos, temas e datas, pensado para o seu público e para o que você quer vender.'),
           (True, legenda_ui, 'Legendas que vendem', 'Texto pronto para copiar e colar, com chamada para ação em cada post.'),
           (False, artes, 'Artes na sua identidade', 'Você escolhe cores, letra, logo e foto, e baixa as imagens prontas para postar.'),
           (False, roteiro_ui, 'Roteiros de Reels', 'O que falar e em que ordem, para você só apertar o botão de gravar.'),
           (False, aprov_ui, 'Você aprova antes', 'Nada vai para o ar sem o seu ok. Pediu ajuste, a gente ajusta.')],
    alt2='Mãos segurando um celular com uma grade de fotos', como_h=('Do briefing ao post aprovado.', 'Sem complicação.'),
    como_lead='Você conta como é a sua marca uma vez. A partir daí, o conteúdo chega pronto todo mês.',
    passos=[('Briefing', 'Você responde uma vez sobre a sua marca, o seu público, os seus produtos e a sua identidade visual.'),
            ('Planejamento', 'Você diz quantos conteúdos quer de cada formato e recebe o calendário do mês com o objetivo de cada um.'),
            ('Produção', 'Roteiros, legendas e artes prontos, na identidade da sua marca.'),
            ('Aprovação', 'Você revisa, pede ajustes e aprova. Depois é só publicar.')],
    inclui=[('Posts, carrosséis e roteiros de Reels', 'você escolhe quantos de cada'), ('Planejamento mensal', 'calendário com temas e datas'),
            ('Legendas prontas', 'com chamada para ação'), ('Artes na sua identidade visual', ''), ('Ajustes antes de aprovar', ''), ('Acesso por 12 meses', '')],
    faq=[('Quantos conteúdos eu recebo?', 'Você escolhe quantos posts, carrosséis e Reels quer. Cada conteúdo criado ou refeito usa créditos de IA. O plano já vem com créditos todo mês e, se precisar de mais, dá para comprar um pacote.'),
         ('Vocês publicam por mim?', 'Você recebe tudo pronto para publicar. É só baixar a arte, copiar a legenda e postar.'),
         ('Preciso aparecer nos vídeos?', 'Os roteiros de Reels são para você ou alguém da sua equipe gravar. Posts e carrosséis não dependem de gravação.'),
         ('E se eu não gostar de um conteúdo?', 'Você pede o ajuste antes de aprovar. Nada vai para o ar sem o seu ok.'),
         ('Como eu começo?', 'Depois da compra, você recebe um e-mail para criar a sua senha, preenche o briefing no sistema e já pede os primeiros conteúdos.'), GAR]))

# ================= FAROL =================
moodboard = '<div class="ui"><div class="ui-h"><div><b>Moodboard</b><small>8 referências escaladas</small></div><span class="pill">Ver todas</span></div><div class="ui-b"><div class="posts">' + ''.join(
    f'<div class="post" style="--p:{bg}"><em>{dias}</em>{t}</div>' for t, dias, bg in
    [('Depoimento', '94 dias', f'url({U(FOTO["social2"], 300)})'), ('Antes e depois', '71 dias', '#1b2740'), ('Demonstração', '58 dias', f'url({U(FOTO["editor"], 300)})'), ('Oferta', '41 dias', '#2a2418'),
     ('Bastidores', '39 dias', '#172036'), ('Tutorial', '33 dias', f'url({U(FOTO["social"], 300)})'), ('Pergunta', '30 dias', '#2b2a1a'), ('Lista', '28 dias', '#1d2a3d')]) + '</div></div></div>'
padroes = ui_box('O que os vencedores têm em comum', '8 de 8 referências analisadas', 'Padrões',
    ''.join(f'<div class="row"><div class="k"><b>{a}</b><small>{n} de 8 anúncios</small></div><span class="bar"><i style="width:{n/8*100:.0f}%"></i></span></div>' for a, n in
            [('Dor nos 3 primeiros segundos', 7), ('Pessoa real falando para a câmera', 6), ('Demonstração do resultado', 5), ('Oferta com prazo', 3)]))
roteiro_f = ui_box('Roteiro · Anúncio 1', 'Vídeo de 20 s para Reels', 'Adaptado',
    linhas([('Cena 1 · Gancho', '“Você gasta com anúncio e ninguém chama no direct?”', ''), ('Cena 2 · Demonstração', 'Mostre o antes e o depois em 5 segundos', ''), ('Cena 3 · Oferta', 'Condição da semana + chamada para o WhatsApp', '')]))
ganchos = ui_box('5 ganchos para testar', 'Mesmo anúncio, começos diferentes', '5',
    linhas([(f'{i}. {g}', '', '') for i, g in enumerate(['“Ninguém te conta isso sobre…”', '“Eu cometi esse erro por 3 anos”', '“Pare de fazer isso se você quer…”', '“O resultado em 7 dias”', '“3 sinais de que você precisa de…”'], 1)]))
teste = ui_box('Plano de teste', 'Como gastar a verba com segurança', '3 semanas',
    linhas([('Semana 1', 'Sobe os 5 ganchos com verba igual', '<span class="pill n">R$ 20/dia</span>'), ('Semana 2', 'Mantém os 2 com menor custo por conversa', '<span class="pill n">Corta 3</span>'), ('Semana 3', 'Escala o vencedor', '<span class="pill">Escalar</span>')]))
padrao_card = ui_box('Por que funciona', 'Referência #1 · 94 dias no ar', 'Análise',
    '<p style="margin:0;font-size:12px;line-height:1.55;color:var(--mut)">Abre com uma dor que o cliente reconhece, mostra o resultado real em seguida e fecha com uma oferta simples. <b style="color:var(--ac)">Formato replicável para a sua marca.</b></p>')

pagina(dict(cls='farol', arquivo='farol.html', nome='Farol', curto='Farol',
    titulo='Farol · os anúncios que já vendem no seu nicho, adaptados para a sua marca',
    desc='O Farol estuda os anúncios mais escalados do seu nicho na Biblioteca de Anúncios da Meta e entrega referências e roteiros prontos para a sua marca.',
    eb='Estrategista de anúncios', h1=('Anuncie o que já vende.', 'Não o que você acha.'),
    lead='O Farol estuda os anúncios que estão rodando há mais tempo no seu nicho, mostra por que eles funcionam e entrega roteiros prontos para a sua marca gravar.',
    alt='Farol à noite com o facho de luz refletido na água', over_r=mock_farol(), over_l=padrao_card,
    strip=[('60+', 'anúncios ativos lidos em cada estudo'), ('8', 'referências escaladas, explicadas uma a uma'), ('5', 'ganchos prontos para testar'), ('1', 'estudo completo por mês')],
    dor_h=('Anunciar no escuro', 'custa caro.'), dor_lead='Cada criativo que não funciona consome verba e semanas até você perceber.',
    dores=[('Impulsionar o post bonito', 'O post que você mais gostou nem sempre é o que faz alguém comprar.'),
           ('Copiar sem entender', 'Ver o anúncio do concorrente e repetir não funciona se você não sabe por que ele vende.'),
           ('Sem tempo para pesquisar', 'Ler dezenas de anúncios e achar o padrão leva horas que você não tem.')],
    rec_h=('Um estudo completo,', 'todo mês.'), rec_lead='Referências reais do seu mercado, o que elas têm em comum e o passo a passo para fazer a versão da sua marca.',
    bento=[(True, moodboard, 'Moodboard de referências', 'Pelo menos 8 anúncios escalados do seu nicho, com o tempo que estão no ar e o link de cada um.'),
           (True, padroes, 'Padrões que vendem', 'O que os anúncios vencedores têm em comum: gancho, formato, duração, oferta e chamada.'),
           (False, roteiro_f, 'Roteiros adaptados', 'Cenas, falas e ficha de gravação para a sua marca.'),
           (False, ganchos, '5 ganchos para testar', 'Começos diferentes para descobrir o que prende o seu público.'),
           (False, teste, 'Plano de teste', 'Quais criativos subir primeiro e como saber qual escalar.')],
    alt2='Farol visto de perto sob o céu estrelado', como_h=('Do anúncio escalado', 'ao seu roteiro.'),
    como_lead='O Farol observa o que já está dando certo no seu mercado. Nada é comprado nem copiado: é estudado e adaptado.',
    passos=[('Pesquisa no seu nicho', 'Buscas pelo seu produto, pelas dores do seu cliente e pelos concorrentes na Biblioteca de Anúncios da Meta.'),
            ('As referências mais escaladas', 'Os anúncios que estão há mais tempo no ar são separados e analisados quadro a quadro.'),
            ('O que faz vender', 'Os padrões em comum viram regras simples: gancho, formato, oferta e chamada.'),
            ('Roteiros para a sua marca', 'Você recebe roteiros, ganchos e um plano de teste prontos para gravar e subir.')],
    inclui=[('1 estudo de anúncios por mês', 'do seu nicho'), ('8+ referências escaladas', 'com análise de cada uma'), ('Roteiros adaptados à sua marca', ''),
            ('5 ganchos para testar', ''), ('Plano de teste', ''), ('Acesso por 12 meses', '')],
    faq=[('Com que frequência recebo um estudo?', 'Um estudo completo de anúncios do seu nicho por mês.'),
         ('De onde vêm os anúncios?', 'Da Biblioteca de Anúncios da Meta, que mostra os anúncios ativos no Facebook e no Instagram. Ela é pública.'),
         ('Vocês sobem os anúncios para mim?', 'Não. O Farol entrega a estratégia e os roteiros. Você grava e sobe na sua conta de anúncios.'),
         ('Preciso ter verba para anunciar?', 'Para receber o estudo, não. Para anunciar, sim: o Farol existe para você gastar essa verba com mais segurança.'),
         ('Como eu começo?', 'Depois da compra, você recebe um e-mail para criar a sua senha e preenche o briefing no sistema. O estudo é feito com base nele.'), GAR]))

# ================= RADAR =================
trend_ui = ui_box('Trend da semana', 'Formato que mais cresceu', 'Em alta',
    linhas([('Formato', '“POV: você descobriu…” com virada no fim', ''), ('Por que cresce', 'Curto, fácil de gravar e gera comentário', ''), ('Para a sua marca', 'POV do cliente que descobriu o seu serviço', '<span class="pill">Ideia</span>')]))
ideia_ui = ui_box('Ideia de vídeo', '7 segundos · com o áudio nº 1', 'Pronta',
    linhas([('0 a 2 s', 'Texto na tela: “o antes”', ''), ('2 a 5 s', 'Corte na batida: “o depois”', ''), ('5 a 7 s', 'Sua marca + chamada', '')]))
nicho_ui = ui_box('Filtro do seu nicho', 'O que combina com a sua marca', '4 de 37',
    '<div class="chips" style="margin:0">' + ''.join(f'<span{" style=\"background:color-mix(in srgb,var(--ac) 18%,transparent);color:var(--ac)\"" if on else ""}>{t}</span>' for t, on in
    [('Antes e depois', 1), ('Tutorial', 1), ('Humor leve', 0), ('Bastidores', 1), ('Dança', 0), ('Depoimento', 1), ('Desafio', 0), ('Unboxing', 0)]) + '</div>'
    '<p style="margin:10px 0 0;color:var(--mut);font-size:11.5px">37 áudios e trends em alta nesta semana. 4 combinam com o seu nicho.</p>')
semanas_ui = ui_box('Seus radares', 'Um novo toda semana', '52 por ano',
    linhas([('Semana 3 · janeiro', '4 áudios + 1 trend', '<span class="pill">Novo</span>'), ('Semana 2 · janeiro', '5 áudios + 1 trend', '<span class="pill n">Visto</span>'), ('Semana 1 · janeiro', '4 áudios + 2 trends', '<span class="pill n">Visto</span>')]))
sweep = '<div class="ui"><div class="ui-b" style="padding:16px"><div class="sweep"><i style="left:66%;top:28%"></i><i style="left:30%;top:60%"></i><i style="left:58%;top:70%"></i></div><p style="margin:12px 0 0;font-size:12px;color:var(--mut);text-align:center">Monitorando Reels e TikTok</p></div></div>'

pagina(dict(cls='radar', arquivo='radar.html', nome='Radar', curto='Radar',
    titulo='Radar · os áudios e as trends em alta no Reels e no TikTok, escolhidos para a sua marca',
    desc='Toda semana, os áudios que mais crescem no Reels e no TikTok e as trends do momento, escolhidos para o seu nicho e com ideia de vídeo pronta.',
    eb='Radar de tendências', h1=('O áudio certo.', 'Antes de todo mundo usar.'),
    lead='Toda semana o Radar mostra os áudios que mais estão crescendo no Reels e no TikTok e as trends do momento, e separa os que combinam com a sua marca, com a ideia de vídeo pronta.',
    alt='Pessoa de fone de ouvido olhando o celular sob luz azul', over_r=mock_radar(), over_l=sweep,
    strip=[('52', 'radares por ano, um por semana'), ('2', 'redes monitoradas: Reels e TikTok'), ('1', 'ideia de vídeo pronta para cada trend'), ('12x', 'de R$ 51,40 no cartão')],
    dor_h=('Trend tem prazo.', 'E ele é curto.'), dor_lead='Quando o áudio chega no seu feed, metade do mercado já usou. O alcance fica com quem chega primeiro.',
    dores=[('Você descobre tarde', 'O áudio já saturou quando aparece para você, e o vídeo nasce sem alcance.'),
           ('Áudio que não combina', 'Usar a trend do momento só porque está em alta deixa a marca sem cara.'),
           ('Horas rolando o feed', 'Procurar tendência na mão é tempo que você não tem.')],
    rec_h=('Um radar novo', 'toda semana.'), rec_lead='Os áudios que estão subindo agora, a trend da semana e o jeito certo de usar na sua marca.',
    bento=[(True, mock_radar(), 'Áudios em crescimento', 'Os áudios que mais cresceram nos últimos 7 dias, com o número de vídeos e o ritmo de crescimento.'),
           (True, trend_ui, 'A trend da semana', 'O formato que está bombando, por que funciona e como fazer a versão da sua marca.'),
           (False, ideia_ui, 'Ideia de vídeo pronta', 'Cena por cena, para gravar em minutos.'),
           (False, nicho_ui, 'Só o que combina', 'Filtrado para o seu nicho. Nada de dancinha se não tem a ver com você.'),
           (False, semanas_ui, 'Toda semana', 'Um radar novo a cada semana, o ano inteiro.')],
    alt2='Pessoa gravando um show com o celular', como_h=('Do que está subindo', 'ao seu próximo vídeo.'),
    como_lead='O Radar acompanha o que cresce no Reels e no TikTok e entrega só o que faz sentido para você.',
    passos=[('Monitoramento', 'Os áudios e formatos que mais cresceram na semana no Reels e no TikTok.'),
            ('Filtro do seu nicho', 'Ficam só os que combinam com o seu público e com o tom da sua marca.'),
            ('Adaptação', 'Cada trend vira uma ideia de vídeo pronta para a sua marca.'),
            ('Entrega semanal', 'Você recebe o radar da semana e grava enquanto o áudio ainda está subindo.')],
    inclui=[('Radar semanal', '52 por ano'), ('Áudios em alta no Reels e no TikTok', ''), ('Trend da semana adaptada ao seu nicho', ''),
            ('Ideia de vídeo pronta', ''), ('Acesso por 12 meses', '')],
    faq=[('Com que frequência recebo o radar?', 'Toda semana, com os áudios e a trend escolhidos para a sua marca.'),
         ('Posso usar esses áudios?', 'São áudios disponíveis na biblioteca do Instagram e do TikTok, que você usa direto no aplicativo ao gravar.'),
         ('Funciona para qualquer nicho?', 'Sim. O filtro é feito para o seu nicho: o radar de uma clínica é diferente do radar de uma loja de roupas.'),
         ('Preciso gravar os vídeos?', 'Sim. O Radar entrega o áudio, a trend e a ideia pronta. A gravação é sua.'),
         ('Como eu começo?', 'Depois da compra, você recebe um e-mail para criar a sua senha e preenche o briefing no sistema. O radar é filtrado com base nele.'), GAR]))

# ================= REVELAR =================
ajustes_ui = ui_box('Básico', 'Ajustes de luz e cor', 'Editando',
    ''.join(f'<div class="sl"><span>{a}</span><span class="tr" style="--p:{p}%"><i></i></span><b>{v}</b></div>' for a, v, p in
            [('Temperatura', '5.600', 55), ('Exposição', '+0,35', 62), ('Contraste', '+18', 59), ('Realces', '−32', 34), ('Sombras', '+24', 62), ('Brancos', '+8', 54), ('Pretos', '−6', 47), ('Vibração', '+12', 56)]))
presets_ui = ui_box('Presets', '13 prontos + os seus', 'Lightroom .xmp',
    linhas([('Estúdio', 'Pele limpa, fundo neutro', '<span class="pill">Aplicado</span>'), ('Quente', 'Tons dourados de fim de tarde', ''), ('Filme', 'Grão e cores de filme', ''), ('Meus presets', 'Importados do Lightroom', '<span class="pill n">3</span>')]))
ia_ui = ui_box('Aprimorar com IA', 'Analisa e corrige sem inventar nada', 'Pronto',
    linhas([('Exposição', 'Subiu 0,4 ponto', '<span class="v up">✓</span>'), ('Cor', 'Corrigiu o tom amarelado', '<span class="v up">✓</span>'), ('Ruído', 'Reduziu na sombra', '<span class="v up">✓</span>'), ('Nitidez', 'Realçou os detalhes', '<span class="v up">✓</span>')]))
lote_ui = ui_box('Exportar', '24 fotos selecionadas', 'Em lote',
    linhas([('Formato', 'JPG · qualidade 92%', ''), ('Tamanho', 'Super Resolução 2×', '<span class="pill">Ativo</span>'), ('Ajustes', 'Sincronizados em todas', '')]))

pagina(dict(cls='revelar', arquivo='revelar.html', nome='Revelar', curto='Revelar',
    titulo='Revelar · editor de fotos profissional no navegador',
    desc='Editor de fotos no navegador inspirado no Lightroom: ajustes de luz e cor, presets, aprimoramento com IA e exportação em lote. Suas fotos não saem do seu aparelho.',
    eb='Editor de fotos', h1=('Fotos com cara de estúdio.', 'Editadas no navegador.'),
    lead='O Revelar é um editor de fotos profissional que abre no navegador, no computador ou no celular. Ajuste luz e cor como no Lightroom, aplique presets e deixe todas as fotos da marca com o mesmo padrão.',
    alt='Refletor de estúdio em um ambiente escuro', over_r=mock_revelar(), over_l=None,
    strip=[('13', 'presets prontos, além dos seus'), ('2×', 'Super Resolução na exportação'), ('0', 'fotos enviadas para servidor: tudo fica no seu aparelho'), ('12x', 'de R$ 10,03 no cartão')],
    dor_h=('Foto boa vende.', 'Foto sem tratamento, não.'), dor_lead='Produto, ambiente e equipe: a foto é a primeira coisa que o cliente vê. E ela diz muito sobre o seu cuidado.',
    dores=[('Cada foto de um jeito', 'Luz diferente, cor diferente. O perfil fica sem padrão e parece amador.'),
           ('Programas caros', 'Assinatura de editor profissional custa caro e pede computador potente.'),
           ('Filtro que estraga', 'Filtro pronto de aplicativo deixa a pele artificial e a cor estourada.')],
    rec_h=('O que um editor profissional faz.', 'No seu navegador.'), rec_lead='Os mesmos ajustes que os fotógrafos usam, organizados de um jeito simples.',
    bento=[(True, mock_revelar(interativo=False), 'Antes e depois na hora', 'Compare a foto original com a editada a qualquer momento, com um clique.'),
           (True, ajustes_ui, 'Ajustes de verdade', 'Temperatura, exposição, contraste, realces, sombras, curva de tons, mistura de cores e muito mais.'),
           (False, presets_ui, 'Presets e Lightroom', '13 presets prontos. Importe e exporte presets do Lightroom.'),
           (False, ia_ui, 'Aprimorar com IA', 'Corrige luz, cor, ruído e nitidez sem inventar nada na foto.'),
           (False, lote_ui, 'Exportação em lote', 'Edite uma, sincronize os ajustes e exporte todas de uma vez.')],
    alt2='Painéis de luz de estúdio sobre fundo quente', como_h=('Abra, ajuste, exporte.', 'Sem instalar nada.'),
    como_lead='O Revelar roda no navegador e usa a placa de vídeo do seu aparelho. As fotos nunca saem do seu computador ou celular.',
    passos=[('Abra as fotos', 'Arraste as fotos para o navegador. Funciona no computador e no celular.'),
            ('Aplique um preset ou use a IA', 'Comece pelo preset que combina com a sua marca ou deixe a IA corrigir a foto.'),
            ('Ajuste os detalhes', 'Luz, cor, recorte para Instagram (1:1, 4:5, 9:16) e acabamento.'),
            ('Exporte em lote', 'Sincronize os ajustes e exporte todas as fotos com o mesmo padrão.')],
    inclui=[('Editor completo no navegador', 'computador e celular'), ('13 presets prontos', 'e os seus'), ('Importa presets do Lightroom', '.xmp e .lrtemplate'),
            ('Aprimorar com IA', ''), ('Super Resolução 2× e exportação em lote', ''), ('Acesso por 12 meses', '')],
    faq=[('Preciso instalar alguma coisa?', 'Não. O Revelar abre no navegador, no computador ou no celular.'),
         ('Minhas fotos são enviadas para algum lugar?', 'Não. Todo o processamento acontece no seu aparelho. As fotos não saem dele.'),
         ('Funciona com os meus presets do Lightroom?', 'Sim. Você importa arquivos .xmp e .lrtemplate e também exporta os seus presets para usar no Lightroom.'),
         ('A IA muda a minha foto?', 'Ela só corrige exposição, cor, ruído e nitidez. Nada é gerado ou inventado: só realça o que já existe na foto.'),
         ('Edita foto RAW?', 'O Revelar abre JPG, PNG e WebP (e HEIC no Safari). Para arquivos RAW, exporte antes em JPG na câmera ou no computador.'), GAR]))

print('individuais ok')

# ================= TIME DE MARKETING IA (index) =================
MERCADO = dict(social=1500, editor=2000, farol=800, radar=600, revelar=60)
TOTAL_MES = sum(MERCADO.values())
INFO = dict(
    social=dict(foto=FOTO['social'], h2=('Seu Instagram planejado,', 'produzido e pronto para postar.'),
        lead='A social media do time cuida do conteúdo do mês inteiro: escolhe os temas, escreve roteiros e legendas e faz as artes na identidade da sua marca. Você só aprova.',
        ent=[('Você escolhe quantos conteúdos quer', ''), ('Planejamento mensal', ''), ('Legendas com chamada para ação', ''), ('Artes na sua identidade', ''), ('Roteiros de Reels', ''), ('Ajustes antes de aprovar', '')],
        mercado='Uma social media cobra a partir de <b>R$ 1.500 por mês</b>.', mock=mock_social(), alt='Mulher gravando um conteúdo com microfone em um estúdio de luz rosa e roxa'),
    editor=dict(foto=FOTO['editor'], h2=('Vídeo bruto entra.', 'Reels editado sai.'),
        lead='O Meu Editor corta silêncios e repetições, coloca legenda, zoom e motion design e deixa o seu vídeo pronto para postar em minutos, direto no navegador.',
        ent=[('Edição com IA em poucos toques', ''), ('Corte automático de silêncios', ''), ('Legendas automáticas', ''), ('Zooms nos pontos altos', ''), ('59 motions na cor da sua marca', ''), ('Pronto para Reels e TikTok', '')],
        mercado='Um editor de vídeo cobra a partir de <b>R$ 50 por vídeo</b>.', mock=mock_editor(), alt='Pessoa editando vídeo no escuro diante do monitor'),
    farol=dict(foto=FOTO['farol'], h2=('Anúncios baseados', 'no que já vende.'),
        lead='O Farol estuda os anúncios que estão há mais tempo no ar no seu nicho, mostra por que eles funcionam e entrega roteiros prontos para a sua marca gravar.',
        ent=[('1 estudo de anúncios por mês', ''), ('8+ referências escaladas', ''), ('Padrões que vendem', ''), ('Roteiros adaptados', ''), ('5 ganchos para testar', ''), ('Plano de teste', '')],
        mercado='Um estrategista de anúncios cobra a partir de <b>R$ 800 por estudo</b>.', mock=mock_farol(), alt='Farol à noite com o facho de luz refletido na água'),
    radar=dict(foto=FOTO['radar'], h2=('As trends da semana,', 'escolhidas para a sua marca.'),
        lead='O Radar acompanha os áudios que mais crescem no Reels e no TikTok e as trends do momento, e separa os que combinam com você, com a ideia de vídeo pronta.',
        ent=[('Radar novo toda semana', ''), ('Áudios em alta no Reels e no TikTok', ''), ('Trend da semana', ''), ('Filtro do seu nicho', ''), ('Ideia de vídeo pronta', '')],
        mercado='Uma pesquisa semanal de tendências custa a partir de <b>R$ 600 por mês</b>.', mock=mock_radar(), alt='Pessoa de fone de ouvido olhando o celular sob luz azul'),
    revelar=dict(foto=FOTO['revelar'], h2=('Todas as fotos', 'no mesmo padrão.'),
        lead='O Revelar é um editor de fotos profissional no navegador, inspirado no Lightroom: ajustes de luz e cor, presets e aprimoramento com IA, sem instalar nada.',
        ent=[('Editor completo no navegador', ''), ('13 presets e os do Lightroom', ''), ('Aprimorar com IA', ''), ('Super Resolução 2×', ''), ('Exportação em lote', ''), ('Fotos não saem do aparelho', '')],
        mercado='Um editor de fotos profissional custa a partir de <b>R$ 60 por mês</b> de assinatura.', mock=mock_revelar(), alt='Refletor de estúdio em um ambiente escuro'),
)

def index():
    h = head('time', 'Time de Marketing IA · uma agência de marketing inteira trabalhando para a sua marca',
             'Social media, editor de vídeo, estrategista de anúncios, analista de tendências e editor de fotos com IA. R$ 2.497 por ano, em até 12x.', 'time')
    h += nav('time', 'Time de Marketing IA', 'Quero o meu time', '#oferta')
    quadro = ''
    for x in MEMBROS:
        i = x['id']
        im = (f'<div class="im ed-bg"><div class="tela" style="background-image:url({U(FOTO["editor_tela"], 300)})"><b>Isso muda <em>tudo</em></b></div>{LOGO[i]}</div>' if i == 'editor'
              else f'<div class="im"><img src="{U(INFO[i]["foto"], 600)}" alt="" loading="eager">{LOGO[i]}</div>')
        quadro += f'<a class="q" href="#{i}" style="--m:var({x["m"]})">{im}<div class="tx"><small>{x["papel"]}</small><b>{x["nome"]}</b></div></a>'
    h += f'''<main id="topo">
<section class="hero c"><div class="wrap">
  <span class="eb">Time de Marketing IA</span>
  <h1 class="t1">Uma agência de marketing inteira.<span>Só para a sua marca.</span></h1>
  <p class="lead">Cinco especialistas com IA cuidando do seu Instagram, dos seus vídeos, dos seus anúncios, das tendências e das suas fotos. O ano inteiro, pelo que um profissional cobra em menos de dois meses.</p>
  <div class="ctas"><a class="b lg" href="#oferta">Quero o meu time {ic("seta")}</a><a class="b gh lg" href="#time">Conhecer o time</a></div>
  <div class="quadro">{quadro}</div>
  <div class="strip"><div><b>5</b><small>especialistas trabalhando juntos</small></div><div><b>1</b><small>briefing para o time inteiro</small></div><div><b>12 meses</b><small>de acesso a tudo</small></div><div><b>12x</b><small>de R$ 258,25 no cartão</small></div></div>
</div></section>

<section id="time" style="padding-bottom:40px"><div class="wrap">
  <div class="sh" style="margin-bottom:0"><div><span class="eb">Conheça o seu time</span><h2 class="t2 rv">Cada um faz uma coisa.<span>E faz muito bem.</span></h2></div>
  <p class="lead rv">Em vez de contratar cinco profissionais e cuidar de cinco fornecedores, você tem um time que trabalha junto, com um briefing só.</p></div>
</div></section>
'''
    for n, x in enumerate(MEMBROS):
        i = x['id']; d = INFO[i]
        vis = (f'<div class="vis solo rv">{d["mock"]}</div>' if i == 'editor'
               else f'<div class="vis rv"><div class="ph"><img src="{U(d["foto"], 1200)}" alt="{d["alt"]}" loading="lazy"></div>{d["mock"]}</div>')
        h += f'''<section class="membro{" inv" if n % 2 else ""}" id="{i}" style="--m:var({x["m"]});--mf:{x["mf"]};--mw:{x["mw"]}"><div class="wrap mg">
  <div>
    <div class="papel rv">{LOGO[i]}<div><b>{x["nome"]}</b><small>{x["papel"]} · {n+1} de 5</small></div></div>
    <h2 class="rv">{d["h2"][0]}<span>{d["h2"][1]}</span></h2>
    <p class="lead rv">{d["lead"]}</p>
    <div class="ent rv">{chk(d["ent"][:3])}{chk(d["ent"][3:])}</div>
    <div class="mercado rv">{ic("dinheiro")}<span>{d["mercado"]} <b>No time, já está incluído.</b></span></div>
  </div>
  {vis}
</div></section>
'''
    linhas_t = ''
    for x in MEMBROS:
        i = x['id']
        func = dict(social=('Social media', 'planejamento, texto e arte'), editor=('Editor de vídeo', 'corte, legenda e motion'), farol=('Estrategista de anúncios', '1 estudo por mês'),
                    radar=('Pesquisa de tendências', 'toda semana'), revelar=('Editor de fotos', 'programa profissional'))[i]
        linhas_t += f'<tr><td class="f"><b>{func[0]}</b><small>{func[1]}</small></td><td class="pr">R$ {brl(MERCADO[i])}<small> /mês</small></td><td class="nos"><div class="ok" style="--m:var({x["m"]})"><i>{P_CHECK}</i><div>{x["nome"]}<small>incluído</small></div></div></td></tr>'
    extras = [('Contrato, encargos e reajuste', 'Por sua conta', 'Valor fixo por 12 meses'),
              ('Cinco fornecedores para coordenar', 'Cinco briefings, cinco prazos', 'Um time, um briefing'),
              ('Tempo para começar', 'Seleção, entrevista e adaptação', 'Começa logo após a compra')]
    linhas_e = ''.join(f'<tr><td class="f"><b>{a}</b></td><td><div class="no"><i>{P_X}</i>{b}</div></td><td class="nos"><div class="ok"><i>{P_CHECK}</i>{c}</div></td></tr>' for a, b, c in extras)
    h += f'''<section id="comparar"><div class="wrap">
  <div class="sh"><div><span class="eb">Quanto custa</span><h2 class="t2 rv">Contratar cada um<span>ou ter o time inteiro.</span></h2></div>
  <p class="lead rv">Somando o que cada profissional cobra por mês, o time completo custa uma fração. E sem a dor de cabeça de coordenar cinco pessoas.</p></div>
  <div class="tabela rv"><table>
    <thead><tr><th>Função</th><th class="pr">Contratando profissionais</th><th class="nos">Time de Marketing IA</th></tr></thead>
    <tbody>{linhas_t}<tr class="sep"><td colspan="3">Além do preço</td></tr>{linhas_e}</tbody>
    <tfoot><tr><td class="f"><b>Total</b></td>
      <td><div class="tot"><small>Por mês</small><b><s>R$ {brl(TOTAL_MES)}</s></b><em>R$ {brl(TOTAL_MES*12)} por ano</em></div></td>
      <td class="nos"><div class="tot"><small>Por mês</small><b>R$ {PARC["time"]}</b><em>em 12x no cartão, ou R$ {brl(TIME)} à vista por ano</em></div></td></tr></tfoot>
  </table></div>
  <p style="color:var(--dim);font-size:13px;margin:16px 4px 0">Valores de referência para profissionais autônomos no Brasil: social media com 12 posts no mês e editor com 40 vídeos no mês. Podem variar por região e experiência.</p>
</div></section>
'''
    RES = dict(social='Planejamento, roteiro, legenda e arte', editor='Vídeo bruto vira Reels editado, com IA', farol='Um estudo de anúncios do seu nicho por mês',
               radar='Áudios e trends em alta, toda semana', revelar='Editor de fotos completo no navegador')
    opcoes = ''.join(f'<label class="op" style="--m:var({x["m"]})"><input type="checkbox" value="{x["id"]}" data-nome="{x["nome"]}" data-preco="{x["preco"]}" data-parc="{PARC[x["id"]]}"><span class="cx">{P_CHECK}</span>{LOGO[x["id"]]}<span class="op-t"><b>{x["nome"]}</b><small>{RES[x["id"]]}</small></span><span class="op-p"><b>R$ {brl(x["preco"])}<em>/ano</em></b><small>12x de R$ {PARC[x["id"]]}</small></span></label>' for x in MEMBROS)
    inc = ''.join(f'<li style="--m:var({x["m"]})">{LOGO[x["id"]]}<div><b>{x["nome"]}</b><small>{x["papel"]}</small></div><s>R$ {brl(x["preco"])}/ano</s></li>' for x in MEMBROS)
    inc += f'<li style="--m:var(--fg)"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v11H9l-5 4z"/></svg><div><b>Um briefing só</b><small>dentro do sistema, e o time inteiro usa</small></div><s></s></li>'
    h += f'''<section id="oferta" style="padding-top:0"><div class="wrap">
  <div class="c" style="margin-bottom:56px"><span class="eb">O seu time</span><h2 class="t2 rv">Tudo isso por<span>12x de R$ 258,25.</span></h2></div>
  <div class="oferta">
    <div class="inc rv"><span class="eb" style="margin:0">O que está incluído</span><ul class="inc-l">{inc}</ul></div>
    <div class="plano rv"><span class="faixa5"></span>
      <div class="nome">{LOGO["time"]}Time de Marketing IA</div>
      <div class="obs" style="margin-top:22px">Os cinco separados: <s>R$ {brl(SOMA)}/ano</s></div>
      <div class="preco" style="margin-top:8px"><sup>R$</sup>{brl(TIME)}<small> /ano</small></div>
      <div class="obs">à vista, ou 12x de R$ {PARC["time"]} no cartão</div>
      {chk([("Os 5 especialistas", ""), ("Créditos de IA todo mês", "para vídeos e conteúdos"), ("Um sistema só", "com briefing, conteúdos, Farol e Radar"), ("Acesso por 12 meses", "")])}
      <a class="b lg full" data-plano="time" href="#">Quero o meu time {ic("seta")}</a>
      <a class="alt" href="#avulso">Não preciso do time inteiro. Quero escolher</a>
      <div class="seguro"><span>{ic("escudo")}7 dias de garantia</span><span>{ic("cadeado")}Pagamento seguro pela Kiwify</span></div>
    </div>
  </div>
</div></section>

<section id="avulso" style="padding-top:0"><div class="wrap">
  <div class="sh"><div><span class="eb">Compra separada</span><h2 class="t2 rv">Prefere só um?<span>Escolha o que você precisa.</span></h2></div>
  <p class="lead rv">Marque um ou mais especialistas. Cada um é um plano anual próprio, com 7 dias de garantia.</p></div>
  <div class="esc">
    <div class="esc-l">{opcoes}</div>
    <div class="esc-r" id="resumo" data-time="{TIME}" data-parc-time="{PARC["time"]}" aria-live="polite"></div>
  </div>
</div></section>

<section style="padding-top:0"><div class="wrap">
  <div class="c" style="margin-bottom:24px"><span class="eb">Dúvidas</span><h2 class="t2 rv">Perguntas<span>frequentes</span></h2></div>
  {faq([("Como eu recebo cada especialista?", "Tudo fica no navegador, no computador ou no celular, com o mesmo login. No seu painel você faz o briefing, cria os conteúdos e recebe o estudo do Farol e o radar da semana. Meu Editor e Revelar abrem de lá."),
        ("Como eu começo?", "Depois da compra, você recebe um e-mail para criar a sua senha. No primeiro acesso, você preenche o briefing da sua marca e o time já começa a trabalhar com ele."),
        ("Tem limite de uso?", "A criação de conteúdos e a edição com IA usam créditos. O plano já vem com créditos todo mês e, se você quiser produzir mais, dá para comprar um pacote extra. O saldo aparece sempre no seu painel."),
        ("Posso comprar só um especialista?", f"Pode. Na parte <a href=\"#avulso\" style=\"text-decoration:underline\">Compra separada</a>, você marca o que quer e paga cada um no seu próprio checkout. Os cinco separados custam R$ {brl(SOMA)} por ano; o time completo sai R$ {brl(SOMA - TIME)} mais barato."),
        ("Preciso entender de marketing?", "Não. O time faz a parte técnica. Você aprova os conteúdos, grava os vídeos com os roteiros prontos e decide o que publicar."),
        ("Como funciona o pagamento?", "O plano é anual, em até 12x no cartão pela Kiwify. Ele renova automaticamente depois de 12 meses e você pode cancelar quando quiser antes da renovação."),
        GAR])}
</div></section>
</main>
'''
    h += footer('time', 'Time de Marketing IA', 'Quero o meu time', '#oferta', '© 2026 Time de Marketing IA · Plassô')
    open(os.path.join(OUT, 'timeia.html'), 'w').write(h)
    # endereço digitado errado: mostra um caminho de volta em vez do erro do GitHub
    open(os.path.join(OUT, '404.html'), 'w').write(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex"><title>Página não encontrada · Time de Marketing IA</title>{icones("time")}<link rel="stylesheet" href="/estilo.css?v={V}"></head><body class="time"><main style="min-height:100vh;display:grid;place-content:center;justify-items:center;gap:20px;text-align:center;padding:24px"><h1 style="font-size:32px;line-height:1.15">Página não encontrada</h1><p style="color:var(--mut)">Confira o endereço ou volte para o início.</p><a class="b" href="/timeia">Conhecer o Time de Marketing IA</a></main></body></html>''')
    # a raiz leva para a página do time
    open(os.path.join(OUT, 'index.html'), 'w').write(f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Time de Marketing IA</title><meta property="og:title" content="Time de Marketing IA · uma agência de marketing inteira trabalhando para a sua marca"><meta property="og:description" content="Social media, editor de vídeo, estrategista de anúncios, analista de tendências e editor de fotos com IA."><meta property="og:image" content="{BASE}img/time-og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="{BASE}timeia"><meta property="og:type" content="website">{icones("time")}<link rel="canonical" href="{BASE}timeia"><meta http-equiv="refresh" content="0; url=timeia"><script>location.replace("timeia"+location.search+location.hash)</script></head><body><a href="timeia">Time de Marketing IA</a></body></html>')

P_CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.2 4.2L19 7"/></svg>'
P_X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>'
index()
print('index ok')

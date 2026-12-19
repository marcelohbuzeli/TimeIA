"""Gera img/time-og.jpg, o banner que aparece ao enviar o link do Time: python3 banner.py (usa o Chrome)."""
import os, re, subprocess, tempfile
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__))
CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
src = open(os.path.join(OUT, 'gerar.py')).read()
raiz = re.search(r':root\{.*?\n\}', open(os.path.join(OUT, 'estilo.css')).read(), re.S)[0]
L = {c: re.search(r"^    %s='(<svg.*?</svg>)'" % c, src, re.M)[1] for c in ('time', 'social', 'editor', 'farol', 'radar', 'revelar')}
NOME = dict(social='Social media', editor='Editor de vídeo', farol='Anúncios', radar='Tendências', revelar='Editor de fotos')
itens = ''.join(f'<div style="color:var(--c-{c})">{L[c]}<span>{n}</span></div>' for c, n in NOME.items())
H = f'''<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600&display=block"><style>{raiz}
*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;background:var(--bg);color:var(--fg);font-family:"Inter Tight",sans-serif;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;overflow:hidden}}
.l{{display:flex;align-items:center;gap:16px;font-size:34px;font-weight:600;letter-spacing:-.03em}}.l svg{{width:50px}}
h1{{font-size:80px;line-height:1.04;font-weight:600;letter-spacing:-.045em;margin:44px 0 56px}}h1 span{{display:block;color:#9a978f}}
.i{{display:flex;gap:46px}}.i div{{display:flex;flex-direction:column;align-items:center;gap:14px;width:160px}}.i svg{{width:54px;height:54px}}.i span{{color:var(--fg);font-size:23px;font-weight:500;white-space:nowrap}}
</style><div class="l">{L["time"]}Time de Marketing IA</div><h1>Uma agência inteira<span>trabalhando para a sua marca.</span></h1><div class="i">{itens}</div>'''
with tempfile.TemporaryDirectory() as d:
    h, o = os.path.join(d, 'b.html'), os.path.join(d, 'o.png')
    open(h, 'w').write(H)
    subprocess.run([CH, '--headless=new', '--disable-gpu', f'--user-data-dir={d}/p', '--hide-scrollbars', '--force-device-scale-factor=2', '--virtual-time-budget=8000',
                    '--window-size=1200,800', f'--screenshot={o}', 'file://' + h], check=True, capture_output=True, timeout=90)
    Image.open(o).convert('RGB').crop((0, 0, 2400, 1260)).resize((1200, 630), Image.LANCZOS).save(os.path.join(OUT, 'img/time-og.jpg'), quality=90, optimize=True)
print('banner ok')

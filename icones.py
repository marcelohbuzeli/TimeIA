"""Gera os favicons em ico/ a partir dos logos do gerar.py: python3 icones.py (usa o Chrome para rasterizar)."""
import os, re, subprocess, tempfile
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__))
CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
src = open(os.path.join(OUT, 'gerar.py')).read()
css = open(os.path.join(OUT, 'estilo.css')).read()
COR = dict(re.findall(r'--c-(\w+):(#\w+)', css))
BG = {'time': '#0c0c0b', **{c: re.search(r'body\.%s\{--bg:(#\w+)' % c, css)[1] for c in ('social', 'farol', 'radar', 'revelar')}}
os.makedirs(os.path.join(OUT, 'ico'), exist_ok=True)

def svg(cls, rx, esc):
    s = re.search(r"^    %s='(<svg.*?</svg>)'" % cls, src, re.M)[1]
    attrs, dentro = re.match(r'<svg viewBox="0 0 32 32" aria-hidden="true"([^>]*)>(.*)</svg>', s).groups()
    d = re.sub(r'var\(--c-(\w+)\)', lambda m: COR[m[1]], dentro).replace('var(--bg)', BG[cls])
    t = 16 * (1 - esc)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" color="{COR.get(cls, "#fff")}">'
            f'<rect width="32" height="32" rx="{rx}" fill="{BG[cls]}"/><g{attrs} transform="translate({t:.2f} {t:.2f}) scale({esc})">{d}</g></svg>')

def png(s, arq, tam):
    with tempfile.TemporaryDirectory() as d:
        h = os.path.join(d, 'i.html'); o = os.path.join(d, 'o.png')
        open(h, 'w').write(f'<style>html,body{{margin:0;background:transparent}}svg{{display:block;width:512px;height:512px}}</style>{s}')
        subprocess.run([CH, '--headless=new', '--disable-gpu', f'--user-data-dir={d}/p', '--hide-scrollbars', '--default-background-color=00000000',
                        '--window-size=512,512', f'--screenshot={o}', 'file://' + h], check=True, capture_output=True, timeout=60)
        im = Image.open(o).convert('RGBA').crop((0, 0, 512, 512))
        im.resize((tam, tam), Image.LANCZOS).save(arq)

for c in BG:
    p = os.path.join(OUT, 'ico', c)
    open(p + '.svg', 'w').write(svg(c, 7, .8))
    png(svg(c, 7, .8), p + '-48.png', 48)
    png(svg(c, 0, .68), p + '-180.png', 180)
png(svg('time', 7, .8), os.path.join(OUT, '_t.png'), 256)
Image.open(os.path.join(OUT, '_t.png')).save(os.path.join(OUT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
os.remove(os.path.join(OUT, '_t.png'))
print('ícones ok')

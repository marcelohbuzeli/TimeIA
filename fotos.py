# Baixa as fotos do Unsplash (licença livre), aplica o tratamento de cor de cada marca e salva em ~/TimeIA/img.
import os, numpy as np
from PIL import Image, ImageOps
RAW = os.path.dirname(os.path.abspath(__file__)) + '/raw'
os.makedirs(RAW, exist_ok=True)
OUT = os.path.expanduser('~/TimeIA/img')
SRC = {
    'farol':      ('photo-1536125434175-6c5657605fb0', '#0a1426'),
    'farol2':     ('photo-1610027460554-7435fc43e2a9', '#0a1426'),
    'social':     ('photo-1673767298248-b128f17f89af', '#1c0d16'),
    'social2':    ('photo-1562147458-0c12e8d29f50', '#1c0d16'),
    'radar':      ('photo-1630713815198-17ff8a8a7103', '#0b1006'),
    'radar2':     ('photo-1672841852639-9e758334c690', '#0b1006'),
    'revelar':    ('photo-1641499303047-5f1c5cd5b305', '#170d08'),
    'revelar2':   ('photo-1595406236320-a9aa2a54a00e', '#170d08'),
    'revelar_ba': ('photo-1636972708846-7988b903a53c', None),
    'editor':     ('photo-1490810194309-344b3661ba39', '#120c1e'),
    'editor_tela':('photo-1574717024653-61fd2cf4d44d', None),
}
ESPELHAR = ('farol', 'radar', 'revelar')
SIZES = {'s': 640, 'm': 1280, 'l': 2200}

def grade(im, tint):
    a = np.asarray(im).astype(np.float32) / 255
    if tint:
        t = np.array([int(tint[i:i+2], 16) for i in (1, 3, 5)], np.float32) / 255
        lum = (a @ np.array([.2126, .7152, .0722], np.float32))[..., None]
        w = (1 - lum) ** 2 * 0.45          # tinge as sombras com a cor de fundo da marca
        a = a + (t - a) * w
        a = a ** 1.06                        # um pouco mais de contraste nas sombras
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))

for k, (pid, tint) in SRC.items():
    raw = f'{RAW}/{pid}.jpg'
    if not os.path.exists(raw):
        url = f'https://images.unsplash.com/{pid}?w=2400&q=90&fm=jpg'
        import subprocess; subprocess.run(['curl', '-sfL', '-o', raw, url], check=True)
    im = Image.open(raw).convert('RGB')
    im = grade(im, tint)
    if k in ESPELHAR: im = ImageOps.mirror(im)   # tira o assunto de trás da tela do produto
    for s, w in SIZES.items():
        if s == 'l' and k in ('revelar_ba', 'editor_tela', 'social2', 'farol2', 'radar2', 'revelar2'): continue
        x = im.copy(); x.thumbnail((w, w * 2), Image.LANCZOS)
        x.save(f'{OUT}/{k}-{s}.webp', 'WEBP', quality=78, method=6)
    print(k, im.size)

# Imagem de compartilhamento (WhatsApp/Instagram), 1200x630 em JPG.
for k in ('farol', 'social', 'radar', 'revelar', 'editor'):
    im = Image.open(f'{OUT}/{k}-l.webp').convert('RGB')
    ImageOps.fit(im, (1200, 630), Image.LANCZOS).save(f'{OUT}/{k}-og.jpg', 'JPEG', quality=82, optimize=True, progressive=True)
print('og ok')

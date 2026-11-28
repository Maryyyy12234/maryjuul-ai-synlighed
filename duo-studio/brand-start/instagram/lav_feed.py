"""Laver DUO STUDIOs første 9 Instagram-opslag (1080×1350, 4:5) med originale billeder og logo.
Kør fra duo-studio/: python3 brand-start/instagram/lav_feed.py"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
D = os.path.abspath(os.path.join(ROOT, '..', '..'))
A = os.path.join(D, 'assets')
F = os.path.join(D, 'video', 'node_modules', '@fontsource', 'archivo', 'files')
OUT = os.path.join(ROOT, 'feed')
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350
DAY, NIGHT, WINE, CREAM, INK, MUTE = (239, 228, 215), (23, 18, 17), (101, 22, 38), (243, 237, 229), (23, 20, 19), (104, 98, 93)
font = lambda w, s: ImageFont.truetype(os.path.join(F, f'archivo-latin-{w}-normal.woff'), s)

_lg = Image.open(os.path.join(A, 'logo.png')).convert('RGBA')
_lg = _lg.crop(_lg.split()[3].getbbox())


def logo(color, w):
    h = round(_lg.height * w / _lg.width)
    o = Image.new('RGBA', _lg.size, color + (0,)); o.putalpha(_lg.split()[3])
    return o.resize((w, h), Image.LANCZOS)


def photo(k):
    p = os.path.join(A, k + ('-hd' if os.path.exists(os.path.join(A, k + '-hd.jpg')) else '') + '.jpg')
    return Image.open(p).convert('RGB')


def fit(im, w, h, pos=(0.5, 0.5)):
    """Fyld w×h (cover) med valgt fokuspunkt."""
    s = max(w / im.width, h / im.height); r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = round((r.width - w) * pos[0]); y = round((r.height - h) * pos[1])
    return r.crop((x, y, x + w, y + h))


def contain(im, w, h):
    s = min(w / im.width, h / im.height); return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)


def text(d, xy, s, f, fill, anchor='la', spacing=0):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, spacing=spacing)


def small_logo(im, color, pos='br'):
    L = logo(color, 150); x = W - 60 - L.width if pos == 'br' else 60; im.paste(L, (x, H - 60 - L.height), L)


def save(im, n, name):
    im.save(os.path.join(OUT, f'{n:02d}-{name}.jpg'), quality=94)


# 1 · Logo / brand-intro (vinrød)
im = Image.new('RGB', (W, H), WINE); L = logo(CREAM, 760); im.paste(L, ((W - L.width) // 2, (H - L.height) // 2 - 40), L)
d = ImageDraw.Draw(im); text(d, (W // 2, H - 150), 'TO SIDER. SAMME DIG.', font(500, 30), CREAM, 'ma')
save(im, 1, 'logo')

# 2 · "To sider. Samme dig." – Dag / Aften
im = Image.new('RGB', (W, H), NIGHT); d = ImageDraw.Draw(im); d.rectangle([0, 0, W // 2 - 1, H], fill=DAY)
for k, x0, c in [('penny-l1-model', 0, INK), ('noir-m2', W // 2, CREAM)]:
    p = contain(photo(k), W // 2 - 70, 900); im.paste(p, (x0 + (W // 2 - p.width) // 2, H - 110 - p.height))
text(d, (W // 2 - 30, 150), 'To sider.', font(400, 84), INK, 'ra'); text(d, (W // 2 + 30, 150), 'Samme dig.', font(400, 84), CREAM, 'la')
text(d, (60, H - 70), 'DAG · PENNY', font(500, 24), INK); text(d, (W - 60, H - 70), 'AFTEN · NOIR', font(500, 24), CREAM, 'ra')
save(im, 2, 'to-sider')

# 3 · Aften – Noir (helt look)
im = Image.new('RGB', (W, H), NIGHT); p = contain(photo('noir-m1'), 740, 1080); im.paste(p, ((W - p.width) // 2, 60))
d = ImageDraw.Draw(im); text(d, (60, H - 190), 'Aften', font(400, 64), CREAM); text(d, (60, H - 60), 'NOIR · ALMA, FREJA, CLEO', font(500, 22), (163, 156, 149))
small_logo(im, CREAM); save(im, 3, 'aften-noir')

# 4 · Detalje – tre sløjfer (Holly)
im = fit(photo('holly-d-bows-wine'), W, H); d = ImageDraw.Draw(im)
d.rectangle([60, H - 140, 420, H - 70], fill=CREAM); text(d, (240, H - 105), 'TRE SLØJFER', font(500, 28), INK, 'mm')
save(im, 4, 'detalje-sloejfer')

# 5 · Spørgsmål – "Dag eller Aften?"
im = Image.new('RGB', (W, H), DAY); d = ImageDraw.Draw(im)
text(d, (60, 120), 'Hvilken side', font(400, 110), INK); text(d, (60, 240), 'er du?', font(400, 110), INK)
d.rectangle([60, 520, W // 2 - 20, 1050], fill=CREAM); d.rectangle([W // 2 + 20, 520, W - 60, 1050], fill=NIGHT)
text(d, ((60 + W // 2 - 20) // 2, 785), 'DAG', font(500, 64), INK, 'mm'); text(d, ((W // 2 + 20 + W - 60) // 2, 785), 'AFTEN', font(500, 64), CREAM, 'mm')
text(d, (60, 1130), 'Svar i kommentarerne.', font(400, 36), MUTE); small_logo(im, WINE); save(im, 5, 'dag-eller-aften')

# 6 · Dag – Penny (helt look)
im = Image.new('RGB', (W, H), DAY); p = contain(photo('penny-l1-model'), 740, 1080); im.paste(p, ((W - p.width) // 2, 60))
d = ImageDraw.Draw(im); text(d, (60, H - 190), 'Dag', font(400, 64), INK); text(d, (60, H - 60), 'PENNY · EVERYWHERE', font(500, 22), MUTE)
small_logo(im, WINE); save(im, 6, 'dag-penny')

# 7 · Detalje – blonde (Noir)
im = fit(photo('freja-lace'), W, H, (0.35, 0.5)); d = ImageDraw.Draw(im)
d.rectangle([60, H - 140, 340, H - 70], fill=CREAM); text(d, (200, H - 105), 'BLONDE', font(500, 28), INK, 'mm')
save(im, 7, 'detalje-blonde')

# 8 · Holly – feminin street
im = Image.new('RGB', (W, H), DAY); p = contain(photo('holly-wine'), 740, 1080); im.paste(p, ((W - p.width) // 2, 60))
d = ImageDraw.Draw(im); text(d, (60, H - 190), 'Holly', font(400, 64), INK); text(d, (60, H - 60), 'CHERRY WINE · SOFT WHITE · POWDER BLUE', font(500, 22), MUTE)
small_logo(im, WINE); save(im, 8, 'holly')

# 9 · Lookbook – tre kollektioner
im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im); text(d, (60, 90), 'Tre kollektioner.', font(400, 72), INK); text(d, (60, 175), 'Én garderobe.', font(400, 72), MUTE)
for i, (k, n) in enumerate([('noir-m2', 'Noir'), ('penny-l3-model', 'Penny'), ('holly-blue', 'Holly')]):
    p = fit(photo(k), 300, 450, (0.5, 0.1)); x = 60 + i * 330; y = 420 + (90 if i == 1 else 0); im.paste(p, (x, y))
    text(d, (x, y + 475), n, font(400, 40), INK)
small_logo(im, WINE); save(im, 9, 'lookbook')

# Feed-forhåndsvisning (sådan ser profilen ud: nyeste øverst til venstre)
files = sorted(os.listdir(OUT)); order = list(reversed([f for f in files if f[:2].isdigit()]))
g = Image.new('RGB', (3 * 360 + 8, 3 * 450 + 8), (255, 255, 255))
for i, f in enumerate(order[:9]):
    t = Image.open(os.path.join(OUT, f)).resize((356, 445), Image.LANCZOS); g.paste(t, ((i % 3) * 362 + 2, (i // 3) * 452 + 2))
g.save(os.path.join(ROOT, 'feed-forhaandsvisning.jpg'), quality=90)
print('ok', len(order))

"""DUO STUDIO – 'drop'-opslag inspireret af ejerens Pinterest-referencer (mosaik-kampagne, kalender-collage,
farvekort, stor fed tekst). Kun originale DUO-billeder og -logo. Kør fra duo-studio/: python3 brand-start/instagram/lav_drop.py"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

R = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(os.path.join(R, '..', '..')); A = os.path.join(D, 'assets')
FD, CUT, OUT = os.path.join(R, 'fonts'), os.path.join(R, 'udklip'), os.path.join(R, 'drop')
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1350
WINE, WINE2, CREAM, PAPER, TAUPE, INK, BUTTER, NIGHT = (101, 22, 38), (122, 34, 50), (243, 237, 229), (240, 235, 226), (196, 180, 166), (23, 20, 19), (240, 214, 120), (20, 16, 15)
f = lambda w, s: ImageFont.truetype(os.path.join(FD, f'archivo-latin-{w}-normal.woff'), s)
hand = lambda s: ImageFont.truetype(os.path.join(FD, 'caveat-latin-700-normal.woff'), s)
_lg = Image.open(os.path.join(A, 'logo.png')).convert('RGBA'); _lg = _lg.crop(_lg.split()[3].getbbox())

def logo(color, w):
    o = Image.new('RGBA', _lg.size, color + (0,)); o.putalpha(_lg.split()[3]); return o.resize((w, round(_lg.height * w / _lg.width)), Image.LANCZOS)
def photo(k):
    p = os.path.join(A, k + ('-hd' if os.path.exists(os.path.join(A, k + '-hd.jpg')) else '') + '.jpg'); return Image.open(p).convert('RGB')
def cut(k, h=None, w=None, rot=0):
    im = Image.open(os.path.join(CUT, k + '.png'))
    s = (h / im.height) if h else (w / im.width); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    return im.rotate(rot, resample=Image.BICUBIC, expand=True) if rot else im
def shadow(layer, off=(14, 22), blur=18, op=90):
    a = layer.split()[3].point(lambda v: v * op // 255); sh = Image.new('RGBA', (layer.width + 80, layer.height + 80), (0, 0, 0, 0))
    m = Image.new('L', sh.size, 0); m.paste(a, (40 + off[0], 40 + off[1])); m = m.filter(ImageFilter.GaussianBlur(blur)); sh.putalpha(m)
    sh.paste(layer, (40, 40), layer); return sh
def put(im, layer, cx, cy, sh=True):
    L = shadow(layer) if sh else layer; im.paste(L, (round(cx - L.width / 2), round(cy - L.height / 2)), L)
def cover(src, w, h, pos=(.5, .5)):
    s = max(w / src.width, h / src.height); r = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
    x = round((r.width - w) * pos[0]); y = round((r.height - h) * pos[1]); return r.crop((x, y, x + w, y + h))
def grain(im, amt=6):
    a = np.asarray(im.convert('RGB')).astype(np.int16); n = np.random.default_rng(5).normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))
def save(im, n, name): grain(im, 4).save(os.path.join(OUT, f'{n:02d}-{name}.jpg'), quality=93)

# 1 · Kampagne-mosaik 3×3 (modeller + produkter på skiftende farveflader) med stor tekst
im = Image.new('RGB', (W, H), CREAM); cw, ch = 360, 450
cells = [('p', 'noir-m2', None), ('c', 'cleo-pair', CREAM), ('c', 'penny-everywhere-tee-front', TAUPE),
         ('p', 'penny-l1-model', None), ('t', None, WINE), ('c', 'holly-hoodie-wine-front', CREAM),
         ('p', 'holly-wine', None), ('c', 'alma-front', TAUPE), ('p', 'noir-m1', None)]
for i, (t, k, bg) in enumerate(cells):
    x, y = (i % 3) * cw, (i // 3) * ch
    if t == 'p': im.paste(cover(photo(k), cw, ch, (.5, .12)), (x, y))
    elif t == 't': im.paste(Image.new('RGB', (cw, ch), bg), (x, y))
    else:
        tile = Image.new('RGB', (cw, ch), bg); c = cut(k, h=ch * .78) if k != 'cleo-pair' else cut(k, w=cw * .82)
        if c.width > cw * .86: c = cut(k, w=cw * .86)
        put(tile, c, cw / 2, ch / 2 + 6); im.paste(tile, (x, y))
ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
L = logo(CREAM, 250); ov.paste(L, ((W - L.width) // 2, 520), L)
d.text((W // 2, 700), 'TO SIDER.', font=f(500, 40), fill=CREAM, anchor='mt'); d.text((W // 2, 748), 'SAMME DIG.', font=f(500, 40), fill=CREAM, anchor='mt')
im = Image.alpha_composite(im.convert('RGBA'), ov); save(im, 1, 'kampagne-mosaik')

# 2 · Kalender-collage "DECEMBER" (outfit-planlægger) over sløret Noir-baggrund
bg = cover(photo('noir-m1'), W, H, (.5, .3)).filter(ImageFilter.GaussianBlur(14)); bg = ImageEnhance.Brightness(bg).enhance(.55)
im = bg.convert('RGBA'); cal = Image.new('RGB', (900, 1080), PAPER); d = ImageDraw.Draw(cal)
d.text((450, 30), 'DECEMBER', font=f(900, 150), fill=INK, anchor='mt')
days = ['MAN', 'TIR', 'ONS', 'TOR', 'FRE', 'LØR', 'SØN']; gx, gy, cwd, chd = 20, 230, 123, 150
for i, t in enumerate(days): d.text((gx + i * cwd + cwd // 2, 200), t, font=f(700, 30), fill=INK, anchor='mm')
for r in range(6):
    for c in range(7):
        d.rectangle([gx + c * cwd, gy + r * chd, gx + (c + 1) * cwd, gy + (r + 1) * chd], outline=(196, 188, 176), width=2)
        date = r * 7 + c  # 1. dec 2026 er en tirsdag (kolonne 1)
        if 1 <= date <= 31: d.text((gx + c * cwd + 10, gy + r * chd + 8), str(date), font=f(500, 22), fill=(120, 112, 104))
cal = cal.rotate(-2, resample=Image.BICUBIC, expand=True, fillcolor=(0, 0, 0, 0)); cal = cal.convert('RGBA')
im.paste(shadow(cal, (10, 18), 22, 120), (round(W / 2 - cal.width / 2 - 40), 50), shadow(cal, (10, 18), 22, 120))
put(im, cut('penny-everywhere-tee-front', h=300, rot=6), 270, 610)
put(im, cut('penny-everywhere-pants-front', h=430, rot=-3), 300, 950)
put(im, cut('alma-front', h=330, rot=-5), 790, 640)
put(im, cut('freja-front', h=470, rot=4), 760, 1000)
put(im, cut('holly-hoodie-wine-front', h=300, rot=-7), 540, 820)
put(im, cut('cleo-pair', w=250, rot=8), 560, 1160)
d = ImageDraw.Draw(im)
d.text((W // 2, 1258), 'lør aften: noir  ·  søn: penny  ·  hjemme: holly', font=hand(50), fill=CREAM, anchor='mt')
save(im, 2, 'kalender-december')

# 3 · Farvekort – Cherry Wine (Holly)
im = Image.new('RGB', (W, H), WINE); im.paste(cover(photo('holly-wine'), 560, H, (.5, .1)), (0, 0))
card = Image.new('RGB', (420, 760), (250, 248, 244)); cd = ImageDraw.Draw(card); cd.rectangle([0, 0, 420, 470], fill=WINE)
cd.text((24, 500), 'DUO', font=f(800, 46), fill=INK); cd.text((24, 556), 'Cherry Wine', font=f(500, 36), fill=INK)
cd.text((24, 620), 'HEX  #651626', font=f(400, 24), fill=(90, 84, 80)); cd.text((24, 655), 'RGB  101 · 22 · 38', font=f(400, 24), fill=(90, 84, 80)); cd.text((24, 690), 'HOLLY · BOW HOODIE', font=f(400, 24), fill=(90, 84, 80))
put(im, card.convert('RGBA'), 810, 520); d = ImageDraw.Draw(im)
d.text((600, 1000), 'Farven vi', font=f(500, 56), fill=CREAM); d.text((600, 1068), 'bliver ved med', font=f(500, 56), fill=CREAM); d.text((600, 1136), 'at vende tilbage til.', font=f(500, 56), fill=CREAM)
L = logo(CREAM, 150); im.paste(L, (W - 60 - L.width, H - 60 - L.height), L); save(im, 3, 'farvekort-cherry-wine')

# 4 · "DET KOMMER." – stor tekst, produktet foran
im = Image.new('RGB', (W, H), WINE).convert('RGBA'); d = ImageDraw.Draw(im)
d.text((W // 2, 150), 'DET', font=f(900, 300), fill=CREAM, anchor='mt'); d.text((W // 2, 450), 'KOMMER.', font=f(900, 172), fill=CREAM, anchor='mt')
put(im, cut('holly-hoodie-wine-front', h=760), W / 2, 870)
d = ImageDraw.Draw(im); d.text((60, H - 80), 'HOLLY · BOW HOODIE', font=f(500, 26), fill=CREAM); L = logo(CREAM, 150); im.paste(L, (W - 60 - L.width, H - 60 - L.height), L)
save(im, 4, 'det-kommer')

# 5 · Noir "uden ord" – outfit bygget af udklip på næsten-sort
im = Image.new('RGB', (W, H), NIGHT).convert('RGBA')
put(im, cut('freja-front', h=900), W / 2 + 30, 820); put(im, cut('alma-front', h=560), W / 2 - 10, 470); put(im, cut('cleo-pair', w=330, rot=-4), 300, 1180)
d = ImageDraw.Draw(im); d.text((60, 70), 'skarp.', font=hand(110), fill=CREAM); d.text((60, 175), 'blød.', font=hand(110), fill=CREAM); d.text((60, 280), 'samme dig.', font=hand(110), fill=(200, 160, 168))
d.text((W - 60, H - 80), 'NOIR · ALMA · FREJA · CLEO', font=f(500, 24), fill=CREAM, anchor='ra'); save(im, 5, 'noir-uden-ord')

# 6 · Penny – butter yellow plakat
im = Image.new('RGB', (W, H), BUTTER).convert('RGBA'); d = ImageDraw.Draw(im)
for i, t in enumerate(['HJEMME.', 'UDE.', 'HELT DIG.']): d.text((60, 70 + i * 150), t, font=f(900, 150), fill=WINE)
put(im, cut('penny-everywhere-pants-front', h=820), 760, 900); put(im, cut('penny-everywhere-tee-front', h=470, rot=-6), 330, 840)
d = ImageDraw.Draw(im); d.text((60, H - 80), 'PENNY · EVERYWHERE', font=f(500, 26), fill=WINE); L = logo(WINE, 150); im.paste(L, (W - 60 - L.width, H - 60 - L.height), L)
save(im, 6, 'penny-hjemme-ude')


# 7 · Lifestyle – stolene ("lagt frem")
LS = os.path.join(D, 'assets', 'lifestyle'); BLUE = (150, 180, 196)
im = cover(Image.open(os.path.join(LS, 'stole-holly-penny.png')).convert('RGB'), W, H, (.97, .5)).convert('RGBA'); d = ImageDraw.Draw(im)
for i, t in enumerate(['LAGT', 'FREM.']): d.text((50, 50 + i * 165), t, font=f(900, 170), fill=CREAM)
d.text((60, 400), 'til i morgen', font=hand(78), fill=CREAM)
d.line([(300, 500), (390, 600), (430, 620)], fill=CREAM, width=5); d.line([(430, 620), (400, 590)], fill=CREAM, width=5); d.line([(430, 620), (392, 626)], fill=CREAM, width=5)
L = logo(CREAM, 150); im.paste(L, (W - 60 - L.width, 60), L); save(im, 7, 'lagt-frem')

# 8 · Lifestyle – stativet ("hvilken tager du?")
im = Image.new('RGB', (W, H), CREAM).convert('RGBA'); d = ImageDraw.Draw(im)
d.text((60, 70), 'HVILKEN', font=f(900, 150), fill=WINE); d.text((60, 225), 'TAGER DU?', font=f(900, 150), fill=WINE)
ph = Image.open(os.path.join(LS, 'stativ-holly-penny.png')).convert('RGB'); ph = ph.resize((W, round(ph.height * W / ph.width)), Image.LANCZOS)
py = 470; im.paste(ph, (0, py)); d = ImageDraw.Draw(im)
for n, x in [(1, 527), (2, 724), (3, 851), (4, 963)]:
    d.ellipse([x - 26, py + 20, x + 26, py + 72], fill=WINE); d.text((x, py + 46), str(n), font=f(800, 30), fill=CREAM, anchor='mm')
d.text((60, py + ph.height + 40), 'Skriv et tal i kommentarerne', font=hand(64), fill=INK)
L = logo(WINE, 150); im.paste(L, (W - 60 - L.width, H - 60 - L.height), L); save(im, 8, 'hvilken-tager-du')

# oversigt
fs = sorted(x for x in os.listdir(OUT) if x.endswith('.jpg')); g = Image.new('RGB', (3 * 362, -(-len(fs) // 3) * 452), (255, 255, 255))
for i, x in enumerate(fs): g.paste(Image.open(os.path.join(OUT, x)).resize((358, 448), Image.LANCZOS), ((i % 3) * 362 + 2, (i // 3) * 452 + 2))
g.save(os.path.join(R, 'drop-oversigt.jpg'), quality=90); print('ok', len(fs))

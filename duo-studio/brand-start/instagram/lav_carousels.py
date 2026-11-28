"""DUO STUDIO – lo-fi carousels (photo dump + styling-serie), inspireret af 2026-trends:
scrapbook, tape, håndskrift, pile, flash/korn, blanding af pænt og råt. Originale billeder og logo – intet AI-ændret tøj.
Kør fra duo-studio/: python3 brand-start/instagram/lav_carousels.py"""
import os, random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
import numpy as np

R = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(os.path.join(R, '..', '..')); A = os.path.join(D, 'assets')
FD = os.path.join(R, 'fonts'); W, H = 1080, 1350
PAPER, INK, WINE, CREAM, NIGHT, TAPE = (238, 231, 220), (28, 24, 22), (101, 22, 38), (243, 237, 229), (23, 18, 17), (226, 214, 190)
hand = lambda s, w=700: ImageFont.truetype(os.path.join(FD, f'caveat-latin-{w}-normal.woff'), s)
ui = lambda s, w=500: ImageFont.truetype(os.path.join(FD, f'archivo-latin-{w}-normal.woff'), s)
rnd = random.Random(7)

_lg = Image.open(os.path.join(A, 'logo.png')).convert('RGBA'); _lg = _lg.crop(_lg.split()[3].getbbox())
def logo(color, w):
    o = Image.new('RGBA', _lg.size, color + (0,)); o.putalpha(_lg.split()[3]); return o.resize((w, round(_lg.height * w / _lg.width)), Image.LANCZOS)
def photo(k):
    p = os.path.join(A, k + ('-hd' if os.path.exists(os.path.join(A, k + '-hd.jpg')) else '') + '.jpg'); return Image.open(p).convert('RGB')
def cover(im, w, h, pos=(.5, .5)):
    s = max(w / im.width, h / im.height); r = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = round((r.width - w) * pos[0]); y = round((r.height - h) * pos[1]); return r.crop((x, y, x + w, y + h))

def grain(im, amt=10):
    a = np.asarray(im).astype(np.int16); n = np.random.default_rng(3).normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))
def flash(im):
    """Flash-look: lidt mere kontrast, hårdere lys i midten, mørkere kanter."""
    im = ImageEnhance.Contrast(im).enhance(1.12); im = ImageEnhance.Color(im).enhance(1.05)
    w, h = im.size; y, x = np.ogrid[:h, :w]; d = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h * .45) / (h / 2)) ** 2)
    v = np.clip(1.12 - 0.42 * d ** 1.6, 0.55, 1.12)[..., None]; a = np.asarray(im).astype(float) * v
    return grain(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), 9)
def paper():
    im = Image.new('RGB', (W, H), PAPER); return grain(im, 6)

def polaroid(src, w, h, rot, caption=None, pos=(.5, .5), fl=False):
    p = cover(src, w, h, pos); p = flash(p) if fl else grain(p, 5)
    fr = Image.new('RGB', (w + 36, h + (110 if caption else 36)), (250, 248, 243)); fr.paste(p, (18, 18))
    if caption: ImageDraw.Draw(fr).text(((w + 36) // 2, h + 62), caption, font=hand(44), fill=INK, anchor='mm')
    fr = fr.convert('RGBA'); sh = Image.new('RGBA', (fr.width + 40, fr.height + 40), (0, 0, 0, 0))
    m = Image.new('L', sh.size, 0); ImageDraw.Draw(m).rectangle([22, 26, fr.width + 22, fr.height + 26], fill=70); m = m.filter(ImageFilter.GaussianBlur(12))
    sh.putalpha(m); sh.paste(fr, (20, 20), fr); return sh.rotate(rot, resample=Image.BICUBIC, expand=True)
def tape(im, cx, cy, w=170, rot=0):
    t = Image.new('RGBA', (w, 48), TAPE + (205,)); d = ImageDraw.Draw(t)
    for x in range(0, w, 7): d.line([(x, 0), (x, 3)], fill=(255, 255, 255, 60))
    t = t.rotate(rot, resample=Image.BICUBIC, expand=True); im.paste(t, (cx - t.width // 2, cy - t.height // 2), t)
def arrow(d, p0, p1, color=INK, width=5, bend=.25):
    (x0, y0), (x1, y1) = p0, p1; mx, my = (x0 + x1) / 2 - (y1 - y0) * bend, (y0 + y1) / 2 + (x1 - x0) * bend
    pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1) for t in [i / 30 for i in range(31)]]
    d.line(pts, fill=color, width=width, joint='curve'); ang = math.atan2(y1 - pts[-4][1], x1 - pts[-4][0])
    for s in (-0.5, 0.5): d.line([(x1, y1), (x1 - 34 * math.cos(ang + s), y1 - 34 * math.sin(ang + s))], fill=color, width=width)
def sticker(im, txt, cx, cy, bg=WINE, fg=CREAM, rot=-6, size=34):
    f = ui(size); tw = int(f.getlength(txt)); s = Image.new('RGBA', (tw + 56, size + 34), (0, 0, 0, 0))
    ImageDraw.Draw(s).rounded_rectangle([0, 0, s.width - 1, s.height - 1], radius=s.height // 2, fill=bg)
    ImageDraw.Draw(s).text((s.width // 2, s.height // 2), txt, font=f, fill=fg, anchor='mm'); s = s.rotate(rot, resample=Image.BICUBIC, expand=True)
    im.paste(s, (cx - s.width // 2, cy - s.height // 2), s)
def paste(im, layer, x, y): im.paste(layer, (x, y), layer)
def save(im, folder, n):
    os.makedirs(os.path.join(R, folder), exist_ok=True); im.convert('RGB').save(os.path.join(R, folder, f'{n:02d}.jpg'), quality=93)

# ============ CAROUSEL 1 · "DUO dump 01" (photo dump, 8 slides) ============
F1 = 'carousel-1-duo-dump'
# 1 cover – to polaroids, tape, håndskrift
im = paper(); d = ImageDraw.Draw(im)
paste(im, polaroid(photo('penny-l1-model'), 400, 560, 4, 'dag', (.5, .08)), 60, 230)
paste(im, polaroid(photo('noir-m2'), 400, 560, -5, 'aften', (.5, .08), fl=True), 560, 300)
tape(im, 270, 255, rot=-8); tape(im, 780, 318, rot=7)
d.text((70, 70), 'to sider.', font=hand(118), fill=INK); d.text((560, 1110), 'samme dig.', font=hand(118), fill=WINE)
paste(im, logo(INK, 150), 70, 1230); save(im, F1, 1)
# 2 – flash close-up af sløjferne + note
im = flash(cover(photo('holly-d-bows-wine'), W, H)); d = ImageDraw.Draw(im)
d.text((640, 120), '3 sløjfer.', font=hand(96), fill=CREAM); d.text((660, 215), 'ikke 4. ikke 2.', font=hand(64), fill=CREAM)
arrow(d, (700, 300), (590, 520), CREAM, 6); save(im, F1, 2)
# 3 – "prøve #1" screenshot-ramme med packshot
im = paper(); d = ImageDraw.Draw(im)
fr = Image.new('RGB', (900, 1000), (255, 255, 255)); fd = ImageDraw.Draw(fr); fd.rectangle([0, 0, 899, 56], fill=(242, 240, 236))
for i, c in enumerate([(236, 106, 94), (245, 191, 79), (98, 197, 84)]): fd.ellipse([22 + i * 30, 20, 38 + i * 30, 36], fill=c)
fd.text((450, 28), 'holly_bow_hoodie_FINAL_v3.jpg', font=ui(22, 400), fill=(120, 115, 110), anchor='mm')
fr.paste(cover(photo('holly-hoodie-wine-front'), 900, 944), (0, 56)); fr = fr.rotate(-2, resample=Image.BICUBIC, expand=True, fillcolor=PAPER)
im.paste(fr, (80, 120)); sticker(im, 'prøve #1', 820, 160, rot=8); d.text((80, 1180), 'fra skitse til hoodie.', font=hand(70), fill=INK); save(im, F1, 3)
# 4 – blonden, rå crop
im = flash(cover(photo('freja-lace'), W, H, (.3, .45))); d = ImageDraw.Draw(im)
d.text((560, 900), 'kun langs siden.', font=hand(80), fill=CREAM); d.text((580, 990), 'forsiden er glat.', font=hand(60), fill=CREAM)
arrow(d, (620, 880), (440, 660), CREAM, 6, -.3); save(im, F1, 4)
# 5 – garderoben (grid af polaroids)
im = paper(); d = ImageDraw.Draw(im); d.text((70, 60), 'garderoben indtil videre', font=hand(84), fill=INK)
for i, (k, cap) in enumerate([('alma-front', 'alma'), ('freja-front', 'freja'), ('cleo-pair', 'cleo'), ('penny-everywhere-tee-front', 'everywhere tee')]):
    x = 70 + (i % 2) * 480; y = 210 + (i // 2) * 560; paste(im, polaroid(photo(k), 380, 400, [-3, 4, 2, -4][i], cap), x, y)
tape(im, 270, 220, rot=-5); tape(im, 760, 225, rot=6); save(im, F1, 5)
# 6 – søndag (Penny Soft Fit)
im = grain(cover(photo('penny-l2-model'), W, H, (.5, .15)), 8); sticker(im, 'søndag', 220, 160, bg=CREAM, fg=INK, rot=-8, size=40)
d = ImageDraw.Draw(im); d.rectangle([50, 1165, 760, 1275], fill=CREAM); d.text((75, 1180), 'blød. rolig. stadig dig.', font=hand(76), fill=INK); save(im, F1, 6)
# 7 – fredag aften (Noir, flash)
im = flash(cover(photo('noir-m1'), W, H, (.5, .1))); sticker(im, 'fredag aften', 830, 170, rot=7, size=40)
ImageDraw.Draw(im).text((70, 1180), 'samme pige. anden side.', font=hand(76), fill=CREAM); save(im, F1, 7)
# 8 – spørgsmål med afkrydsning
im = paper(); d = ImageDraw.Draw(im); d.text((70, 140), 'hvilken side', font=hand(150), fill=INK); d.text((70, 300), 'er du i dag?', font=hand(150), fill=INK)
for i, t in enumerate(['dag', 'aften', 'begge (selvfølgelig)']):
    y = 620 + i * 170; d.rectangle([90, y, 160, y + 70], outline=INK, width=6); d.text((200, y + 35), t, font=hand(90), fill=INK, anchor='lm')
d.line([(100, 1000), (125, 1035), (175, 950)], fill=WINE, width=10); d.text((70, 1200), 'skriv i kommentarerne', font=hand(58), fill=WINE); arrow(d, (620, 1200), (660, 1290), WINE, 5, .3)
paste(im, logo(WINE, 150), W - 220, 1230); save(im, F1, 8)

# ============ CAROUSEL 2 · "DUO styler #1 – Freja 3 måder" (lærerig serie) ============
F2 = 'carousel-2-styler-freja'
def flatlay(items, title, note, bg=PAPER):
    im = grain(Image.new('RGB', (W, H), bg), 6); d = ImageDraw.Draw(im)
    for k, x, y, w, h, rot in items: paste(im, polaroid(photo(k), w, h, rot), x, y)
    d.text((70, 60), title, font=hand(100), fill=INK if bg == PAPER else CREAM); d.text((70, 1200), note, font=hand(60), fill=WINE if bg == PAPER else CREAM)
    return im, d
im = paper(); d = ImageDraw.Draw(im); d.text((70, 120), 'DUO styler #1', font=ui(40), fill=WINE); d.text((70, 200), 'freja', font=hand(220), fill=INK)
d.text((70, 430), '3 måder', font=hand(150), fill=INK); paste(im, polaroid(photo('freja-front'), 430, 620, 5), 560, 560); tape(im, 790, 590, rot=4)
d.text((70, 1220), 'swipe', font=hand(70), fill=WINE); arrow(d, (250, 1265), (420, 1255), WINE, 6, -.2); save(im, F2, 1)
im, d = flatlay([('penny-everywhere-tee-front', 80, 230, 430, 470, -4), ('freja-front', 560, 330, 420, 640, 3), ('cleo-pair', 140, 760, 360, 360, -2)], '1 · dag', 'tee + freja + cleo = nemt men ikke kedeligt'); save(im, F2, 2)
im, d = flatlay([('alma-front', 80, 230, 430, 520, -3), ('freja-front', 560, 300, 420, 640, 4), ('cleo-pair', 160, 800, 340, 340, 2)], '2 · aften', 'hele noir. ingen diskussion.', NIGHT); save(im, F2, 3)
im, d = flatlay([('holly-hoodie-wine-front', 80, 230, 440, 520, -4), ('freja-front', 560, 300, 420, 640, 3), ('penny-d-logo-chest', 170, 820, 300, 300, -6)], '3 · weekend', 'hoodie + blonde = vores yndlings'); save(im, F2, 4)
im = paper(); d = ImageDraw.Draw(im); d.text((70, 220), 'hvilken', font=hand(170), fill=INK); d.text((70, 400), 'ville du gå med?', font=hand(120), fill=INK)
d.text((70, 640), '1, 2 eller 3?', font=hand(140), fill=WINE); d.text((70, 900), 'gem den til næste gang', font=hand(70), fill=INK); d.text((70, 990), 'du står foran skabet.', font=hand(70), fill=INK)
paste(im, logo(WINE, 160), W - 230, 1220); save(im, F2, 5)
print('ok')

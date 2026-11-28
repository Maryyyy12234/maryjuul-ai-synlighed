"""Feed række 2: samme stil som 'LAGT FREM.' / 'OUTFIT VALGT.' (ægte-foto + stor tekst + håndskrift + logo)."""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(os.path.join(R, '..', '..')); LS = os.path.join(D, 'assets', 'lifestyle')
FD = os.path.join(R, 'fonts'); OUT = os.path.join(R, 'drop'); W, H = 1080, 1350
CREAM, WINE = (243, 237, 229), (101, 22, 38)
f = lambda w, s: ImageFont.truetype(os.path.join(FD, f'archivo-latin-{w}-normal.woff'), s)
hand = lambda s: ImageFont.truetype(os.path.join(FD, 'caveat-latin-700-normal.woff'), s)
_lg = Image.open(os.path.join(D, 'assets', 'logo.png')).convert('RGBA'); _lg = _lg.crop(_lg.split()[3].getbbox())
def logo(c, w):
    o = Image.new('RGBA', _lg.size, c + (0,)); o.putalpha(_lg.split()[3]); return o.resize((w, round(_lg.height * w / _lg.width)), Image.LANCZOS)
def cover(src, pos=(.5, .5)):
    s = max(W / src.width, H / src.height); r = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
    x = round((r.width - W) * pos[0]); y = round((r.height - H) * pos[1]); return r.crop((x, y, x + W, y + H)).convert('RGBA')
def write(im, items, shadow=True):
    """items: (xy, tekst, font, farve, anchor). Blød skygge bag lys tekst."""
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        for xy, t, fo, c, a in items:
            if c == CREAM: sd.text(xy, t, font=fo, fill=(30, 15, 8, 120), anchor=a)
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    for xy, t, fo, c, a in items: d.text(xy, t, font=fo, fill=c, anchor=a)
    return im
def arrow(im, pts, c, w=5):
    d = ImageDraw.Draw(im); d.line(pts, fill=c, width=w, joint='curve'); (x1, y1), (x2, y2) = pts[-2], pts[-1]
    import math; a = math.atan2(y2 - y1, x2 - x1)
    for da in (2.6, -2.6): d.line([(x2, y2), (x2 + 26 * math.cos(a + da), y2 + 26 * math.sin(a + da))], fill=c, width=w)
def mark(im, c=CREAM): L = logo(c, 150); im.paste(L, (W - 60 - L.width, 50), L); return im
def save(im, n, name): im.convert('RGB').save(os.path.join(OUT, f'{n:02d}-{name}.jpg'), quality=93); print(n, name)

# 10 · HVILKEN TAGER DU? – hele stativet nederst, væggen forlænget opad
ph = Image.open(os.path.join(LS, 'stativ-holly-penny.png')).convert('RGB'); ph = ph.resize((W, round(ph.height * W / ph.width)), Image.LANCZOS)
top = ph.crop((0, 0, W, 60)).resize((W, H - ph.height + 60), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6))
im = Image.new('RGB', (W, H)); im.paste(top, (0, 0)); py = H - ph.height
m = Image.linear_gradient('L').resize((W, 60)); im.paste(ph.crop((0, 0, W, 60)), (0, py), m); im.paste(ph.crop((0, 60, W, ph.height)), (0, py + 60)); im = im.convert('RGBA')
im = write(im, [((50, 70), 'HVILKEN', f(900, 150), CREAM, 'la'), ((50, 225), 'TAGER DU?', f(900, 150), CREAM, 'la'), ((60, 440), 'skriv et tal i kommentarerne', hand(60), WINE, 'la')])
d = ImageDraw.Draw(im); k = W / 1536
for n, x in [(1, 750), (2, 1030), (3, 1210), (4, 1370)]:
    cx, cy = round(x * k), py + round(60 * k)
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=WINE); d.text((cx, cy), str(n), font=f(800, 30), fill=CREAM, anchor='mm')
im = mark(im); save(im, 10, 'hvilken-tager-du-foto')

# 11 · AFTEN (Noir) – slør falsk tekst på mærke og sko
src = Image.open(os.path.join(LS, 'noir-aften-stol.png')).convert('RGB')
for box in [(430, 240, 510, 275), (360, 1170, 420, 1230), (460, 1120, 520, 1180)]:
    src.paste(src.crop(box).filter(ImageFilter.GaussianBlur(9)), box[:2])
im = cover(src, (.5, .5))
im = write(im, [((W - 50, 1150), 'AFTEN.', f(900, 170), CREAM, 'ra'), ((60, 110), 'dag-mig sover', hand(70), WINE, 'la'), ((60, 185), 'allerede', hand(70), WINE, 'la')])
im = mark(im, WINE); save(im, 11, 'aften-noir')

# 12 · SØNDAG (Penny) – originalt DUO-logo på brystet af tee'en
src = Image.open(os.path.join(LS, 'penny-morgen-seng.png')).convert('RGBA')
L = logo(WINE, 120).rotate(-4, resample=Image.BICUBIC, expand=True); a = L.split()[3].point(lambda v: v * 88 // 100); L.putalpha(a)
src.paste(L, (480, 455), L)
im = cover(src.convert('RGB'), (.5, .5))
im = write(im, [((40, 1140), 'SØNDAG.', f(900, 150), WINE, 'la'), ((60, 50), 'ingen planer. kun det her', hand(64), WINE, 'la')], shadow=False)
im = mark(im, WINE); save(im, 12, 'soendag-penny')

g = Image.new('RGB', (3 * 362, 452), (255, 255, 255))
for i, n in enumerate(['10-hvilken-tager-du-foto', '11-aften-noir', '12-soendag-penny']):
    g.paste(Image.open(os.path.join(OUT, n + '.jpg')).resize((358, 448), Image.LANCZOS), (i * 362 + 2, 2))
g.save(os.path.join(R, 'feed-raekke-2.jpg'), quality=90)

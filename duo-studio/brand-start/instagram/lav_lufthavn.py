"""Opslag 9: lufthavns-fit (Holly Cherry Wine flat lay). Samme stil som 'LAGT FREM.'"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = os.path.dirname(os.path.abspath(__file__)); D = os.path.abspath(os.path.join(R, '..', '..'))
FD = os.path.join(R, 'fonts'); W, H = 1080, 1350; CREAM, WINE = (243, 237, 229), (101, 22, 38)
f = lambda w, s: ImageFont.truetype(os.path.join(FD, f'archivo-latin-{w}-normal.woff'), s)
hand = lambda s: ImageFont.truetype(os.path.join(FD, 'caveat-latin-700-normal.woff'), s)
src = Image.open(os.path.join(D, 'assets', 'lifestyle', 'flatlay-holly-wine.png')).convert('RGB')
s = max(W / src.width, H / src.height); src = src.resize((round(src.width * s), round(src.height * s)), Image.LANCZOS)
im = src.crop(((src.width - W) // 2, (src.height - H) // 2, (src.width - W) // 2 + W, (src.height - H) // 2 + H)).convert('RGBA')
# blød skygge bag teksten så den kan læses på træet
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
def txt(d, xy, t, font, fill, anchor='la'): d.text(xy, t, font=font, fill=fill, anchor=anchor)
for d, col in [(sd, (40, 20, 10, 110)), (None, None)]:
    if d is None: im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(im); col = CREAM
    txt(d, (W - 50, 1040), 'OUTFIT', f(900, 130), col, 'ra'); txt(d, (W - 50, 1170), 'VALGT.', f(900, 130), col, 'ra')
    txt(d, (735, 680), 'pas ikke fundet', hand(52), col, 'ma')
    for a, b in [((850, 700), (885, 660)), ((885, 660), (862, 666)), ((885, 660), (884, 684))]: d.line([a, b], fill=col, width=5)
d = ImageDraw.Draw(im)
for a, b in [((800, 668), (785, 640)), ((785, 640), (800, 610)), ((800, 610), (788, 626)), ((800, 610), (812, 628))]: pass
lg = Image.open(os.path.join(D, 'assets', 'logo.png')).convert('RGBA'); lg = lg.crop(lg.split()[3].getbbox())
o = Image.new('RGBA', lg.size, CREAM + (0,)); o.putalpha(lg.split()[3]); o = o.resize((150, round(lg.height * 150 / lg.width)), Image.LANCZOS)
im.paste(o, (W - 60 - o.width, 50), o)
im.convert('RGB').save(os.path.join(R, 'drop', '09-outfit-valgt.jpg'), quality=93); print('ok')

"""Klipper packshots fri fra den ensfarvede taupe-baggrund (farvenøgle + største sammenhængende område + blød kant)."""
import os, sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
R = os.path.dirname(os.path.abspath(__file__)); A = os.path.abspath(os.path.join(R, '..', '..', 'assets'))
def cut(k, tol=26):
    p = os.path.join(A, k + ('-hd' if os.path.exists(os.path.join(A, k + '-hd.jpg')) else '') + '.jpg')
    im = Image.open(p).convert('RGB'); a = np.asarray(im).astype(float); h, w, _ = a.shape
    edge = np.concatenate([a[:8].reshape(-1, 3), a[-8:].reshape(-1, 3), a[:, :8].reshape(-1, 3), a[:, -8:].reshape(-1, 3)])
    # baggrunden har en blød gradient: brug afstand til nærmeste af mange kantfarver
    cols = edge[::max(1, len(edge) // 400)]
    dist = np.full((h, w), 1e9)
    for c in cols[::4]: dist = np.minimum(dist, np.sqrt(((a - c) ** 2).sum(2)))
    fg = dist > tol
    fg = ndimage.binary_closing(fg, iterations=3); fg = ndimage.binary_fill_holes(fg)
    lab, n = ndimage.label(fg)
    if n: sizes = ndimage.sum(fg, lab, range(1, n + 1)); keep = np.argsort(sizes)[::-1][:2]; fg = np.isin(lab, keep + 1) & (sizes[keep].max() > 0)
    fg = ndimage.binary_opening(fg, iterations=2)
    m = Image.fromarray((fg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.4))
    out = im.convert('RGBA'); out.putalpha(m); out = out.crop(m.getbbox()); out.save(os.path.join(R, 'udklip', k + '.png')); return out.size
for k in sys.argv[1:]: print(k, cut(k))

#!/usr/bin/env python3
"""Potong sheet ubin 8x6 (assets/sheets/<tema>.webp) menjadi 48 ubin per tema
di assets/themes2/<tema>/tile-00.webp .. tile-47.webp.

Sheet digenerate dengan garis kotak putih dan latar magenta. Pemotongan
mengikuti kotak sel, inset melewati garis, lalu latar magenta dihilangkan
dan sisa potongan tetangga di tepi dibersihkan.
Butuh: Pillow, numpy, scipy.
"""
import glob
import os

import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def key(im):
    a = np.asarray(im.convert("RGB")).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.minimum(r, b) - g
    alpha = np.where(m > 60, np.maximum(0, 255 - (m - 60) * 2.2), 255).astype(np.uint8)
    g2 = np.where(m > 60, np.maximum(g, np.minimum(r, b) - 40), g)
    return Image.fromarray(np.dstack([r, g2, b, alpha]).astype(np.uint8), "RGBA")


def clean(c):
    arr = np.asarray(c).copy()
    mask = arr[..., 3] > 40
    lab, n = ndimage.label(mask)
    if n <= 1:
        return c
    sizes = ndimage.sum(mask, lab, range(1, n + 1))
    biggest = 1 + int(np.argmax(sizes))
    h, w = mask.shape
    for i, s in enumerate(sizes, 1):
        if i == biggest:
            continue
        ys, xs = np.where(lab == i)
        touches = xs.min() <= 1 or ys.min() <= 1 or xs.max() >= w - 2 or ys.max() >= h - 2
        if touches or s < sizes.max() * 0.004:
            arr[lab == i, 3] = 0
    return Image.fromarray(arr, "RGBA")


def main():
    sheets = sorted(glob.glob(os.path.join(ROOT, "assets/sheets/*.webp")))
    for path in sheets:
        name = os.path.splitext(os.path.basename(path))[0]
        im = key(Image.open(path))
        w, h = im.size
        cw, ch = w // 8, h // 6
        out = os.path.join(ROOT, "assets/themes2", name)
        os.makedirs(out, exist_ok=True)
        for i in range(48):
            x0, y0 = (i % 8) * cw, (i // 8) * ch
            c = clean(im.crop((x0 + 9, y0 + 9, x0 + cw - 9, y0 + ch - 9)))
            bb = c.getbbox()
            c = c.crop(bb) if bb else Image.new("RGBA", (10, 10), (0, 0, 0, 0))
            c.thumbnail((148, 148), Image.LANCZOS)
            canvas = Image.new("RGBA", (192, 192), (0, 0, 0, 0))
            canvas.paste(c, ((192 - c.width) // 2, (192 - c.height) // 2), c)
            canvas.save(os.path.join(out, f"tile-{i:02d}.webp"), quality=84, method=4)
        print(name, "48 ubin")


if __name__ == "__main__":
    main()

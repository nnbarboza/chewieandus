# Convierte un dibujo suelto en insignia redonda como las de los juegos originales.
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
def insignia(im, dest, fondo, aro, L=400, esc=.78):
    im = im.convert('RGBA'); im = im.crop(im.getbbox())
    base = Image.new('RGBA', (L, L), (0, 0, 0, 0)); d = ImageDraw.Draw(base)
    a = int(L * .035); d.ellipse((a, a, L - a, L - a), fill=fondo, outline=aro, width=int(L * .035))
    m = int(L * esc); im.thumbnail((m, m), Image.LANCZOS)
    base.alpha_composite(im, ((L - im.width) // 2, (L - im.height) // 2))
    base.save(dest, quality=88)
def recorte(src, caja, umbral=246):
    im = np.array(Image.open(src).convert('RGB').crop(caja)).astype(int)
    import cv2
    h, w = im.shape[:2]; fill = ((im.min(axis=2) > umbral).astype(np.uint8)) * 255; mask = np.zeros((h+2, w+2), np.uint8)
    for x in range(0, w, 4):
        for y in (0, h-1):
            if fill[y, x] == 255: cv2.floodFill(fill, mask, (x, y), 128)
    for y in range(0, h, 4):
        for x in (0, w-1):
            if fill[y, x] == 255: cv2.floodFill(fill, mask, (x, y), 128)
    al = cv2.GaussianBlur(np.where(fill == 128, 0, 255).astype(np.uint8), (3, 3), 0)
    return Image.fromarray(np.dstack([im.astype(np.uint8), al]), 'RGBA')

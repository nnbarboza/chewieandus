# Recorta una lámina 3x3 (o 2x2) de ChatGPT en piezas .webp con fondo transparente.
# Uso: python3 tools/cortar.py lamina.png 3 destino/nombre1 destino/nombre2 ...  ('-' = saltar celda)
import sys, numpy as np, cv2
from PIL import Image
def cortar(src, n, nombres, lado=420, transparente=True):
    im = np.array(Image.open(src).convert('RGB')); H, W = im.shape[:2]
    for k, nom in enumerate(nombres):
        if nom == '-': continue
        r, c = divmod(k, n)
        cell = im[r*H//n:(r+1)*H//n, c*W//n:(c+1)*W//n].copy(); h, w = cell.shape[:2]
        alpha = np.full((h, w), 255, np.uint8)
        if transparente:
            fill = ((cell.min(axis=2) > 232).astype(np.uint8)) * 255
            mask = np.zeros((h+2, w+2), np.uint8)
            for x in range(0, w, 8):
                for y in (0, h-1):
                    if fill[y, x] == 255: cv2.floodFill(fill, mask, (x, y), 128)
            for y in range(0, h, 8):
                for x in (0, w-1):
                    if fill[y, x] == 255: cv2.floodFill(fill, mask, (x, y), 128)
            alpha = np.where(fill == 128, 0, 255).astype(np.uint8)
            # quitar motas sueltas
            nl, lab, st, _ = cv2.connectedComponentsWithStats((alpha > 0).astype(np.uint8))
            mayor = 1 + int(st[1:, cv2.CC_STAT_AREA].argmax()) if nl > 1 else 0
            for i in range(1, nl):
                x0, y0, ww, hh, area = st[i]
                if i != mayor and (x0 == 0 or y0 == 0 or x0 + ww >= w or y0 + hh >= h): alpha[lab == i] = 0; continue  # trozo de la viñeta vecina
                borde = x0 == 0 or y0 == 0 or x0 + ww >= w or y0 + hh >= h
                if area < 120 or (borde and (ww < w * .08 or hh < h * .08)): alpha[lab == i] = 0  # motas y trozos de la viñeta vecina
            alpha = cv2.GaussianBlur(alpha, (3, 3), 0)
        o = Image.fromarray(np.dstack([cell, alpha]), 'RGBA'); o = o.crop(o.getbbox())
        o.thumbnail((lado, lado), Image.LANCZOS); o.save(nom + '.webp', quality=84)
        print(nom, o.size)
if __name__ == '__main__':
    cortar(sys.argv[1], int(sys.argv[2]), sys.argv[3:])

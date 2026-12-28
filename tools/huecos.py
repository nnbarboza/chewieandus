# Vuelve transparentes los huecos blancos encerrados (entre radios, peldaños, cuerdas) que el recorte por borde no alcanza.
import sys, cv2, numpy as np
from PIL import Image
def huecos(path, umbral=238, area_min=120, guardar=True):
    im = np.array(Image.open(path).convert('RGBA')); rgb, a = im[:, :, :3], im[:, :, 3]
    blanco = ((rgb.min(axis=2) >= umbral) & (a > 200)).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(blanco, 8)
    quitar = np.zeros_like(blanco)
    for i in range(1, n):
        if st[i, 4] >= area_min: quitar[lab == i] = 1
    tot = int(quitar.sum())
    if tot and guardar:
        quitar = cv2.dilate(quitar, np.ones((3, 3), np.uint8))   # come el halo claro del borde
        a2 = np.where(quitar > 0, 0, a).astype(np.uint8)
        a2 = np.minimum(a2.astype(int), cv2.GaussianBlur(a2, (3, 3), 0).astype(int) + 40).clip(0, 255).astype(np.uint8)
        im[:, :, 3] = a2; Image.fromarray(im).save(path, quality=88)
    return tot
if __name__ == '__main__':
    for p in sys.argv[1:]: print(p, huecos(p, guardar=False))

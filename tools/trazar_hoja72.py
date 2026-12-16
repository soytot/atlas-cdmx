"""Traza el borde de Nueva Colonia Agricola y Colonia del Sol en la hoja 72 y lo guarda en work/trazo72.json (lon, lat).
Uso: python3 tools/trazar_hoja72.py "<imagen hoja 72>" <carpeta salida>
Nueva Colonia Agricola: franja de manzanas angostas entre la via del Ferrocarril de Cuernavaca y el Canal Magdalena; el borde es
un paralelogramo a mano sobre la hoja (coordenadas de pixel), recortado a las manzanas dibujadas.
Colonia del Sol: lotes del bloque rotulado, al norte del canal; borde = casco cerrado de los trazos oscuros dentro de una ventana a mano, sin cuadricula."""
import sys, os, json, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from georef_carta import Hoja
img, out = sys.argv[1], sys.argv[2]
P = np.array(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoja72_cruces.json'))))
H = Hoja(P, 487000, 2155000)
g = cv2.imread(img, cv2.IMREAD_GRAYSCALE); dark = (g < 110).astype(np.uint8)
S = 0.25
# quitar la cuadricula
grid = np.zeros_like(dark)
for i in range(P.shape[0]):
    cv2.polylines(grid, [P[i].astype(np.int32)], False, 1, 13)
for j in range(P.shape[1]):
    cv2.polylines(grid, [P[:, j].astype(np.int32)], False, 1, 13)
d = dark.copy(); d[grid > 0] = 0
res = {}
# --- Colonia del Sol (ventana en pixeles de la imagen completa)
win = np.array([(395,30),(1010,175),(1010,330),(920,430),(340,285)], float)*2.5 + [5000, 5300]
m = np.zeros_like(dark); cv2.fillPoly(m, [win.astype(np.int32)], 1)
x = (d*m)
x = (cv2.resize(x.astype(np.uint8)*255, None, fx=S, fy=S, interpolation=cv2.INTER_AREA) > 12).astype(np.uint8)
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61))
cl = cv2.morphologyEx(x, cv2.MORPH_CLOSE, k)
cnts, _ = cv2.findContours(cl, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
c = max(cnts, key=cv2.contourArea)
res['sol_pix'] = (cv2.approxPolyDP(c, 3, True)[:, 0, :]/S).tolist()
# --- Nueva Colonia Agricola (paralelogramo a mano, coordenadas de la ventana de revision)
nca = np.array([(480,585),(1255,1030),(1240,1068),(470,1000)], float)/0.57 + [2000, 5800]
res['nca_pix'] = nca.tolist()
for k_, v in list(res.items()):
    res[k_.replace('_pix', '')] = [list(H.pix_to_lonlat(px, py)) for px, py in v]
json.dump(res, open(os.path.join(out, 'trazo72.json'), 'w'))
print({k_: len(v) for k_, v in res.items()})

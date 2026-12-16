"""Detecta la cuadricula de la hoja 72 (Villa de Guadalupe, 1951) y guarda sus 14 x 13 cruces (pixel) en tools/hoja72_cruces.json.
Uso: python3 tools/cruces_hoja72.py "<imagen hoja 72>"
Eastings 487 a 500 km (izq. a der., orden normal en esta hoja), northings 2155 a 2143 km (arriba a abajo).
Las verticales se inclinan unos 0.003 px por px; se ajustan en dos pasadas (ventana ancha, luego estrecha con esa pendiente)."""
import sys, json, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from georef_carta import fit_lines, crossings
g = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE); dark = (g < 110).astype(np.uint8)
xs = [1118+631.0*i for i in range(14)]
ys = [1818+633.0*j for j in range(13)]
v1 = fit_lines(dark, 'v', xs, 1200, 10100, band=200, win=40)
v = fit_lines(dark, 'v', [a for a, _, _, _ in v1], 1200, 10100, band=200, win=10, slope=0.0027)
h1 = fit_lines(dark, 'h', ys, 1200, 9800, band=200, win=45)
h = fit_lines(dark, 'h', [a for a, _, _, _ in h1], 1200, 9800, band=200, win=12, slope=0.0, tref=0)
print('v rms', [round(t[3], 2) for t in v]); print('h rms', [round(t[3], 2) for t in h])
P = crossings(v, h)
json.dump(P.round(2).tolist(), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoja72_cruces.json'), 'w'))

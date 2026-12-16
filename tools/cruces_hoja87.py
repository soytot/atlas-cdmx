"""Detecta la cuadricula de la hoja 87 (Tlalpan, 1952) y guarda sus 13 x 13 cruces (pixel) en tools/hoja87_cruces.json.
Uso: python3 tools/cruces_hoja87.py "<imagen hoja 87>"
Eastings 474 a 486 km (izq. a der.; los numeros grandes impresos estan invertidos, 486 a 474), northings 2141 a 2129 km (arriba a abajo; la línea 2142 queda fuera de esta rejilla)."""
import sys, json, os, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from georef_carta import fit_lines, crossings
g = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE); dark = (g < 110).astype(np.uint8)
xs = [1180,1809,2451,3084,3725,4364,4983,5616,6244,6868,7516,8136,8776]
ys = [1812,2442,3078,3727,4346,4983,5621,6242,6895,7524,8158,8796,9430]
v1 = fit_lines(dark, 'v', xs, 1300, 10000, band=200, win=40)
sv = float(np.median([b for _, b, _, _ in v1]))
v = fit_lines(dark, 'v', [a for a, _, _, _ in v1], 1300, 10000, band=200, win=10, slope=sv)
h1 = fit_lines(dark, 'h', ys, 1200, 9800, band=200, win=45)
sh = float(np.median([b for _, b, _, _ in h1]))
h = fit_lines(dark, 'h', [a for a, _, _, _ in h1], 1200, 9800, band=200, win=12, slope=sh)
print('v rms', [round(t[3], 2) for t in v]); print('h rms', [round(t[3], 2) for t in h])
P = crossings(v, h)
json.dump(P.round(2).tolist(), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoja87_cruces.json'), 'w'))

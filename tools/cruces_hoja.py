"""Detecta la cuadricula de la hoja 71 y guarda los 169 cruces (pixel) en tools/hoja71_cruces.json.
Uso: python3 tools/cruces_hoja.py "<imagen hoja 71>"   (posiciones aproximadas medidas con proyecciones de oscuros)"""
import sys, json, numpy as np, cv2, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from georef_carta import fit_lines, crossings
g = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE); dark = (g < 110).astype(np.uint8)
xs = [1134,1772,2408,3036,3672,4298,4931,5562,6199,6826,7456,8086,8712]   # E 474 a 486 km
ys = [1659,2291,2925,3561,4189,4819,5446,6084,6711,7359,7981,8627,9247]   # N 2155 a 2143 km
P = crossings(fit_lines(dark, 'v', xs, 1100, 9800), fit_lines(dark, 'h', ys, 1100, 9200))
json.dump(P.round(2).tolist(), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hoja71_cruces.json'), 'w'))

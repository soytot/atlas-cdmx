"""Georreferencia de una hoja de la Carta 1:25,000 (Comision Cartografica Militar) por su cuadricula UTM.
Detecta las lineas de la cuadricula, las ajusta como rectas y usa sus cruces (E, N enteros en km) para pasar
de pixel a UTM (Clarke 1866 zona 14) y de ahi a WGS84 (NAD27 a WGS84 de Mexico: -12, 130, 190).
Corrimiento medido contra las vias actuales: 38 m al oriente y 28 m al norte (publicado = hoja + corrimiento)."""
import numpy as np, cv2, json
from pyproj import CRS, Transformer
cv2.setNumThreads(2)
SHIFT_E, SHIFT_N = 38.0, 28.0
UTM27 = CRS.from_proj4("+proj=utm +zone=14 +ellps=clrk66 +towgs84=-12,130,190 +units=m +no_defs")
T_FWD = Transformer.from_crs("EPSG:4326", UTM27, always_xy=True)   # lon,lat -> E,N (NAD27)
T_INV = Transformer.from_crs(UTM27, "EPSG:4326", always_xy=True)

def fit_lines(dark, orient, approx, lo, hi, band=160, win=14, slope=0.0, tref=0.0):
    """approx: posicion aproximada de cada linea en t=tref; slope: pendiente previa (pixeles por pixel)."""
    out = []
    for p0 in approx:
        ts = []; ps = []
        for t0 in range(lo, hi - band, band // 2):
            p = int(round(p0 + slope*(t0 + band/2 - tref)))
            if orient == 'v':
                prof = dark[t0:t0+band, p-win:p+win+1].sum(0).astype(float)
            else:
                prof = dark[p-win:p+win+1, t0:t0+band].sum(1).astype(float)
            if prof.max() < band * 0.55: continue
            k = int(np.argmax(prof)); idx = np.arange(max(0, k-3), min(len(prof), k+4))
            c = (prof[idx]*idx).sum()/prof[idx].sum()
            ts.append(t0+band/2); ps.append(p-win+c)
        ts = np.array(ts); ps = np.array(ps); m = np.ones(len(ts), bool)
        for _ in range(4):
            A = np.vstack([np.ones(m.sum()), ts[m]]).T
            coef = np.linalg.lstsq(A, ps[m], rcond=None)[0]
            r = ps - (coef[0]+coef[1]*ts)
            s = max(1.0, 1.4826*np.median(np.abs(r[m]))); m = np.abs(r) < 3*s
        out.append((coef[0], coef[1], int(m.sum()), float(np.sqrt(np.mean(r[m]**2)))))
    return out

def crossings(vl, hl):
    P = np.zeros((len(vl), len(hl), 2))
    for i, (a, b, _, _) in enumerate(vl):
        for j, (c, d, _, _) in enumerate(hl):
            y = (c+d*a)/(1-d*b); P[i, j] = (a+b*y, y)
    return P

class Hoja:
    """E0, N_top: easting de la primera linea vertical (izq.) y northing de la primera horizontal (arriba), en metros."""
    def __init__(self, P, E0, Ntop):
        self.P = P; self.E0 = E0; self.Ntop = Ntop
        self.ni, self.nj = P.shape[:2]
    def utm_to_pix(self, E, N):
        u = (E-self.E0)/1000.0; v = (self.Ntop-N)/1000.0
        i = int(np.clip(np.floor(u), 0, self.ni-2)); j = int(np.clip(np.floor(v), 0, self.nj-2))
        fu = u-i; fv = v-j
        p = (self.P[i,j]*(1-fu)*(1-fv) + self.P[i+1,j]*fu*(1-fv) + self.P[i,j+1]*(1-fu)*fv + self.P[i+1,j+1]*fu*fv)
        return p
    def lonlat_to_pix(self, lon, lat):
        E, N = T_FWD.transform(lon, lat)
        return self.utm_to_pix(E-SHIFT_E, N-SHIFT_N)
    def pix_to_lonlat(self, x, y):
        # busqueda inversa por Newton sobre la rejilla
        u0 = (x-self.P[0,0,0])/632.0; v0 = (y-self.P[0,0,1])/632.0
        E = self.E0+u0*1000; N = self.Ntop-v0*1000
        for _ in range(8):
            p = self.utm_to_pix(E, N); q = self.utm_to_pix(E+1, N); r = self.utm_to_pix(E, N+1)
            J = np.array([[q[0]-p[0], r[0]-p[0]], [q[1]-p[1], r[1]-p[1]]])
            d = np.linalg.solve(J, np.array([x, y])-p); E += d[0]; N += d[1]
        return T_INV.transform(E+SHIFT_E, N+SHIFT_N)

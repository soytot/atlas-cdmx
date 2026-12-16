import sys, json, numpy as np, cv2
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from georef_carta import *
IMG71=os.environ.get("HOJA71","1952 Carta 1-25000 hoja 71 Cd Mexico - Berkeley.jpg")  # imagen de la hoja 71 (no se publica)
_img=None
def img():
    global _img
    if _img is None: _img=cv2.imread(IMG71)
    return _img
def hoja():
    return Hoja(np.array(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hoja71_cruces.json')))),474000,2155000)
def render(segs, out, margin=250, scale=2, overlay=True, labels=None, maxside=2200, extra_pts=None):
    H=hoja(); im=img()
    pts=[]
    for s in segs:
        for lon,lat in s: pts.append(H.lonlat_to_pix(lon,lat))
    pts=np.array(pts); x0,y0=pts.min(0)-margin; x1,y1=pts.max(0)+margin
    x0,y0=int(max(0,x0)),int(max(0,y0)); x1,y1=int(min(im.shape[1],x1)),int(min(im.shape[0],y1))
    crop=im[y0:y1,x0:x1].copy()
    sc=min(scale, maxside/max(crop.shape[:2]))
    crop=cv2.resize(crop,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC)
    if overlay:
        ov=crop.copy()
        for k,s in enumerate(segs):
            p=np.array([H.lonlat_to_pix(lon,lat) for lon,lat in s]); p=((p-[x0,y0])*sc).astype(np.int32)
            col=(255,0,200) if labels is None else labels[k]
            cv2.polylines(ov,[p],False,col,1,cv2.LINE_AA)
        crop=cv2.addWeighted(ov,0.75,crop,0.25,0)
    cv2.imwrite(out,crop)
    return (x0,y0,sc,crop.shape)

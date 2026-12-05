# Benchmark of GraXpert 4 AI-path post-processing (code copied from background_extraction.py, Charon 2026-10-10)
import numpy as np, cv2, sys
def gk(sigma, truncate=4.0):
    r = int(truncate*sigma+0.5); return (2*r+1, 2*r+1)
H, W = 3194, 4788   # QHY600 bin 2 (bin 1 = x2 : memes resultats en fraction du champ)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
u, v = xx/W, yy/H
def model_pipeline(truebg_full, leak=None, smoothing=0.0):
    pad = 8
    s = cv2.resize(truebg_full, (240, 240), interpolation=cv2.INTER_LINEAR)
    if leak is not None: s = s + cv2.resize(leak, (240, 240), interpolation=cv2.INTER_AREA)
    s = np.pad(s, ((pad, pad), (pad, pad)), mode="edge")   # "IA parfaite" : renvoie le fond vu a 256 px
    if smoothing:
        sg = smoothing*20; s = cv2.GaussianBlur(s, gk(sg), sg, sg)
    s = s[pad:-pad, pad:-pad]
    s = cv2.GaussianBlur(s, gk(3.0), 3.0, 3.0)
    return cv2.resize(s, (W, H), interpolation=cv2.INTER_LINEAR)
cases = {
 "lineaire (pente 10 % du fond)":           0.10*u,
 "lueur de coin, largeur 30 % du champ":    0.10*np.exp(-((u**2+v**2)/(2*0.30**2))),
 "lueur locale (Lune, 10 % du champ)":      0.10*np.exp(-(((u-0.8)**2+(v-0.3)**2)/(2*0.10**2))),
 "bande de bord (3 % du champ)":            0.10*np.exp(-(u**2)/(2*0.03**2)),
}
S = [0.0, 0.1, 0.25, 0.5, 1.0]
print("RESTE APRES CORRECTION (IA parfaite), en % de l'amplitude du gradient : max | ecart-type")
print("cas".ljust(40) + "".join(f"s={s:<9}" for s in S))
for name, g in cases.items():
    g = g.astype(np.float32); amp = g.max()-g.min(); row = []
    for s in S:
        bg = model_pipeline(g, smoothing=s)
        r = g - bg; r -= r.mean()
        row.append(f"{100*np.abs(r).max()/amp:4.1f}|{100*r.std()/amp:3.1f}  ")
    print(name.ljust(40) + "".join(row))
print()
print("FUITE D'UN OBJET DANS LE MODELE (halo 5 % du champ vu a tort comme fond, amplitude 1)")
leak = np.exp(-(((u-0.5)**2+(v-0.5)**2)/(2*0.05**2))).astype(np.float32)
zero = np.zeros_like(leak)
for s in S:
    bg = model_pipeline(zero, leak=leak, smoothing=s)
    hole_peak = bg.max(); area = (bg > 0.05*hole_peak).mean()*100
    print(f"s={s:<5} trou creuse au centre : {100*hole_peak:5.1f} % du halo ; zone touchee : {area:5.1f} % de l'image")
print()
print("TAILLE DU FLOU (sigma) en pixels de l'image, QHY600 bin 1 (9576 px) :")
for s in S:
    sg = np.hypot(3.0, 20*s); print(f"s={s:<5} sigma = {sg:5.1f} px sur 240  ->  {sg*9576/240:6.0f} px  ({100*sg/240:4.1f} % de la largeur)")
print()
print("SUBTRACTION vs DIVISION, gradient ADDITIF : fond 1,00 a 1,30, galaxie de flux 1 posee a chaque bout")
for bgv in (1.0, 1.3):
    mean = 1.15
    print(f"  fond {bgv}: Subtraction -> flux 1.000 ; Division -> flux {mean/bgv:.3f}")

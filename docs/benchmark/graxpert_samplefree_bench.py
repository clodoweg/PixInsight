# Benchmark Sample-Free (reecriture sf_reimpl.py) sur masters lineaires de synthese
import time, numpy as np, cv2
from sf_reimpl import sample_free, estimate
rng = np.random.default_rng(1)
H, W = 1596, 2392
yy, xx = np.mgrid[0:H, 0:W]; u, v = xx/W, yy/H
SKY, NOISE = 0.002, 0.0003
grad = 0.0008*np.exp(-((u**2+v**2)/(2*0.4**2))) + 0.0004*u
stars = np.zeros((H, W))
for _ in range(400):
    x, y = rng.uniform(8, W-8), rng.uniform(8, H-8); a = 10**rng.uniform(-3, -0.1); x0, y0 = int(x), int(y)
    ys, xs = slice(y0-8, y0+8), slice(x0-8, x0+8)
    stars[ys, xs] += a*np.exp(-((xx[ys, xs]-x)**2+(yy[ys, xs]-y)**2)/(2*1.6**2))
r = np.hypot((u-0.5)*W/H, v-0.5)/0.08
galaxie = 0.03*np.exp(-r) + 0.0006*np.exp(-r/3)
neb = sum(a*np.exp(-(((u-cx)*W/H)**2+(v-cy)**2)/(2*w*w)) for cx, cy, w, a in [(0.45, 0.5, 0.30, 0.004), (0.6, 0.4, 0.15, 0.006), (0.3, 0.65, 0.2, 0.003)])
B = dict(scale=5, smoothness=1.0, protect=True, protect_threshold=0.05, protect_amount=0.5, simplified=False, degree=1, downsample=4)
def P(**k): d = dict(B); d.update(k); return d
SETS = {
 "module (ta capture)": P(),
 "simplified (defaut Siril)": P(simplified=True),
 "scale 8": P(scale=8), "scale 10": P(scale=10),
 "threshold 0.002": P(protect_threshold=0.002),
 "scale 10 + threshold 0.002": P(scale=10, protect_threshold=0.002),
 "simplified + threshold 0.002": P(simplified=True, protect_threshold=0.002),
 "polynome seul degre 2": P(protect_threshold=0.002, degree=2),
 "polynome seul degre 1": P(protect_threshold=0.002, degree=1),
}
r2 = np.hypot((u-0.4)*W/H, v-0.55)
petite = 0.03*np.exp(-r2/0.03) + 0.0006*np.exp(-r2/0.08)
nebm = sum(a*np.exp(-(((u-cx)*W/H)**2+(v-cy)**2)/(2*w*w)) for cx, cy, w, a in [(0.5, 0.5, 0.12, 0.004), (0.58, 0.42, 0.06, 0.006), (0.42, 0.6, 0.08, 0.003)])
for nom, obj in (("PETITE GALAXIE (halo 8 % du champ)", petite), ("GRANDE GALAXIE (halo 24 %)", galaxie), ("NEBULEUSE MOYENNE", nebm), ("NEBULEUSE QUI REMPLIT LE CHAMP", neb)):
    truth = SKY + obj + stars
    img = (truth + grad + rng.normal(0, NOISE, (H, W))).astype(np.float32)
    objm = obj > 0.1*NOISE; bgm = ~objm
    print(f"\n{nom} : objet sur {100*objm.mean():.0f} % de l'image")
    print("reglages".ljust(30) + "reste gradient   signal faible perdu   temps")
    for k, p in SETS.items():
        t = time.time()
        if k.startswith("polynome"):
            sm = img.reshape(H//4, 4, W//4, 4).mean((1, 3)).astype(np.float32)
            bg = cv2.resize(estimate(sm, max(1, round(0.05*min(sm.shape))), p, True), (W, H)); corr = img-bg+np.median(bg)
        else:
            bg, corr = sample_free(img, p)
        dt = time.time()-t
        e = cv2.GaussianBlur((corr-truth).astype(np.float32), (0, 0), 15); e -= np.median(e[bgm])
        reste = 100*np.percentile(np.abs(e[bgm]), 99)/np.ptp(grad)
        faible = (obj > 0.3*NOISE) & (obj < 3*NOISE)
        perte = 100*(-e[faible]).mean()/obj[faible].mean()
        print(f"{k:30s}{reste:8.1f} %{perte:16.1f} %{dt:9.1f} s")

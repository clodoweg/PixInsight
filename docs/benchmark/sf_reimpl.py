# Reecriture independante de la methode Sample-Free (GraXpert 4 / Siril), d'apres le code lu
import math, numpy as np, cv2
HK, LK, NIT, PASSES = 2.0, 4.0, 20, 3
def lr(x): return int(math.floor(x+0.5))
def agsig(r, p): return 0.0 if r < 1 else math.sqrt(p*r*(r+1)/3.0)
def agauss(img, sigma):
    r = lr((-1+math.sqrt(1+12*sigma*sigma/PASSES))/2)
    if sigma < 0.25 or r < 1: return img.astype(np.float32)
    out = img.astype(np.float32)
    for _ in range(PASSES): out = cv2.blur(out, (2*r+1, 2*r+1), borderType=cv2.BORDER_REPLICATE)
    return out
def madsig(v):
    m = float(np.median(v)); return m, 1.4826*float(np.median(np.abs(v-m)))+1e-12
def inpaint(img, mask, radius):
    s = agsig(radius, 2)
    if mask.all(): return agauss(img, s)
    f = np.where(mask, img, img[mask].mean()).astype(np.float32)
    for _ in range(10): f = np.where(mask, img, agauss(f, s)).astype(np.float32)
    return agauss(f, s)
def smask(res, R, thr, amt):
    d = (res > thr).astype(np.float32)
    if not d.any(): return np.zeros(d.shape, bool)
    g = agauss(d, agsig(max(1, lr(R*(0.5+amt))), 2)); return g > (1-amt)*0.5+1e-3
def polyfit(img, mask, deg):
    h, w = img.shape; Y, X = np.mgrid[-1:1:h*1j, -1:1:w*1j]
    ex = [(a, b) for a in range(deg+1) for b in range(deg-a+1)]
    A = np.stack([(X**a*Y**b)[mask] for a, b in ex], 1); c = np.linalg.lstsq(A, img[mask], rcond=None)[0]
    return sum(ci*X**a*Y**b for ci, (a, b) in zip(c, ex)).astype(np.float32)
def estimate(img, R, p, poly):
    fit = (lambda m: polyfit(img, m, p['degree'])) if poly else (lambda m: inpaint(img, m, R))
    keep = np.ones(img.shape, bool); model = fit(keep); prev = img.size; mink = max(16, int(0.02*img.size))
    for it in range(NIT):
        res = img-model; med, sg = madsig(res[keep]); nk = (res <= med+HK*sg) & (res >= med-LK*sg)
        if p['protect']: nk[smask(res-med, R, p['protect_threshold'], p['protect_amount'])] = False
        kc = int(nk.sum())
        if kc < mink:
            t = np.partition(res.ravel(), mink)[mink]; nk = res <= t; kc = int(nk.sum())
        model = fit(nk); ch = abs(kc-prev)/img.size; keep = nk; prev = kc
        if it > 0 and ch < 1e-4: break
    if not poly and p['smoothness'] > 0: model = agauss(model, agsig(max(1, lr(R*p['smoothness'])), PASSES))
    return model
def sample_free(img, p):
    f = p['downsample']; h, w = img.shape
    small = img[:h//f*f, :w//f*f].reshape(h//f, f, w//f, f).mean((1, 3)).astype(np.float32)
    R = max(1, lr(p['scale']/100*min(small.shape)))
    if p['simplified']:
        po = estimate(small, R, p, True); m = po + estimate(small-po, R, p, False)
    else: m = estimate(small, R, p, False)
    bg = cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR)
    return bg, img - bg + np.median(bg)

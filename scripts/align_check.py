"""量每張圖層跟主圖的位移：在 ±R px 內找色差最小的平移。用法: align_check.py master.png layer1.png ..."""
import sys, numpy as np
from PIL import Image
m = Image.open(sys.argv[1]).convert('RGB')
R = 12
for f in sys.argv[2:]:
    L = Image.open(f).convert('RGBA'); W, H = L.size
    M = np.asarray(m.resize((W, H), Image.LANCZOS), dtype=np.float32)
    a = np.asarray(L, dtype=np.float32)
    mask = a[..., 3] > 240
    ys, xs = np.nonzero(mask)
    sel = np.random.default_rng(0).choice(len(ys), min(40000, len(ys)), replace=False)
    ys, xs = ys[sel], xs[sel]
    keep = (ys >= R) & (ys < H - R) & (xs >= R) & (xs < W - R); ys, xs = ys[keep], xs[keep]
    col = a[ys, xs, :3]
    best = None
    for dy in range(-R, R + 1):
        for dx in range(-R, R + 1):
            d = np.abs(M[ys + dy, xs + dx] - col).mean()
            if best is None or d < best[0]: best = (d, dx, dy)
    d0 = np.abs(M[ys, xs] - col).mean()
    print(f"{f}: best shift dx={best[1]} dy={best[2]} diff={best[0]:.1f} (at 0,0: {d0:.1f})  alpha bbox={L.getchannel('A').point(lambda v: 255 if v > 32 else 0).getbbox()}")

"""Run once after render_all.py: softens shadows at cell edges and paints the wood and paper surfaces."""
from pathlib import Path
from PIL import Image
import numpy as np
I = str(Path(__file__).resolve().parents[2] / "img") + "/"
def fade(n, w, h, px=16):
    a = np.array(Image.open(I + n + ".webp").convert("RGBA")).astype(np.float32); H, W = a.shape[:2]; x = np.arange(W) % w; y = np.arange(H) % h
    f = np.minimum(np.clip((w - 1 - x) / px, 0, 1)[None], np.clip((h - 1 - y) / px, 0, 1)[:, None]); s = a[..., 3] < 200
    a[..., 3] = np.where(s, a[..., 3] * f, a[..., 3]); Image.fromarray(a.astype(np.uint8), "RGBA").save(I + n + ".webp", quality=86, alpha_quality=92, method=5)
for a in (("camel", 144, 124), ("gold", 144, 124), ("horse", 144, 130), ("man", 72, 92, 10), ("towns", 300, 250, 22), ("goods", 176, 176)): fade(*a)
rs = np.random.RandomState(3); n = 256
def blur(z, sy, sx):
    F = np.fft.fft2(z); fy = np.fft.fftfreq(n)[:, None]; fx = np.fft.fftfreq(n)[None]
    g = np.fft.ifft2(F * np.exp(-2 * np.pi ** 2 * ((fy * sy) ** 2 + (fx * sx) ** 2))).real; return (g - g.mean()) / g.std()
g = .5 * blur(rs.rand(n, n), 1, 40) + .5 * blur(rs.rand(n, n), 3.5, 60) + .35 * blur(rs.rand(n, n), .7, 9); y = np.arange(n)[:, None]
v = np.clip(.62 + .11 * g - (y % 64 < 2) * .42 + (y % 64 == 2) * .12, .12, 1.1)
Image.fromarray(np.clip(np.stack([v * 112, v * 66, v * 36], -1), 0, 255).astype(np.uint8)).save(I + "wood.webp", quality=82)
p = .5 * blur(rs.rand(n, n), 22, 22) + .4 * blur(rs.rand(n, n), 5, 5) + .35 * blur(rs.rand(n, n), .8, 2.5); v = np.clip(.93 + .035 * p, .7, 1.03)
Image.fromarray(np.clip(np.stack([v * 250, v * 230, v * 184], -1), 0, 255).astype(np.uint8)).save(I + "paper.webp", quality=82)

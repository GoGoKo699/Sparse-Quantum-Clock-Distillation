"""For two copies at three critical intensities, draw eight masks per size. Run from the repository root."""
import numpy as np
from scipy.stats import poisson, binom
from scipy.signal import fftconvolve
# Two consecutive occupied levels are already an ideal clock.
assert np.allclose(fftconvolve([1., 1.], [1., 1.]) / 4, [0.25, 0.5, 0.25])
rng = np.random.default_rng(12345)
for lam in [0.5, 2.0, 4.0]:
    for n in [4096, 65536]:
        m = n
        x = np.arange(2 * n + 1) / n
        h = np.minimum(x, 2 - x)
        g = 2 / lam * sum((np.sqrt(k) * poisson.pmf(k, lam * h / 2) for k in range(1, 60))) ** 2
        plateau = g.sum() / n
        assert 0 < plateau < 1
        g /= g.sum()
        k = np.arange(-int(6 * np.sqrt(m)), int(6 * np.sqrt(m)) + 1)
        z = fftconvolve(g, binom.pmf(k + m // 2, m, 0.5), mode='same').clip(0)
        val = []
        for _ in range(8):
            a = (rng.random(n + 1) < np.sqrt(lam / n)).astype(float)
            p = fftconvolve(a, a).round() / a.sum() ** 2
            assert p.min() >= 0 and abs(p.sum() - 1) < 1e-10
            assert np.isclose(p[::2].sum(), (a[::2].sum()**2 + a[1::2].sum()**2) / a.sum()**2)
            val.append(np.sqrt(p * z).sum() ** 2)
        assert min(val) >= 0 and max(val) <= 1 + 1e-9
        print('lambda', lam, 'N', n, 'theory', round(plateau, 4), 'explicit mean', round(np.mean(val), 4))

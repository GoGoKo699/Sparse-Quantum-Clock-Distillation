# Reproducing the finite checks

Use Python 3.10 or later with NumPy and SciPy from the repository root. Keep Python assertions enabled.

```bash
python3 verification/check.py
```

For two copies at three critical intensities, draw eight masks per size. Check the exact two-line case and the parity mass for every sample. Convolve the indicator with itself to retain ordered-pair multiplicities. Compare an explicit charge-shift distribution with a discretized Poisson plateau. A numerical binomial truncation at approximately twelve standard deviations is used only for this example. The sample averages illustrate the construction and do not optimize over all channels or prove convergence.

## Example output

```text
lambda 0.5 N 4096 theory 0.1498 explicit mean 0.1514
lambda 0.5 N 65536 theory 0.1498 explicit mean 0.139
lambda 2.0 N 4096 theory 0.4508 explicit mean 0.4328
lambda 2.0 N 65536 theory 0.4508 explicit mean 0.4561
lambda 4.0 N 4096 theory 0.6599 explicit mean 0.6586
lambda 4.0 N 65536 theory 0.6599 explicit mean 0.674
```

The [analytical argument](../science/threshold.md) supports the general statement.

[Code](check.py) · [Model](../science/result.md)

# Making coherent qubits from a sparse quantum clock

**How many spectral lines must survive for a handful of clocks to make a large coherent register?** Take r identical copies with the same known random mask over levels zero through N. Keep each level independently with probability p. For any diverging number of output qubits growing more slowly than N², the threshold in the expected line count M=Np is

```math
M\asymp N^{1/r},\qquad r\ge 2.
```

Far below this scale the best joint fidelity tends to zero. Far above it the fidelity tends to one. At the threshold a Poisson average gives the crossover. The converter matches the charge distribution of the target together with an environment. The number r is fixed, M diverges, the clocks can be consumed, and the limit is in probability over the mask.

## Read and reproduce

- [Clock conversion and its optimal finite fidelity](science/result.md)
- [The sparse threshold and the quadratic boundary](science/threshold.md)
- [Learning guide and 30 milestones](learning/README.md) · [Related work](references/README.md)

Run `python3 verification/check.py` using Python 3.10 or later with NumPy and SciPy. The [verification guide](verification/README.md) explains the finite examples and their limits.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

# Learning guide to making coherent qubits from a sparse quantum clock

## Source bridge

[S. D. Bartlett, T. Rudolph and R. W. Spekkens, Reference frames, superselection rules, and quantum information, arXiv v3 (2007)](https://arxiv.org/pdf/quant-ph/0610030v3)

Section II.B discusses the role of a phase reference, and Section II.C develops the general symmetry framework. Total photon number there is the integer charge s here. Charge conservation in a dilation explains why a target and its environment contribute through a convolution. The random mask and the block averages of square-root counts require a separate probability argument.

The first 12 questions relate phase symmetry to charge distributions. The next 18 show how the random number of representations of an energy level enters a fidelity after smoothing.

Within each section, the question builds on the preceding entry unless a different dependency is given. The left column identifies the starting point and the right column points to the argument.

## Background

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M01 · start | What is a phase reference? | Distinguish physical coherence across charges from an arbitrary convention for the phase origin. [Source](https://arxiv.org/pdf/quant-ph/0610030v3) |
| M02 · M01 | Where does the random mask enter? | Levels survive independently, and the same surviving set is used in every copy. [Model](../science/result.md) |
| M03 · M02 | What can the converter know? | It receives the mask and the state without being told the unknown phase. [Model](../science/result.md) |
| M04 · M03 | What is the output test? | Use one joint projection onto the desired pure register. [Model](../science/result.md) |
| M05 · M04 | How does a phase transformation act? | The total charge multiplies the common phase in each sector. [Source](https://arxiv.org/pdf/quant-ph/0610030v3) |
| M06 · M05 | What changes when clocks are combined? | The label becomes a sum of energies with possibly many representations. [Model](../science/result.md) |
| M07 · M06 | Which data remain within a charge sector? | The normalized conditional input vector is determined by the known mask. [Model](../science/result.md) |
| M08 · M07 | How does the target distribute charge? | Count excited qubits in an equatorial product state to obtain a binomial law. [Model](../science/result.md) |
| M09 · M08 | How can conserved total charge coexist with a shifted output? | A dilation can allocate integer charge to an environment. [Source](https://arxiv.org/pdf/quant-ph/0610030v3) |
| M10 · M09 | Where does convolution enter? | A product target and environment add their independent charge distributions. [Model](../science/result.md) |
| M11 · M10 | How does sector alignment help? | Rotate the supplied conditional vector into the target product slice of the same charge. [Model](../science/result.md) |
| M12 · M11 | What must be optimized? | Combine charge overlap, sector isometries and environmental freedom in one fidelity expression. [Model](../science/result.md) |

## Research argument

| Step and dependency | Question | Understanding target and connection |
|---|---|---|
| M13 · M12 | Why distinguish repeated indices? | Count their total input mass before discarding collisions in an ordered tuple. [Proof](../science/threshold.md) |
| M14 · M13 | What is counted by one Poisson variable? | Group the permutations of a distinct subset into one representation. [Proof](../science/threshold.md) |
| M15 · M14 | Which profile describes the mean? | A bounded composition count gives the sum-of-uniforms density. [Proof](../science/threshold.md) |
| M16 · M15 | Why do overlap patterns matter? | Two subsets can share retained sites even when their total energies differ. [Proof](../science/threshold.md) |
| M17 · M16 | How can dependence be estimated? | Count private coordinates that enforce the two independent sum constraints. [Proof](../science/threshold.md) |
| M18 · M17 | What prevents a converter from chasing every hole? | A broad binomial kernel changes little under short translations. [Proof](../science/threshold.md) |
| M19 · M18 | How does one control every shift distribution? | Block projection uses the same uniform translation bound for all choices. [Proof](../science/threshold.md) |
| M20 · M19 | What is the law at critical line count? | Compare a probability generating function with the Poisson equation after deleting shared-site neighbors. [Proof](../science/threshold.md) |
| M21 · M20 | Why average square roots rather than counts? | Sector fidelity adds amplitudes before squaring the total overlap. [Proof](../science/threshold.md) |
| M22 · M21 | How can one noisy realization be typical? | Bound variation of a block sum when one retained site is resampled. [Proof](../science/threshold.md) |
| M23 · M22 | Where is the sparse obstruction? | The projected square-root profile vanishes when the expected multiplicity vanishes. [Proof](../science/threshold.md) |
| M24 · M23 | When does the dense approximation apply? | Aggregate the absolute errors of the multiplicities after normalizing by the total tuple count. [Proof](../science/threshold.md) |
| M25 · M24 | Which bound limits all converters? | Apply Cauchy after projection to the deterministic limiting amplitude. [Proof](../science/threshold.md) |
| M26 · M25 | Which environment attains it? | Choose centered shift weights proportional to the squared amplitude profile. [Proof](../science/threshold.md) |
| M27 · M26 | How sensitive is the critical example to random masks? | Compare eight independent draws at each of two spectral widths. [Checks](../verification/README.md) |
| M28 · M27 | What changes at quadratic batch size? | Replace the approximate identity kernel by a Gaussian with finite rescaled width. [Proof](../science/threshold.md) |
| M29 · M28 | Why does superquadratic output fail? | Bound the binomial mass that fits in the available charge support. [Proof](../science/threshold.md) |
| M30 · M23,M26,M29 | How should a phase standard be evaluated? | Combine spectral density, representation multiplicity and whole-register fidelity across the three output scales. [Model](../science/result.md) |

[Overview](../README.md) · [Sources](../references/README.md)

# Clock conversion and its optimal finite fidelity

A fixed number r≥2 of identical randomly thinned phase standards produces any diverging subquadratic batch of coherent qubits with high fidelity precisely above a line-count threshold $`N^{1/r}`$, with an explicit Poisson crossover.

```math
M\asymp N^{1/r},\qquad r\ge 2.
```

## A thinned spectrum

Keep each level of 0,…,N independently with probability p, and reveal the retained set A. Supply r identical pure states $`|A|^{-1/2}\sum_{j\in A}e^{ij\theta}|j\rangle`$. They share the same mask and phase. The channel knows A, consumes the states, has no other phase reference, and must deterministically prepare m copies of (|0⟩+exp(iθ)|1⟩)/√2. Use joint squared fidelity, worst over θ, optimized over U(1)-covariant channels. Twirling gives the same optimum for unrestricted phase-independent channels with a worst-angle score. Allow arbitrary incoherent energy shifts, auxiliary charge systems, and no postselection. Write M=Np→∞, d=M^r/N and fix r≥2. The empty-mask event is negligible.

## A limit for the entire target batch

For m→∞, m=o(N²), optimal fidelity converges in probability to zero for d→0 and one for d→∞. For d→λ∈(0,∞), let f_r be the density of a sum of r independent uniforms on [0,1] and define

```math
g_\lambda(x)=\sqrt{\frac{r!}{\lambda}}\,\mathbb E\sqrt{Z_x},\qquad Z_x\sim\mathrm{Poisson}\left(\frac{\lambda f_r(x)}{r!}\right).
```

The limit is the integral of the squared profile over [0,r]. It lies strictly between zero and one by Jensen. Thus even with a charge variance of order N², a sparse standard can fail to produce any diverging batch with nonvanishing global fidelity.

## The best channel for a given mask

Within each input total charge s the conditional vector is known up to its phase. Its charge law P_s counts ordered r-tuples in A of sum s divided by |A|^r. Let B_m denote the fair binomial law. The optimal root fidelity is

```math
\sqrt{F_*}=\max_Q\sum_s\sqrt{P_s}\sqrt{\sum_i B_m(s-i)Q_i},
```

where Q ranges over probabilities on integer environment charges.

A charge-preserving dilation and overlap maximization over a pure environment give the upper bound by Cauchy within each sector.

Conversely map each occupied input vector to the corresponding normalized total-charge slice of the product target and environment with amplitudes √Q. Complete missing slices arbitrarily with sufficient multiplicity. This constructs the channel. Environment charges outside [−m,rN] need no mass. The environmental state represents a purification used in the overlap, so the construction needs no coherent supply in that state. An overall integer shift allows the environment labels to be realized with nonnegative energies and a fixed initial charge.

## A concrete case

For two copies and M approximately √(2N), the critical parameter is λ=2. The limiting joint fidelity for m=N is about 0.4508. Treating every attainable sum as equally likely would lose the multiplicity information that determines this value.

[Continue to the proof](threshold.md) · [Prior work](../references/README.md) · [Finite checks](../verification/README.md)

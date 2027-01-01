# The sparse threshold and the quadratic boundary

## Counting occupied charges

Replace √P_s by a_s=√(r! C_s/M^r), with C_s counting unordered r-subsets of distinct marked points of sum s. The replacement has vanishing ℓ² error in probability by |A|/M→1 and O_r(1/|A|) fraction of repeated tuples. Uniformly over s, E C_s=d(f_r(s/N)+O_r(1/N))/r! by bounded-composition inclusion-exclusion, excluding O_r(N^(r−2)) tuples with collisions.

Two distinct candidate subsets with exactly h common sites, $`1\le h\lt r`$, at any two given sums have O_r(N^(2r−h−2)) joint choices. Their two sum equations have independent private coordinates. Thus their total joint inclusion probability is O_r(d²/M^h). This count is valid for the same random mask on every copy.

## A constraint shared by all converters

Partition integers into blocks of length L→∞ with L=o(min(N,√m)). Let Π be orthogonal projection onto block constants. Every b=√($`B_m*Q`$) has ‖b−Πb‖²=O(L/√m), uniformly in the mask and in Q. Indeed the squared ℓ² distance to a shift by h is at most the ℓ¹ distance of probability laws, bounded by 2|h| max B_m via unimodality and convolution. Average the within-block pair differences. Only Πa can therefore contribute to limiting root fidelity.

## The Poisson window

At criticality the law of C_s approaches Poisson with its own mean uniformly in s. One proof uses $`G(z)=\mathbb E z^{C_s}`$ for $`0\lt z\lt 1`$. In G'(z) sum over each candidate indicator I, removing every other candidate sharing its sites. The error is bounded by the sum of overlapping joint probabilities O_r(d²/M). The distant terms are independent of I.

Restoring the deleted terms in E C_s times G costs at most O_r(d²/M + d p^r), including self-pairs.

The differential equation G'=(E C_s)G+o(1), G(1)=1 gives the asserted weak approximation, with square-root expectations converging by bounded first moments. Hence √N E a_s=g_λ(s/N)+o(1) uniformly.

## From one sum to typical blocks

To control fluctuations within each block J, apply the independent-variable variance inequality to $`W_J=\sum_{s\in J}\sqrt{C_s}`$. Changing coordinate i from absent to present changes W_J by at most the number of new subsets containing i. The sum of p times the expected squares of those counts is O_r(Ld+L²d²/M). The diagonal counts each subset r times, while off-diagonal terms are the preceding overlapping-pair counts summed over two sums in J and common sites.

```math
\mathrm{Var}(W_J)\le C_r\left(Ld+\frac{L^2d^2}{M}\right).
```

Therefore E‖Π(a−E a)‖²=O_r(1/L+d/M) for bounded d. At d→0 the mean vanishes in ℓ² too, using E√C_s≤E C_s. At criticality Πa converges in ℓ² to the sampled profile g_λ(s/N)/√N.

## Matching the optimal fidelity

For d→∞ the same overlap estimate gives Var C_s=O_r(d+d²/M), so EΣ_s |a_s²−f_r(s/N)/N|=o(1). Thus replace g_λ by g_∞=√f_r and dispense with projection.

In all nonzero cases Cauchy gives the upper bound ∫g² on squared fidelity. Choose Q on i−floor(m/2) proportional to g(i/N)². Since √m=o(N), convolution by the centered binomial changes this normalized sampled profile by o(1) in ℓ¹ using continuity and concentration. This meets the bound with the explicit sector isometry.

## At and beyond quadratic output

At m/N²→α∈(0,∞) the same proof gives the squared supremum of $`\int_0^r g(x)\sqrt{(\varphi_\alpha *\nu)(x)}\,dx`$ over probability laws ν on [0,r], where φ_α is Gaussian density of variance α/4.

Indeed the binomial local limit is uniform on the rescaled lattice, including vanishing tails. Clip the centered shift (i+m/2)/N to [0,r] since that only increases a Gaussian density on the interval. Weak compactness, continuity of the kernel on that compact square and lattice approximation give both directions. For positive g this is strictly below the subquadratic plateau, because even the best shifted Gaussian loses a fixed positive mass outside [0,r]. For m≫N² the support bound (rN+1) max B_m forces zero.

[Model and claim](result.md) · [Related work](../references/README.md) · [Reproduction guide](../verification/README.md)

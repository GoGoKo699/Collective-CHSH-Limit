# The many-copy Bell test

[Overview](../README.md) · [Upper bound](ceiling.md) · [Measurements](measurements.md) · [Comparisons](../references/RELATED_WORK.md)

A source supplies pairs with perfectly matching labels in one known basis. Coherence between labels can survive even when the state is mixed. Alice and Bob want to use as many independent pairs as they like to improve **one** Clauser–Horne–Shimony–Holt (CHSH) score.

## Source and measurement budget

With local basis changes absorbed into the measurements, write the supplied state as

```math
\rho=\sum_{i,j=1}^d a_{ij}|ii\rangle\langle jj|,\qquad
a\succeq0,\quad \mathrm{Tr}(a)=1,\quad p_i=a_{ii}.
```

Here $`d`$ is finite and the coefficient matrix is known. This family is called **maximally correlated** because measuring the indicated bases always returns the same label. The probabilities can be unequal. A diagonal coefficient matrix gives a classical mixture. Delete any zero-weight label since positivity forces its entire row and column to vanish.

A trial supplies $`n`$ independent copies. Each lab gets one of two settings, chosen independently of the source, and returns a sign. All trials count. Allow arbitrary local measurements across the entire block, private ancillas, local adaptive processing and shared classical randomness. There is no other shared entanglement and no communication from receipt of the pairs through reporting. The labs can agree on conventions and the source description beforehand.

Binary measurement effects can be written as $`(I\pm A_x)/2`$ for a Hermitian contraction $`A_x`$ on Alice's block, and likewise for Bob. Local preprocessing and the final sign together specify such effects. Randomization cannot increase a linear objective beyond the best component. In particular the optimum below includes biased and deterministic readouts.

```math
\begin{aligned}
E_{xy}&=\mathrm{Tr}\big[\rho^{\otimes n}(A_x\otimes B_y)\big],\\
S_n&=\max\big(E_{00}+E_{01}+E_{10}-E_{11}\big).
\end{aligned}
```

Regroup tensor factors by lab in this expression. In any deterministic local classical response, exactly one of the sum and difference of Bob's signs vanishes, so the local bound is 2. Ignoring a copy proves monotonicity in the block size.

## Two ways to normalize coherence

For distinct labels set

```math
c_{ij}=\frac{2|a_{ij}|}{p_i+p_j},\qquad
v_{ij}=\frac{|a_{ij}|}{\sqrt{p_i p_j}},\qquad
c=\max_{i\ne j}c_{ij},\quad v=\max_{i\ne j}v_{ij}.
```

Use zero for an empty maximum. Positivity of each principal two-by-two minor and the arithmetic–geometric mean inequality give $`0\le c\le v\le1`$. The optimizing pairs of labels may differ. The first normalization is the contrast in a retained two-label subspace. The second is the [maximal coherence](../references/RELATED_WORK.md#two-coherence-scales) of the coefficient matrix. Exchanging two labels across copies equalizes populations but multiplies the two visibilities.

## Limiting law

**Theorem.** Put $`F(t)=2\sqrt{1+t^2}`$. For every fixed source above,

```math
\boxed{\displaystyle
 S_n\le S_\infty=\lim_{k\to\infty} S_k
 = F\big(\max\{c,v^2\}\big).
}
```

The [column bound](ceiling.md) holds for every finite block. The [local measurements](measurements.md) approach the limit exponentially fast for each fixed state by repeating a projection on at most two copies at a time. Both labs use the first successful block. If every attempt fails, both still report a sign. The limit reaches the quantum maximum precisely when some two occupied labels form a rank-one principal submatrix of the coefficient matrix.

**Two-level consequence.** Write the larger population as $`p`$ and the smaller as $`q=1-p\gt0`$. Then $`S_1=F(2v\sqrt{pq})`$. If $`v\le 2\sqrt{pq}`$, every block has this same optimum. Otherwise

```math
S_\infty=F(v^2),\qquad S_\infty-S_n=\Theta(p^n).
```

The constants depend on the fixed source. The [sharp convergence proof](measurements.md#the-rate-for-two-levels) permits full collective local control. The simple repeated projection attains the same limit and can have a slower rate.

Thus a dephased Bell pair with equal populations cannot be improved by any number of copies. With unequal populations the two-copy exchange can be worth its visibility cost. This is a comparison to the best single-copy score. It differs from turning a Bell-local source into a violating one. Indeed, for any nonzero off-diagonal entry the one-copy projection with a deterministic fallback already gives a score above 2.

For general dimensions the theorem does not give every finite-block optimum. A loss flag that spoils the equality of the labels, a source correlated across copies, extra entanglement, communication or discarded outcomes change the hypotheses.

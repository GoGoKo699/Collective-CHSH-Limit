# Choosing a common pair without a message

[Theorem](README.md) · [Upper bound](ceiling.md) · [Numerical checks](../verification/README.md)

## The two-label test

Start with a normalized two-label maximally correlated state. A local change of phase makes its off-diagonal coefficient $`t/2`$ real and nonnegative. In this basis the same-label correlation for Pauli $`Z`$ is one. The correlation for $`X`$ is $`t`$, and the mixed correlations vanish. Alice measures $`Z`$ or $`X`$. Bob measures

```math
B_0=\frac{Z+tX}{\sqrt{1+t^2}},\qquad
B_1=\frac{Z-tX}{\sqrt{1+t^2}}.
```

These are reflections by anticommutation. Substitution gives $`F(t)=2\sqrt{1+t^2}`$, saturating the column bound for a two-label source. This is the [known qubit optimum](../references/RELATED_WORK.md#one-pair-and-several-pairs).

## A common flag

Both parties measure the same two-outcome projection, diagonal in their local label bases. They learn only whether their word belongs to a chosen subset. The probability of disagreeing is zero since the joint state has support only on matching words. Measuring the individual labels would instead destroy the very coherence we need.

There are two useful choices. Pick the better contrast, breaking ties arbitrarily.

| Block size | Local accepted span | Choice of labels | Success probability | Contrast |
| --- | --- | --- | --- | --- |
| 1 | The two labels i and j | Maximize the arithmetic ratio | $`p_i+p_j`$ | $`c`$ |
| 2 | The two strings ij and ji | Maximize the geometric ratio | $`2p_i p_j`$ | $`v^2`$ |

In the first case divide the selected coefficient by the total accepted weight. In the second case each word has weight $`p_i p_j`$ and their cross coefficient is $`a_{ij}a_{ji}=|a_{ij}|^2`$. After normalization this coefficient is $`v^2/2`$. The exchange cancels phase and balances the weights.

Let $`b`$ be the chosen block size, $`s`$ its success probability and $`t`$ its contrast. Test disjoint blocks in the same order. Both labs use the first success for the two-label test and ignore the rest. If there is no success, both report +1 for either setting. The disjoint trials are independent, and the first successful block has the same conditional state as a single successful block. The score, including every failure, is therefore

```math
F(t)-[F(t)-2]\,(1-s)^{\lfloor n/b\rfloor}.
```

For positive contrast this tends to the [upper bound](ceiling.md#tensor-words). At zero contrast the always-positive output suffices. This proves the limiting law. The strategy uses at most two copies at a time and a local stopping decision. It need not be optimal for a small budget. For example, one can always ignore every copy except the first.

## The rate for two levels

Let $`p\ge q\gt0`$ be the two probabilities, with $`p+q=1`$. Since $`c=2v\sqrt{pq}`$, the one-copy test is optimal for every block if $`v\le2\sqrt{pq}`$. Otherwise $`p\gt q`$. Put $`L=F(v^2)`$. We prove the explicit bounds

```math
[L-F(c)]p^n\le L-S_n
\le (L-2)\frac{p^n}{1-q/p}.
```

**Why the deficit persists.** The all-zero word, with zero denoting the more likely label, has population $`p^n`$. A word differing from it in $`k\ge1`$ positions has ratio to it

```math
v^k\frac{2(pq)^{k/2}}{p^k+q^k}
=\frac{v^k}{\cosh\big(k\log(p/q)/2\big)}\le c.
```

Thus this column contributes at most $`F(c)`$ before weighting, and every other column contributes at most $`L`$. The [weighted column bound](ceiling.md#two-directions-per-setting-pair) gives the left inequality. It rules out exact attainment at every finite block size in this regime.

**How to leave very little weight unused.** Partition the binary words by their number of ones. Within each class, pair words by exchanging a zero and a one. One can cover every word except at most one per class.

To prove this, induct on the word length. A one-word class needs no pairs. Split any larger class by first bit, and use the induction hypothesis on each set of suffixes. If both halves leave an unmatched word, the suffix starting after a leading zero has one more one than the other suffix. Permute the coordinates of the entire second half's suffixes so that the remaining smaller set of ones lies inside the larger set. This preserves every old exchange and makes the two leftover words differ by one exchange, including the first bit. Pair them.

Both parties now project onto the same partition into pairs and singletons, retaining coherence within each pair. Every matched pair has equal word probabilities and differs in precisely two positions. Its test gives $`L`$. Each singleton gives 2. The total singleton probability is at most

```math
\sum_{k=0}^{n} p^{n-k}q^k
\le \frac{p^n}{1-q/p}.
```

This proves the right inequality. The construction allows a joint projection on the whole local register. No gate count or shallow implementation is assumed.

## A finite example

Take probabilities 0.9 and 0.1 and a real off-diagonal coefficient 0.24. Then $`v=0.8`$, $`c=0.48`$ and the exchange contrast is 0.64. One copy gives about 2.21847. The limit is about 2.37453. An exchange projection succeeds with probability 0.18 on two copies, so a single attempt with fallback scores only about 2.06742. With ten attempts the unconditional score exceeds 2.32. This illustrates why the conditional success score alone can misstate what is attainable at a given block size.

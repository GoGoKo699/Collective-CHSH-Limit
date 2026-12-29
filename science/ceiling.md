# An upper bound for arbitrary collective measurements

[Theorem and model](README.md) · [Attaining the limit](measurements.md) · [Checks](../verification/README.md)

A binary observable on many copies may couple every basis string to every other one. A guessed pairing gives a strategy and leaves open the possibility of a better measurement. We instead relax the constraints linking different columns of the same observable.

## A weighted column identity

First take any single maximally correlated state, allowing the labels themselves to be words. For Hermitian contractions $`A,B`$ the correlation is

```math
\begin{aligned}
\mathrm{Tr}[\rho(A\otimes B)]
&=\sum_{i,j} a_{ij}A_{ji}B_{ji}\\
&=\sum_i p_i\sum_j
 \mathrm{Re}\!\left(\frac{2a_{ij}}{p_i+p_j}A_{ji}B_{ji}\right).
\end{aligned}
```

To see the second equality, group the two orientations of each unordered pair. Hermiticity makes the terms conjugates. Their real parts on the second line receive weights $`2p_i/(p_i+p_j)`$ and $`2p_j/(p_i+p_j)`$, which sum to two. On the diagonal the multiplier inside the real part is exactly one.

Fix a column $`i`$. Encode it as a real vector, with a single real coordinate for its diagonal entry and two coordinates for each complex off-diagonal entry. Its norm is at most one because $`A^2\preceq I`$. Apply the same representation to Bob. The inner sum is their bilinear pairing through a real block-diagonal matrix $`D_i`$. Its diagonal coordinate has coefficient 1. Each other label contributes the block

```math
\begin{pmatrix}
\mathrm{Re}\,z&-\mathrm{Im}\,z\\
-\mathrm{Im}\,z&-\mathrm{Re}\,z
\end{pmatrix},
\qquad z=\frac{2a_{ij}}{p_i+p_j}.
```

The minus signs come from multiplying the two complex entries without conjugating either. Both singular values of this block are $`|z|=c_{ij}`$. Thus just one direction is guaranteed unit strength. The next largest strength is $`c_i=\max_{j\ne i} c_{ij}`$, with zero for an empty set.

## Two directions per setting pair

Allow the four column vectors for this label to vary independently in the unit ball. This enlarges the feasible set. Write $`u_0,u_1`$ for Alice and $`w_0,w_1`$ for Bob. The CHSH contribution is bounded by

```math
\|D_i(w_0+w_1)\|+\|D_i(w_0-w_1)\|.
```

For the maximum Bob may use unit vectors, since the expression is convex in each vector. Equivalently extend the vectors to unit length in two added directions on which the matrix vanishes. The sum and difference are orthogonal, and the sum of their squared lengths is four. Write them as $`2\cos\theta\,e`$ and $`2\sin\theta\,f`$ for orthonormal directions. A zero term permits any orthogonal completion. Cauchy–Schwarz gives

```math
2\sqrt{\|D_i e\|^2+\|D_i f\|^2}
\le 2\sqrt{1+c_i^2}.
```

Indeed the squared projections of the two directions onto the distinguished diagonal axis sum to at most one. On its complement the norm is at most $`c_i`$. Weighting the four correlators by the **same** populations now gives

```math
 S_1\le\sum_i p_i F(c_i)\le F(c).
```

Here the subscript means one use of the state whose labels were just analyzed. The first inequality retains extra information needed for the [finite-block lower bound on the deficit](measurements.md#the-rate-for-two-levels).

## Tensor words

The coefficient matrix for a block is $`a^{\otimes n}`$. A word $`x`$ has probability $`P_x=\prod_k p_{x_k}`$. For distinct words the corresponding arithmetic-mean ratio factors as

```math
 c_{xy}^{(n)}=
 \frac{2\sqrt{P_xP_y}}{P_x+P_y}
 \prod_{k:\,x_k\ne y_k}v_{x_k y_k}.
```

If one position changes, all common weights cancel and the ratio is precisely the original ratio for that change. With at least two changes the prefactor is at most one and the product is at most $`v^2`$. The largest ratio for $`n\ge2`$ is therefore exactly $`\max\{c,v^2\}`$. For the second term take the words beginning with $`ij`$ and $`ji`$ for a maximizing pair of labels, with identical suffixes.

Applying the column inequality proves the ceiling for every block size. An individual pair of words realizing the largest ratio may carry very little weight. The next step is to [obtain that contrast with probability approaching one](measurements.md) while counting all trials.

# What earlier work gives

[Model and theorem](../science/README.md) · [Bibliography](references.bib) · [Study guide](../learning/README.md)

## One pair and several pairs

The [CHSH inequality](https://doi.org/10.1103/PhysRevLett.23.880) fixes the two-setting, two-output Bell test. [Brunner et al.](https://arxiv.org/abs/1303.2849v3), Sec. III.A, distinguish collective local measurements from protocols that discard selected outcomes or exchange messages. Our intermediate projections define a single binary measurement on the whole local block. The setting always gets a response, including on a block with no successful projection.

[Zhao et al.](https://arxiv.org/pdf/1107.5217), Eq. (8), obtain the two-qubit Schmidt-correlated optimum $`2\sqrt{1+4|a_{12}|^2}`$. Our [two-label test](../science/measurements.md#the-two-label-test) is this case after a local phase adjustment. A many-copy measurement can connect a label to many partners, so maximizing over pairings alone would not establish the upper bound.

[Liang and Doherty](https://arxiv.org/pdf/quant-ph/0604045), especially Eqs. (5)–(7) and their discussion, develop collective measurements using paired Schmidt labels for pure states and analyze examples of mixed states. The pure-state concentration mechanism carries over when equal weights can be paired. With mixed inputs the off-diagonal coefficients depend on *which* words are paired. Our construction pairs words with one exchange, and the [column bound](../science/ceiling.md) also covers measurements outside this family.

## The three-copy Bell mixture

[Høyer, Rashid and ud Din](https://arxiv.org/pdf/2603.00940), Eq. (6) and Theorem 2, study the mixture of the two plus-sign Bell vectors supported on equal and opposite bits, with respective weights $`r`$ and $`1-r`$. They obtain equality between one and two copies and ask whether their three-copy upper bound is tight. We refer specifically to arXiv:2603.00940v1.

Applying a Hadamard at each site takes those vectors to the plus and minus combinations of $`|00\rangle`$ and $`|11\rangle`$. The coefficient matrix now has populations one half and real coherence $`(2r-1)/2`$. Set $`x=2r-1`$. The [two-level theorem](../science/README.md#limiting-law) gives $`2\sqrt{1+x^2}`$ for every positive copy count. In the three-copy expression from Theorem 2, the polynomial added to one under the square root is

```math
1-24r^2+80r^3-120r^4+96r^5-32r^6
=x^2+\frac{x^2(1-x^4)}{2}.
```

It exceeds $`x^2`$ strictly for $`0\lt |x|\lt1`$. Thus the three-copy bound is loose throughout that range. This comparison concerns the direct Bell test. Examples involving distillation with communication have a different operation budget.

## Two coherence scales

[Lami, Regula and Adesso](https://arxiv.org/pdf/1809.06880), Eq. (1) and the argument preceding Theorem 1, define maximal coherence and show that it tensorizes by a maximum. Our $`v`$ is their quantity for the coefficient matrix. Their task concerns coherence distillation under specified incoherent operations. The present labs can use arbitrary local binary measurements.

The arithmetic-mean normalization enters through an identity for the actual correlator. Its value for one changed letter can be strictly smaller than $`v`$. Two or more changed letters cost at least two factors of visibility. Together these facts give the limiting contrast $`\max\{c,v^2\}`$, which can be strictly smaller than $`v`$ even with unlimited copies.

## Why the noise model matters

[Raw Bell Erasure Activation](https://github.com/GoGoKo699/Raw-Bell-Erasure-Activation/blob/b820c3dba6e43169172167782232010a94dec4ca/science/model.md) also counts every binary output on a fixed, unencoded source. There Bob receives erasure flags unavailable to Alice. Perfect label agreement fails, so its two-copy advantage under erasure is compatible with the absence of an advantage here under balanced dephasing.

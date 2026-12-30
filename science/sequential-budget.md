# A sharp repeated-score bound for a single dephased pair

For visibility $`v\in[0,1]`$ and equal populations, the single-trial excess over two is $`f(v)=2\sqrt{1+v^2}-2`$. With independent uniform CHSH settings freshly drawn for both labs each round, even the **sum** of positive unconditional score excesses on a single pair cannot exceed this. Each lab can retain a quantum memory and optimize from its own transcript. The converse even allows earlier histories to be shared before the next questions.

## What survives a biased measurement?

On a refined history each local memory is the image of an initial qubit. Identify these supports with qubits and write the cumulative local filters as A and B. For branch probability p the charge $`w=|\det A\det B|/p`$ starts at one and is at most one. Each of the two signed Bell components has filtered norm squared at least the determinant product by the singular-value inequality. The branch concurrence equals $`vw`$ since the convex roof of twice the absolute amplitude determinant scales by w under invertible filters. A singular filter leaves a product support.

For a setting let s denote half the eigenvalue gap of its binary observable. Its answer statistics are a sharp test with weight s and a mixture of fixed outputs otherwise. A fixed setting makes that side's measurements compatible. If a and b are the products of the two strengths on the respective sides, the current score excess is therefore at most $`ab f(vw)\le abw f(v)`$, using the [two-qubit concurrence bound](https://arxiv.org/abs/quant-ph/0112012).

For the actual instruments, sum the absolute determinants of the Kraus maps for each setting. The answer is at most the sum of the square roots of the effect determinants, which is bounded by $`\sqrt{1-s^2}`$ even with bias. Averaging the strengths' reversibility bounds over fresh settings gives a next mean charge at most $`w\sqrt{(1-a)(1-b)}\le w(1-ab)`$. Thus the lost charge pays for the current excess. Taking a positive part after averaging over histories respects this bound, and summing telescopes.

## What changes for collective labels?

Every common invertible binary relabelling turns the phase errors into another invertible list of phase bits. If only one logical pair is processed at a time and all its quantum memory is discarded before the next, reveal previous phase bits for an upper bound. The expected sum of conditional entropy deficits is unchanged by the relabelling. The excess f is concave in the entropy deficit $`1-h_2((1-v)/2)`$. This bounds the sum by $`nf(v)`$, even with arbitrary sequential tests within a stage.

At visibility one half, all common permutations of two-pair computational labels are covered under this stage restriction. An unrestricted three-round strategy on two pairs could keep both quantum registers active. Neither the conditional phase argument nor the one-pair determinant calculation bounds that strategy sharply. [Bell Advantage Budget](https://github.com/GoGoKo699/Bell-Advantage-Budget) gives the full repeated-score proof and its precise scope.

[Companion analysis in Bell-Advantage-Budget](https://github.com/GoGoKo699/Bell-Advantage-Budget/blob/b26ba10d9edff1d083a145e218992a10c60e37ca/science/sequential-budget.md). Quantify concurrence lost when a biased instrument obtains a binary outcome. Sum the resulting potential differences over histories.

# Thirty milestones from a single sign to a collective limit

[Learning guide](README.md) · [Scientific statements](../science/README.md) · [Checks](../verification/README.md)

The first ten milestones assemble the experiment and the quantities one can read from a source. The other twenty explain why arbitrary measurements obey a two-direction bound, how the labs approach it and what remains at a finite copy budget. The section numbers refer to the [Brunner et al. review](https://arxiv.org/abs/1303.2849v3).

## Background and preliminaries

### M01 · What is a Bell trial?

Identify the two setting choices and two signs in a single trial. Distinguish the prepared resource from the freely chosen settings. See §I.A and the [model](../science/README.md#source-and-measurement-budget).

### M02 · What does locality limit?

Starting with M01, list Bob's two prospective signs. Explain why their sum and difference cannot both contribute to the deterministic CHSH expression. Convex averaging then bounds random local responses. See §II.A.2 and the [score](../science/README.md#source-and-measurement-budget).

### M03 · How does a two-outcome measurement become a matrix?

Translate the outcomes of M01 into the difference of two positive effects summing to the identity. Recover the effects from a Hermitian contraction and see why deterministic outcomes belong to the same class. See §II.A.3 and [measurement resources](../science/README.md#source-and-measurement-budget).

### M04 · What makes the source special?

Use M03 with a measurement of a basis label. Show why a state supported on equal labels produces identical results at the labs even when its populations differ. Relate the support to the [coefficient matrix](../science/README.md#source-and-measurement-budget).

### M05 · How much coherence can two labels carry?

Use positivity of M04 on a two-dimensional subspace to bound each cross coefficient. Explain why a zero population removes all its incident coherences. See [two ways to normalize coherence](../science/README.md#two-ways-to-normalize-coherence).

### M06 · Which normalization describes a selected pair?

Normalize the state of M05 inside a two-label subspace. Compare the resulting contrast with the geometric-mean visibility, and track the penalty for population imbalance. See [coherence scales](../references/RELATED_WORK.md#two-coherence-scales).

### M07 · Why measure both population and phase?

Use M03–M06 to compute the two equal-axis Pauli correlators and the mixed-axis ones after phase adjustment. Explain how Bob's axis tilt uses both correlations. See §III.A.1 and [the two-label test](../science/measurements.md#the-two-label-test).

### M08 · What changes when a copy becomes a word?

Tensor M04 across independent uses, grouping all local systems at each lab. Recover each word probability and the product rule for cross coefficients. See [tensor words](../science/ceiling.md#tensor-words).

### M09 · Which filtering procedures count every trial?

Combine M01 and M03 to distinguish local processing followed by an unconditional output from discarding a failed block. Explain why free messages would change the problem. See §III.A.2–3, §III.A.5 and [the operation budget](../references/RELATED_WORK.md#one-pair-and-several-pairs).

### M10 · What exactly are we optimizing?

Bring M02, M07–M09 together. State the single CHSH objective on a block, justify monotonicity under ignoring a copy and distinguish increasing that score from producing purified pairs. See [the limiting law](../science/README.md#limiting-law).

## Narrative and innovation

### M11 · How do matrix entries reach the correlator?

Expand a trace using M04 and M08. Identify the two matrix entries that multiply each coherence and why conjugating just one would change a phase-sensitive test. See [the weighted identity](../science/ceiling.md#a-weighted-column-identity).

### M12 · Why are the weights the populations?

Pair the two orientations of an off-diagonal term from M11. Reconstruct the arithmetic denominator of M06 by matching both orientations to the original real part. See [the reweighting](../science/ceiling.md#a-weighted-column-identity).

### M13 · Why keep a whole column together?

From M03 derive a norm bound for all entries leaving one label. Explain why bounding entries individually can lose control as the dimension increases. See [the column vector](../science/ceiling.md#a-weighted-column-identity).

### M14 · How many directions have unit strength?

Use M11–M13 to write the real two-coordinate block of each complex product. Compute its singular values and distinguish the single real diagonal coordinate from each complex off-diagonal pair. See [the real representation](../science/ceiling.md#a-weighted-column-identity).

### M15 · Why can we ignore relations between different columns?

Using M10 and M13, compare the true measurement set with independent choices inside the column balls. Identify which direction of inequality survives the relaxation. See [the relaxed score](../science/ceiling.md#two-directions-per-setting-pair).

### M16 · Where does orthogonality enter?

Starting with M15, extend Bob's two vectors to unit length if needed. Derive the orthogonality of their sum and difference and account for the total squared length. See [two directions](../science/ceiling.md#two-directions-per-setting-pair).

### M17 · Why does one strong axis fail to maximize both terms?

Combine M14 and M16. Bound how much squared projection two orthogonal directions can place on the diagonal axis. Use Cauchy–Schwarz to obtain the column ceiling. See [the projection estimate](../science/ceiling.md#two-directions-per-setting-pair).

### M18 · What survives averaging?

Use M12 and M17 to average the four correlators with the same populations. Track what would be lost by discarding the individual column bounds immediately. See [the weighted inequality](../science/ceiling.md#two-directions-per-setting-pair).

### M19 · Which word pairs keep the original contrast?

Combine M06 and M08. Factor the arithmetic ratio between two words, cancel common letters and isolate the one-position case. See [the product formula](../science/ceiling.md#tensor-words).

### M20 · How can a second change offset the imbalance?

Use M19 and positivity to bound all changes beyond the first. Explain why exchanging two letters gives equal populations and achieves the squared visibility. See [the word ceiling](../science/ceiling.md#tensor-words).

### M21 · What can no collective measurement exceed?

Combine M15 and M18–M20 to derive the all-block ceiling. Identify the missing step between one favorable pair of words and a favorable average score. See [the theorem](../science/README.md#limiting-law).

### M22 · How do both labs find the same success?

Use M04 and M09 to design a membership projection. Explain why revealing the actual label would eliminate the coherence exploited in M07. See [the common flag](../science/measurements.md#a-common-flag).

### M23 · How much does the exchange projection achieve?

Apply M07, M20 and M22 to two copies. Derive the accepted off-diagonal element, the acceptance probability and the score on acceptance. See [the two choices](../science/measurements.md#a-common-flag).

### M24 · How do failures affect the reported score?

Use M09 and M23 to derive the chance of no success in disjoint blocks. Compare one and ten attempts for the imbalanced source and explain why the first attempt can underperform a single copy. See [the example](../science/measurements.md#a-finite-example).

### M25 · Why do two block sizes suffice in the limit?

Compare the better protocol from M22–M24 with the unrestricted ceiling in M21. State precisely which resource stays bounded and which number of copies tends to infinity. See [the limiting law](../science/README.md#limiting-law).

### M26 · When does more data leave the score unchanged?

Use M06, M07 and M25 to locate the two-level transition. Relate a mixture of Bell states to a balanced dephased source by a local basis change. See [the three-copy comparison](../references/RELATED_WORK.md#the-three-copy-bell-mixture).

### M27 · Why can a finite block miss the limit?

Return to M18 in the regime of strict gain from M26. Bound every ratio involving the most likely word and turn its population into a lower bound on the deficit. See [the rate proof](../science/measurements.md#the-rate-for-two-levels).

### M28 · Can we pair almost all words by one exchange?

Use M08 and M20 to divide binary strings by weight. Track the two leftover suffixes through the recursive pairing and show why permuting the whole half preserves existing exchanges. See [the pairing construction](../science/measurements.md#the-rate-for-two-levels).

### M29 · What makes the exponent sharp?

Use M22, M27 and M28 to bound the mass of the singletons. Sum a geometric series and match the lower bound in order. Compare this strategy with the operation budget in M24. See [the deficit bounds](../science/measurements.md#the-rate-for-two-levels) and [finite checks](../verification/README.md).

### M30 · What can a noisy Bell source supply?

**Application.** Compare the single-round collective bound with the budget for one repeatedly measured pair. Identify where a multi-pair potential would be needed. [Check the argument](../science/sequential-budget.md).

Join M10, M21 and M25–M29. Explain why perfect agreement supports a common flag, why dephasing can still cap the score, and when unequal weights make extra copies helpful. Identify which inference would fail with unmatched loss or free messages. See [the main results](../science/README.md) and [the noise comparison](../references/RELATED_WORK.md#why-the-noise-model-matters).

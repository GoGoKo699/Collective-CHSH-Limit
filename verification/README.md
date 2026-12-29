# Reproducing the examples

[Theorem](../science/README.md) · [Column identity](../science/ceiling.md) · [Local protocols](../science/measurements.md) · [Check script](check.py)

Run from the repository root with Python 3.10 or newer.

```sh
python -m pip install -r verification/requirements.txt
python verification/check.py
```

With Python 3.12.16 and NumPy 2.3.5 the output is

```text
One copy 2.21846794, exchange attempt 2.06741568, ten attempts 2.32305291, limit 2.37453153
Three-copy polynomial identity passed in rational arithmetic
Every binary weight class through 12 copies passed
120 complex block checks passed
```

## What is being tested?

- **Direct measurement.** The example has an imaginary coherence of magnitude 0.24 and populations 0.9 and 0.1. The single-copy optimum is invariant under local phase correction. On two copies the code builds four local reflections supported on strings 01 and 10, with +1 on both other strings. It compares their joint score on the full bipartite matrix to the success-weighted formula. The ten-attempt number includes the all-fail branch.
- **Three-copy comparison.** The [polynomial difference](../references/RELATED_WORK.md#the-three-copy-bell-mixture) has degree at most six. Equality at seven distinct rational points is an exact polynomial identity test.
- **Word pairing.** Check that the [recursive construction](../science/measurements.md#the-rate-for-two-levels) covers each binary word once, with the correct length and weight, at most one singleton per class and two changed bits in every pair. The finite enumeration complements the induction.
- **Column decomposition.** Generate 24 complex positive trace-one coefficient matrices for each dimension and copy count (2, 1), (3, 2), (2, 3), (4, 2), (3, 3), using seed 4227. Embed each tensor power in the entire bipartite space and evaluate the CHSH score using Kronecker products of local observables. Compare the independent trace calculation with the population-weighted sum. Check the bound separately for each column and the predicted maximum ratio across words. Measurements include both reflections and contractions with non-unit eigenvalues.

Floating-point comparisons use absolute tolerance 2e-11 and zero relative tolerance. Numerical sampling can expose sign, normalization or indexing errors. The universal ceiling and convergence rate follow from the [analytical arguments](../science/README.md#limiting-law).

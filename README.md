# Collective CHSH limit

**Can two laboratories improve a Bell test by measuring many noisy pairs together?** For independent copies of a dephased Bell pair, even an unlimited supply gives exactly the one-pair score. Unequal populations can change the answer.

Take a source whose two labels always agree in a known basis. The labs can measure their entire local registers, but exchange no messages. They give a binary answer on every trial. For this family of *maximally correlated states*, two numbers computed from the source determine the best limiting CHSH score.

| Source | Best one-copy score | Best limiting score |
| --- | ---: | ---: |
| Equal populations, visibility 0.8 | 2.56125 | 2.56125 |
| Populations 0.9 and 0.1, visibility 0.8 | 2.21847 | 2.37453 |
| Pure entangled pair, populations 0.9 and 0.1 | 2.33238 | 2.82843 |

## The two strategies

The labs can select two basis labels within a single copy. Or they can use two copies and select the strings **ij** and **ji**. The exchange makes the two probabilities equal, at the price of squaring the visibility. Each lab knows whether the projection succeeded because their labels always agree. They repeat the better test until the first success. Even when every projection fails, both labs give an answer.

Write $`c`$ and $`v`$ for the largest absolute off-diagonal coherences divided by the arithmetic and geometric means of their two populations, respectively. The [exact limit](science/README.md) is

```math
 S_\infty=2\sqrt{1+\max\{c,v^2\}^2}.
```

For two labels with probabilities $`p\ge q\gt0`$, extra copies eventually help exactly when $`v\gt2\sqrt{pq}`$. In that case the optimal deficit decays as $`\Theta(p^n)`$ with the number of copies. Obtaining this rate can use larger collective measurements than those needed to approach the limit.

## Read and reproduce

- [Model and theorem](science/README.md) define the allowed resources and the limiting order.
- [Proof of the ceiling](science/ceiling.md) covers arbitrary binary measurements, including biased ones.
- [Local measurements](science/measurements.md) give the limiting strategy, finite example and sharp two-level rate.
- [Earlier results](references/RELATED_WORK.md) connect the theorem to a three-copy question about noisy Bell pairs. See the [bibliography](references/references.bib).
- [Learning guide](learning/README.md) and [30 milestones](learning/MILESTONES.md) lead from a single Bell trial to the proof. The [reader index](llms.txt) maps questions to files.

Run the [finite checks](verification/README.md) with Python 3.10 or newer.

```sh
python -m pip install -r verification/requirements.txt
python verification/check.py
```

## Sequential use of dephased Bell pairs

One visibility-1/2 pair has total unconditional CHSH excess at most √5 − 2, even with adaptive weak instruments across arbitrarily many rounds. The general collective budget remains open.

[Derivation](science/sequential-budget.md) · [Bell-Advantage-Budget](https://github.com/GoGoKo699/Bell-Advantage-Budget)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

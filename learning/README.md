# From a single Bell trial to many copies

[Overview](../README.md) · [Thirty milestones](MILESTONES.md) · [Theorem](../science/README.md) · [Checks](../verification/README.md)

Imagine two labs with identical lists of hidden labels. They can ask whether the first two entries differ and get the same answer without a phone call. In the quantum experiment that question has an extra feature. Asking only whether the labels differ can preserve the coherence between **01** and **10**. Reading out the two entries individually destroys it.

## A route through the review

Use Nicolas Brunner, Daniel Cavalcanti, Stefano Pironio, Valerio Scarani and Stephanie Wehner, [*Bell nonlocality*](https://arxiv.org/abs/1303.2849v3), arXiv:1303.2849v3, 19 April 2014. The [review PDF](https://arxiv.org/pdf/1303.2849) supplies the experiment and its physical distinctions. The short route below uses the review's section numbering.

| Passage | Read for | Carry into the project |
| --- | --- | --- |
| I.A, II.A.2–3 | Settings, conditional probabilities and local or quantum responses | [Contractions on one block](../science/README.md#source-and-measurement-budget) |
| II.C.1 | Why quantum correlations have a maximal CHSH score | [The two directions in the column bound](../science/ceiling.md#two-directions-per-setting-pair) |
| III.A.1, Eq. (46) | The two-qubit test using the strongest two correlation directions | [The selected two labels](../science/measurements.md#the-two-label-test) |
| III.A.2–3 and III.A.5 | Hidden nonlocality, many-copy tests and entanglement distillation | [What counts as a trial](../references/RELATED_WORK.md#one-pair-and-several-pairs) |

Translate the review's outcome probabilities into one number per setting pair by averaging the product of the two signs. We label settings 0 and 1. The review's multicopy state is our entire input to a single trial. The binary effects act on all copies at their own site. A local success flag can be part of such a measurement because a failed run also gives a sign.

## A two-copy experiment

Take a source with label probabilities 0.9 and 0.1 and coherence 0.24. The two words 01 and 10 each have probability 0.09. Together they give a common success flag with probability 0.18. Their mutual coefficient is 0.24 squared, or 0.0576. Dividing by 0.18 gives coherence 0.32 inside the selected pair. The visibility there is twice this number, or 0.64.

The [two-label score](../science/measurements.md#the-two-label-test) at contrast 0.64 is about 2.375. But using that as the score of the entire experiment would miss the 82% of runs that failed. Giving +1 on failure brings the average down to about 2.067. Ten attempts on twenty copies bring it back above 2.32. Compare the single-copy value of about 2.218 in the [worked example](../science/measurements.md#a-finite-example).

## What remains to be proved?

The first [ten milestones](MILESTONES.md#background-and-preliminaries) explain the Bell test and the operation budget. The [next twenty](MILESTONES.md#narrative-and-innovation) turn the example into a prediction for all measurements. The key question is whether one large joint measurement could mix many weak coherences and do even better.

The review's two-qubit criterion cannot simply be applied to an arbitrarily large tensor power as if its dimension stayed two. The [column decomposition](../science/ceiling.md) instead separates the score into small geometric bounds while allowing all partners for each label. The example supplies the matching strategy in the limit. For two unequal populations the [weight-class pairing](../science/measurements.md#the-rate-for-two-levels) then determines how rapidly the best possible score approaches that limit.

## Sequential use of dephased Bell pairs

Read N. Brunner et al., [*Bell nonlocality*](https://arxiv.org/pdf/1303.2849), v3, §§II.C.1 and III.A.1–3. Compare the single-round collective bound with the budget for one repeatedly measured pair. Identify where a multi-pair potential would be needed. Then follow the [joint argument](../science/sequential-budget.md).

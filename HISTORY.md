# Version history

## 1.0.0 · 16 December 2026

First repository edition of *Sharp triangle area ratios in lobes of real-rooted polynomials*.

- Included the article, its TeX sources, bibliography and PDF.
- Reorganized the [standalone version](https://github.com/yxchen-leo/open-math-agents/tree/c62c4031d2976ff07198bdcf88b1324941ca846b/research/mo-441947) for Lean 4.35.0 with pinned Mathlib dependencies.
- Separated 5 independently stated proof obligations from the proofs. The [theorem map](docs/theorem-map.md) locates 27 audited declarations.
- Added reproducible computations, source packaging, theorem comparison, kernel replay and a GitHub workflow.

The formal development covers asymmetric lobes, arbitrary triangles with a side on the axis, nonattainment and a maximizing exponent at each fixed outer root. A separate arithmetic implementation rechecks the finite cover. The paper adds an analysis of the optimal multiplicities.

See the [earlier platform submission](https://github.com/lefttosolve2/open-math-agents/pull/294971) and the [record of contributions](docs/contributions.md).

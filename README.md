# Sharp triangle area ratios in lobes of real-rooted polynomials

**Chen Yanxi** · Lean 4.35.0 · [Release v1.1.0](https://github.com/yxchen-leo/polynomial-lobe-triangles/releases/tag/v1.1.0) · [Manuscript](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/dbba9ca0a5221cadfc09fb9ad90fbd3f95c8f0fc/output/pdf/LobeTriangles.pdf) · [Complete development](https://github.com/yxchen-leo/polynomial-lobe-triangles/tree/dbba9ca0a5221cadfc09fb9ad90fbd3f95c8f0fc)

[Statement file](lean/Challenge.lean) · [Solutions](lean/Solution.lean) · [Comparator](lean/comparator.json) · [Metadata](formalization.yaml) · [Paper correspondence](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/dbba9ca0a5221cadfc09fb9ad90fbd3f95c8f0fc/docs/theorem-map.md)

A triangle contained in a lobe of a real-rooted polynomial, with one side on the axis, covers a fraction strictly below 0.895530951209085040898990814777983917584743713412. The exact supremum lies less than 10⁻⁴⁸ below that number. The results characterize asymptotically optimal exponents in the symmetric family and prove three exact integer optima.

[Dan's original question](https://mathoverflow.net/questions/441947) asks for the supremum. [Yaakov Baruch](https://mathoverflow.net/questions/441947/#comment1140883_441947) suggested the limiting profile. The [first version](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000036&version=1) compared five statements. This version identifies the full attainable set and the moment equation for the limiting profile. At outer roots 10, 100 and 1000 the unique optimal exponents are 188, 18803 and 1880215, respectively.

The [Left to Solve statement](https://github.com/lefttosolve2/open-math-agents/blob/06537fe7f765fbcb41d3d5cb7c632e0e80a3d6f1/statements/mo-441947.lean) asks for a bound below one and convergence of the proposed family. The formalization proves equality of the normalized and plane sets of ratios and derives both claims. [PR 294971](https://github.com/lefttosolve2/open-math-agents/pull/294971) contains an earlier proof of the catalogue statement. The proof in this project uses a three-node inequality independent of the superseded five-node estimate.

## Compared statements

- `LobeTrianglesClaim.value`. Theorem 1.1, sharp value specified by contact and moment conditions.
- `LobeTrianglesClaim.digits`. Corollary of Theorem 1.1, the earlier strict interval of width 10⁻³³.
- `LobeTrianglesClaim.not_attained`. Theorem 1.1, no admissible ratio equals the supremum.
- `LobeTrianglesClaim.fixed`. Theorem 1.2, bounded exponent and maximizing centered triangle.
- `LobeTrianglesClaim.limit`. Theorem 1.2, strict comparison at fixed A and convergence.
- `LobeTrianglesClaim.digits48`. Theorem 1.1, the sharp value to 48 decimal places.
- `LobeTrianglesClaim.rounding`. Section 10, six-place rounding and the stricter upper bound.
- `LobeTrianglesClaim.range`. Section 9, all plane ratios.
- `LobeTrianglesClaim.range_fixed`. Section 9, attainable ratios for fixed outer roots.
- `LobeTrianglesClaim.range_slice`. Section 9, attainable ratios for a fixed exponent.
- `LobeTrianglesClaim.eventual`. Section 9, eventual exact realization of every attainable ratio.
- `LobeTrianglesClaim.normalized`. Section 4, normalization preserves the full set of ratios.
- `LobeTrianglesClaim.normalized_family`. Section 2, centering preserves the family ratios.
- `LobeTrianglesClaim.transfer`. The plane formulation implies the benchmark.
- `LobeTrianglesClaim.catalogue`. The complete mo-441947 benchmark.
- `LobeTrianglesClaim.root`. Proposition 2.2, a unique nonnegative root of the moment equation.
- `LobeTrianglesClaim.location`. Section 2, strict enclosures for the parameter and the contact abscissa.
- `LobeTrianglesClaim.contact`. Section 2, unique interior contact above the threshold.
- `LobeTrianglesClaim.small`. Section 2, endpoint contact up to the threshold.
- `LobeTrianglesClaim.shape`. Proposition 2.2, continuity, strict monotonicity on each side and the optimal value.
- `LobeTrianglesClaim.uniform`. Section 3, uniform comparison for all outer roots and exponents.
- `LobeTrianglesClaim.profile_limit`. Section 3, convergence of the best ratios for every finite limiting parameter.
- `LobeTrianglesClaim.near`. Section 8, arbitrary near-optimal filled triangles determine the exponent scale.
- `LobeTrianglesClaim.exponents`. Theorem 1.3, necessary and sufficient condition for asymptotically optimal exponents.
- `LobeTrianglesClaim.optimal10`. Theorem 1.3, unique maximizing exponent for A = 10.
- `LobeTrianglesClaim.optimal100`. Theorem 1.3, unique maximizing exponent for A = 100.
- `LobeTrianglesClaim.optimal1000`. Theorem 1.3, unique maximizing exponent for A = 1000.
- `LobeTrianglesClaim.row188`. Table 2, strict bounds for exponent 188 and both adjacent exponents.
- `LobeTrianglesClaim.row18800`. Table 2, strict bounds for exponent 18800 and both adjacent exponents.
- `LobeTrianglesClaim.row18803`. Table 2, strict bounds for exponent 18803 and both adjacent exponents.
- `LobeTrianglesClaim.row1880001`. Table 2, strict bounds for exponent 1880001 and both adjacent exponents.
- `LobeTrianglesClaim.row1880215`. Table 2, strict bounds for exponent 1880215 and both adjacent exponents.

The normalized sets agree with the plane sets for the global problem and for each outer root A > 1. The catalogue asks for a supremum below one and a limit. It omits the actual value, nonattainment and the exponent assertions. Lean uses doubled moments on the symmetric interval, compares the best Gaussian ratios by maximizing a secant slope, bounds 66-term sums directly, and uses interval tests on integers plus an infinite tail estimate. The alternate bisections, independent curvature checks, data search and the historical correction are outside the formal proof.

## Verification

The only allowed axioms are `Classical.choice`, `Quot.sound` and `propext`. The independent statement file imports no proof modules. Its 32 placeholders specify the questions. The solution supplies the proofs. The configuration, sources of the proofs and pinned dependencies are identical to those in the linked release.

From the repository root, with Git and elan installed, run the following commands. The final command uses Linux with bubblewrap and user namespaces enabled.

```sh
cd lean
lake exe cache get
lake build Challenge Solution
lake comparator --config comparator.json
```

For additional axiom reports and portable replay, use the [verification instructions](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/dbba9ca0a5221cadfc09fb9ad90fbd3f95c8f0fc/docs/reproducibility.md) in the source release. The [workflow](.github/workflows/palomar.yml) calls the full Palomar mechanical preflight.

## Authorship and use

Chen Yanxi is the author and maintainer. OpenAI Codex assisted extensively in research, proof development, writing and validation. [Contributions](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/dbba9ca0a5221cadfc09fb9ad90fbd3f95c8f0fc/docs/contributions.md) and [formalization.yaml](formalization.yaml) record the sources, earlier results and model attribution. Independent peer review is unconfirmed and priority is unknown.

The contents of this branch are distributed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for attribution. The manuscript retains its separate copyright.

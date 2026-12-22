# Sharp triangle area ratios in lobes of real-rooted polynomials

**Chen Yanxi** · Lean 4.35.0 · [Release v1.2.0](https://github.com/yxchen-leo/polynomial-lobe-triangles/releases/tag/v1.2.0) · [Manuscript](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/14d00dfa4c1f6933abc32bcf68a0972259858ac3/output/pdf/LobeTriangles.pdf) · [Complete development](https://github.com/yxchen-leo/polynomial-lobe-triangles/tree/14d00dfa4c1f6933abc32bcf68a0972259858ac3)

[Statement file](lean/Challenge.lean) · [Solutions](lean/Solution.lean) · [Comparator](lean/comparator.json) · [Metadata](formalization.yaml) · [Paper correspondence](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/14d00dfa4c1f6933abc32bcf68a0972259858ac3/docs/theorem-map.md)

In a lobe of a real-rooted polynomial, inscribe a triangle with one side on the axis. The area ratios over all lobes form (0, ρ), where ρ ≈ 0.895530951209085. For each outer root A > 1 the symmetric family fills (0, R(A)] and each fixed integer exponent n ≥ 1 gives (0, R(A,n)]. Each ratio in (0, ρ) occurs in this family for all sufficiently large A. We bound ρ to 48 decimal places, characterize asymptotically optimal exponents and find the unique best exponents at A = 10, 100 and 1000.

Between consecutive distinct zeros of a real-rooted polynomial, the graph and the horizontal axis bound a lobe. [Dan asked](https://mathoverflow.net/questions/441947) what fraction of the lobe an inscribed triangle can cover if one side lies on the axis. The apex can project outside that side. The polynomial may have repeated roots, and the lobe may lie on either side of the axis.

**The supremum is approximately 0.895530951209085. No triangle attains it.** More precisely, put

$$
r_0 = 0.895530951209085040898990814777983917584743713411.
$$

The supremum $\rho$ satisfies $r_0 \lt \rho \lt r_0 + 10^{-48}$. Every positive ratio below $\rho$ occurs.

The normalized ratios and the geometric ratios give the same set, both globally and for each admissible outer root. The additional targets cover moving contacts, finite comparisons and high-precision evaluations. The finite comparisons concern the three stated outer roots.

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
- `LobeTrianglesClaim.gaussianDerivative`. Section 2.3. Above log 2 the Gaussian optimum is differentiable and the sign of its derivative agrees with the moment test.
- `LobeTrianglesClaim.gaussianBounds`. Section 10.5. Four strict Gaussian bounds.
- `LobeTrianglesClaim.trialBounds`. Section 10.5. Strict bound for every one of the 298 interior competitors at A = 10.
- `LobeTrianglesClaim.curvatureBound`. Section 10.6. Twice differentiability and the uniform curvature bound, including both endpoints.
- `LobeTrianglesClaim.strictConcavity`. Section 10.6. Strict concavity on the full closed interval.
- `LobeTrianglesClaim.digits25_188`. Section 10.4. Ratios to 25 decimal places for A = 10, n = 187, 188, 189.
- `LobeTrianglesClaim.digits25_18800`. Section 10.4. Ratios to 25 decimal places for A = 100, n = 18799, 18800, 18801.
- `LobeTrianglesClaim.digits25_18803`. Section 10.4. Ratios to 25 decimal places for A = 100, n = 18802, 18803, 18804.
- `LobeTrianglesClaim.digits25_1880001`. Section 10.4. Ratios to 25 decimal places for A = 1000, n = 1880000, 1880001, 1880002.
- `LobeTrianglesClaim.digits25_1880215`. Section 10.4. Ratios to 25 decimal places for A = 1000, n = 1880214, 1880215, 1880216.

The normalized and plane sets of ratios coincide globally and for each outer root A > 1. The catalogue asks for a supremum below one and a limit. It omits the actual value, nonattainment and the exponent assertions. Lean doubles the moments by symmetry and checks the 48-place bound with 66-term sums. It uses 512 central cells to prove the pivot margins. The independent Python calculation uses 64. The two proofs of integer optimality use interval estimates and the second derivative of the optimized log ratio, respectively. Python searches and the historical correction remain separate.

## Verification

The only allowed axioms are `Classical.choice`, `Quot.sound` and `propext`. The independent statement file imports no proof modules. Its 42 placeholders specify the questions. The solution supplies the proofs. The configuration, sources of the proofs and pinned dependencies are identical to those in the linked release.

From the repository root, with Git and elan installed, run the following commands. The final command uses Linux with bubblewrap and user namespaces enabled.

```sh
cd lean
lake exe cache get
lake build Challenge Solution
lake comparator --config comparator.json
```

For additional axiom reports and portable replay, use the [verification instructions](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/14d00dfa4c1f6933abc32bcf68a0972259858ac3/docs/reproducibility.md) in the source release. The [workflow](.github/workflows/palomar.yml) calls the full Palomar mechanical preflight.

## Authorship and use

Chen Yanxi is the author and maintainer. OpenAI Codex assisted extensively in research, proof development, writing and validation. [Contributions](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/14d00dfa4c1f6933abc32bcf68a0972259858ac3/docs/contributions.md) and [formalization.yaml](formalization.yaml) record the sources, earlier results and model attribution. Independent peer review is unconfirmed and priority is unknown.

The contents of this branch are distributed under [Apache-2.0](LICENSE). See [NOTICE](NOTICE) for attribution. The manuscript retains its separate copyright.

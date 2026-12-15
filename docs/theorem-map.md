# Theorem map

[Manuscript](../output/pdf/LobeTriangles.pdf) · [Lean project](../lean/README.md) · [Machine-readable map](../formalization.yaml)

Theorem 1.1 via the contact and moment equations including strict bounds of width 10⁻³³ and nonattainment. Theorem 1.2 including the geometric formulation, a finite bound on an attaining exponent and convergence of the maxima.

## Independent targets

[Challenge.lean](../lean/Challenge.lean) specifies 5 obligations. It imports Mathlib only. The corresponding declarations below are the proofs in [Solution.lean](../lean/Solution.lean). The checker compares types and referenced definitions in separate environments. The [configuration](../lean/comparator.json) permits no changes to definitions.

| Paper statement or proof step | Declaration and source |
| --- | --- |
| Theorem 1.1, sharp value specified by contact and moment conditions | [`LobeTrianglesClaim.value`](../lean/Solution.lean#L45) |
| Theorem 1.1, strict numerical enclosure of width 10⁻³³ | [`LobeTrianglesClaim.digits`](../lean/Solution.lean#L66) |
| Theorem 1.1, no admissible ratio equals the supremum | [`LobeTrianglesClaim.not_attained`](../lean/Solution.lean#L73) |
| Theorem 1.2, bounded exponent and maximizing centered triangle | [`LobeTrianglesClaim.fixed`](../lean/Solution.lean#L76) |
| Theorem 1.2, strict comparison at fixed A and convergence | [`LobeTrianglesClaim.limit`](../lean/Solution.lean#L82) |

## Other audited declarations

Each of these 22 declarations is also checked for its axioms and included in the exported solution. A reference to a section identifies the part of the argument that the declaration supports. It does not imply that all text or calculations in that section have been formalized.

| Paper statement or proof step | Declaration and source |
| --- | --- |
| The normalized benchmark, strict bound below one and limiting ratios | [`OMA.solution`](../lean/LobeTriangles/Survey.lean#L1067) |
| Section 2, existence of a solution in the short bracket | [`Lobe.Dual.zero_exists`](../lean/LobeTriangles/Gaussian.lean#L289) |
| Equation (2.3), value at contact | [`Lobe.Dual.center1`](../lean/LobeTriangles/Gaussian.lean#L340) |
| Equation (2.3), tangency | [`Lobe.Dual.center2`](../lean/LobeTriangles/Gaussian.lean#L352) |
| Section 2, second moment identity | [`Lobe.Dual.tz`](../lean/LobeTriangles/Gaussian.lean#L335) |
| Section 2, the supporting line on the positive half-axis | [`Lobe.Dual.tent_ge`](../lean/LobeTriangles/Gaussian.lean#L433) |
| Section 2, integral of the limiting profile | [`Lobe.Dual.normJ_int`](../lean/LobeTriangles/Gaussian.lean#L441) |
| Section 2, feasibility in the limiting model | [`Lobe.Dual.realized`](../lean/LobeTriangles/Gaussian.lean#L454) |
| Lemma 4.1, sufficiency of the logarithmic gain for the weak comparison | [`Lobe.Dual.gain_suffices`](../lean/LobeTriangles/Quadrature.lean#L201) |
| Section 7, correctness of the local test | [`Lobe.Dual.Center.localOK_spec`](../lean/LobeTriangles/Center.lean#L617) |
| Section 8, complete finite cover | [`Lobe.Dual.Survey.complete`](../lean/LobeTriangles/Survey.lean#L1044) |
| Theorem 1.1, sharp value in normalized coordinates | [`Lobe.Dual.sharp_value`](../lean/LobeTriangles/Survey.lean#L1058) |
| Theorem 1.1, refined numerical bounds in normalized coordinates | [`Lobe.Dual.Precision.precise`](../lean/LobeTriangles/Precision.lean#L259) |
| Theorem 1.1, strictness in normalized coordinates | [`Lobe.Dual.Strict.not_attained`](../lean/LobeTriangles/Nonattainment.lean#L244) |
| Section 4, passage from arbitrary base and height to normalized ratios | [`Lobe.Dual.Geometry.same_supremum`](../lean/LobeTriangles/Geometry.lean#L241) |
| Theorem 1.1, statement for arbitrary coordinates with integral area | [`Lobe.Dual.Geometry.answer`](../lean/LobeTriangles/Geometry.lean#L266) |
| Section 4, geometric area of a triangle | [`Lobe.Dual.Plane.area_triangle`](../lean/LobeTriangles/PlaneArea.lean#L120) |
| Section 4, geometric area of the lobe | [`Lobe.Dual.Plane.area_lobe`](../lean/LobeTriangles/PlaneArea.lean#L57) |
| Section 4, equality of area ratio sets | [`Lobe.Dual.Plane.same_ratios`](../lean/LobeTriangles/PlaneArea.lean#L206) |
| Theorem 1.1, plane area formulation | [`Lobe.Dual.Plane.answer`](../lean/LobeTriangles/PlaneArea.lean#L209) |
| Theorem 1.2, finite search bound and attainment | [`Lobe.Fixed.maximum`](../lean/LobeTriangles/FixedExponent.lean#L870) |
| Theorem 1.2, maximum, strict comparison and convergence | [`Lobe.Fixed.answer`](../lean/LobeTriangles/FixedExponent.lean#L934) |

## Scope and separate calculations

The Lean interface uses actual closed subsets of the plane and area. It specifies a contact in [1.88, 1.89] by equations. The uniqueness of the limiting parameter, 48-place interval, convergence of near-optimal exponents and unique maximizers for three finite examples are proved in the paper and its separate calculations.

| Paper material | How to check it |
| --- | --- |
| Proposition 2.2 and the 48-place interval | Uniqueness of the limiting parameter and the longer numerical enclosure use the paper argument and separate rational computations. |
| Theorem 1.3 | The asymptotics of exponents and the three exact integer optimizations are proved on paper with independent arithmetic. The formalized limit concerns the best ratios. |

The independent arithmetic reads 143 blocks, validates 3,613 explicit trials, 69 other leaves and 64 central cells. The separate family calculation checks optimal exponents 188, 18803 and 1880215 for A = 10, 100 and 1000.

See [computation notes](../computations/README.md) and the [verification record](../verification/README.md).

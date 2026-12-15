# Sharp triangle area ratios in lobes of real-rooted polynomials

[Companion paper, v1.0.0](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/e1c97988a1762852df6718f8cca25b37a4ce6739/output/pdf/LobeTriangles.pdf) · [Statement map](formalization.yaml) · [Challenge](lean/Challenge.lean) · [Solution](lean/Solution.lean)

Between consecutive zeros of a real-rooted polynomial, consider triangles under the graph with one side on the axis. Reflection allows either sign. The sharp area ratio $\rho$ satisfies
$$
0.895530951209085040898990814777983 < \rho < 0.895530951209085040898990814777984.
$$
No triangle attains it. For $A>1$ the polynomials $(1-x^2)(1-x^2/A^2)^n$ have a best positive integer exponent. Their best ratios tend to $\rho$ as $A$ tends to infinity.

## Scope

Theorem 1.1 via the contact and moment equations including strict bounds of width 10⁻³³ and nonattainment. Theorem 1.2 including the geometric formulation, a finite bound on an attaining exponent and convergence of the maxima.

The Lean interface uses actual closed subsets of the plane and area. It specifies a contact in [1.88, 1.89] by equations. The uniqueness of the limiting parameter, 48-place interval, convergence of near-optimal exponents and unique maximizers for three finite examples are proved in the paper and its separate calculations.

## Reading the independent statements

The [Comparator configuration](lean/comparator.json) selects the following results, in this order.

A `band` fills the closed vertical intervals between its bounding functions. The `lobe` uses the minimum and maximum of the polynomial and zero on the indicated interval. The polynomial splits over the reals and has the two endpoint zeros with no zero strictly between them. The `triangle` is the union of straight segments from the base to the apex. A base of positive length and nonzero signed height exclude degeneracy. Inclusion forces ordered distinct endpoints and a nonzero polynomial. Areas in `ratios` are real planar Lebesgue measures. The polynomial in `region A n` on $[-1,1]$ reduces to $(1-x^2)(1-x^2/A^2)^n$ for $A>1$, $n\ge1$. The set `family A` allows every such positive integer and every contained nondegenerate triangle, including off-center triangles. The function `gaussian` denotes $g$ below.

- `LobeTrianglesClaim.value`. There exist $1.88\le d\le1.89$ and $0<t<w<1$. For $g(x)=(1-x^2)e^{-dx^2}$ the line $1-x/w$ lies below $g$ for every $x\ge0$, with equality at $t$ and $1/(w-t)=2t/(1-t^2)+2dt$. The moment identity is $(w-t)t=\int_{-1}^1 x^2g(x)\,dx/\int_{-1}^1 g(x)\,dx$. The supremum of `ratios` is $w/\int_{-1}^1 g(x)\,dx$. This asserts existence of suitable parameters.

- `LobeTrianglesClaim.digits`. The supremum lies strictly between the two consecutive multiples of $10^{-33}$ in the display above.

- `LobeTrianglesClaim.not_attained`. The supremum does not belong to `ratios`. Every admissible triangle therefore has a strictly smaller ratio.

- `LobeTrianglesClaim.fixed`. For each real $A>1$, the set `family A` has a greatest element. An attaining triangle can be chosen with vertices $(-w,0),(w,0),(0,h)$ for some $w,h>0$ and integer $1\le n\le2000\lceil100000A^4\rceil$.

- `LobeTrianglesClaim.limit`. For every $A>1$, the family supremum is strictly less than the unrestricted one. As $A$ tends to positive infinity, the family suprema converge to the unrestricted supremum.

The challenge states 5 proof obligations. Its placeholders are intentional. The solution imports the proof modules separately. Only `propext`, `Classical.choice` and `Quot.sound` are permitted. They express propositional extensionality, classical choice and soundness of quotients. The [statement map](formalization.yaml) records the correspondence with the paper, assumptions and items outside the formal proof.

## Verification

Use Lean 4.35.0 with the checked-in Lake manifest. Run the following from the directory containing `lakefile.toml`.

```sh
lake exe cache get
lake build Solution
lake build Challenge
```

## Sources and contributions

[Original question or sequence](https://mathoverflow.net/questions/441947) · [Earlier public record](https://github.com/lefttosolve2/open-math-agents/pull/294971)

Dan asked the question. strickvl supplied the benchmark. The affine and approximation arguments adapt contributions by bigdegenenergy and para1lel, the latter following ordinarybob. The work of Zinc-acetate on even lobes and the contact analysis of yuka30240 informed the comparison.

The geometric question concerns area over the full family of real-rooted polynomials and over a family with prescribed outer roots. The earlier normalized comparison and approximation lemmas are ingredients. The statements here quantify over planar triangles and include nonattainment, optimization in the multiplicity and convergence of the optimal ratios. A superseded preliminary argument involving Gaussian quadrature is discussed in Section 11 of the paper. Its five-point estimate is not used here.

The formal development covers asymmetric lobes, arbitrary triangles with a side on the axis, nonattainment and a maximizing exponent at each fixed outer root. A separate arithmetic implementation rechecks the finite cover. The paper adds an analysis of the optimal multiplicities.

The linked paper and the code in this repository were developed together. The code reorganizes and extends the earlier development in the same account. It retains the external contributions and ports the earlier work to the stated toolchain. Priority for the result as a whole has not been established.

See also the [earlier standalone formalization](https://github.com/yxchen-leo/open-math-agents/tree/c62c4031d2976ff07198bdcf88b1324941ca846b/research/mo-441947) and the [detailed attribution](https://github.com/yxchen-leo/polynomial-lobe-triangles/blob/e1c97988a1762852df6718f8cca25b37a4ce6739/docs/contributions.md).

OpenAI Codex (GPT-6) was used extensively in the research, proof development, formalization, computation, verification and writing. The human author and responsible maintainer is Chen Yanxi. The reported checking comprised machine verification and a Codex review of the statements against the manuscript. No independent human review or endorsement is claimed.

## License

The files in this snapshot are distributed under [Apache-2.0](LICENSE). See the [notice](NOTICE) and the [upstream notice](lean/UPSTREAM-NOTICE.txt). The separately linked paper is outside this distribution.

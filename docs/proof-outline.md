# Proof outline

[Read the manuscript](../output/pdf/LobeTriangles.pdf) · [Original question](https://mathoverflow.net/questions/441947) · [Declaration index](theorem-map.md)

Between consecutive zeros of a real-rooted polynomial, consider triangles under the graph with one side on the axis. Reflection allows either sign. The sharp area ratio $\rho$ satisfies

$$
0.895530951209085040898990814777983 < \rho < 0.895530951209085040898990814777984.
$$

No triangle attains it. For $A>1$ the polynomials $(1-x^2)(1-x^2/A^2)^n$ have a best positive integer exponent. Their best ratios tend to $\rho$ as $A$ tends to infinity.

## Argument

1. Optimize a limiting even profile and transfer its centered triangle to polynomials. The transfer and a uniform comparison control the family as the two outer roots recede.

2. Normalize an inner interval, take the logarithms of all real linear factors and compare them by a three-node rule. A cubic test and a finite cover handle the moving base and apex. Exact cancellation gives a quadratic lower bound at the central contact.

3. Strictness follows from the incompatibility of a polynomial with a Gaussian times a polynomial. A quantified Gaussian comparison bounds the search at fixed outer roots. The final section on integer examples uses local strict concavity to compare all positive exponents.

## Source sections

- [1. The area problem](../paper/sections/01-problem.tex)
- [2. The limiting triangle](../paper/sections/02-contact.tex)
- [3. A comparison uniform in the exponent](../paper/sections/03-family.tex)
- [4. From a lobe to a logarithmic inequality](../paper/sections/04-window.tex)
- [5. A three-node comparison for every root](../paper/sections/05-logarithms.tex)
- [6. Moving the triangle](../paper/sections/06-triangles.tex)
- [7. Cancellation at the limiting contact](../paper/sections/07-central.tex)
- [8. Finite verification of the upper bound](../paper/sections/08-cover.tex)
- [9. Existence of a best integer at fixed outer roots](../paper/sections/09-attainment.tex)
- [10. Three exact integer optimizations](../paper/sections/10-exponents.tex)
- [11. Scope of verification and credits](../paper/sections/11-scope.tex)

## Checking the result

The independent arithmetic reads 143 blocks, validates 3,613 explicit trials, 69 other leaves and 64 central cells. The separate family calculation checks optimal exponents 188, 18803 and 1880215 for A = 10, 100 and 1000.

The Lean interface uses actual closed subsets of the plane and area. It specifies a contact in [1.88, 1.89] by equations. The uniqueness of the limiting parameter, 48-place interval, convergence of near-optimal exponents and unique maximizers for three finite examples are proved in the paper and its separate calculations.

The [replication programs](../computations/README.md) document their inputs and methods. See [reproduction](reproducibility.md) for the checks on the Lean development and manuscript.

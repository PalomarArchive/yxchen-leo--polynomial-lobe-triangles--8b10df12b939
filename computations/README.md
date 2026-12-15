# Exact computations

The script `audit_cover.py` reads the 143 compact proof data blocks directly from `lean/LobeTriangles/Survey.lean`. It checks the partition, the 3,613 explicit inequalities for boxes and the reduction of 69 leaves to the central comparison. It also checks the 64 cells used for that comparison. The script uses integer endpoints on a binary grid of mesh 2^(-152). This check is independent of the Lean implementation, which uses decimal scaling. Run `python -B computations/audit_cover.py --show 70` from the repository root for a decoded example.

The script `family_exact.py` isolates the parameter of the limiting curve independently from the interval [1,2]. It computes the maximal ratio of that curve and evaluates finite polynomial examples with rational bounds. The script `integer_opt.py` proves the numerical comparisons used to exclude all other integers for A = 10, 100, 1000. It checks 298 individual competitors for A = 10 and 128 parameter intervals for the log-concavity argument. The analytic arguments that make the comparisons sufficient are in the paper.

Each program is also included in the arXiv source bundle. The formal claims are listed separately in the theorem map. The results on the asymptotic maximizing exponent and the three specified integer maximizers are paper results with reproducible arithmetic.

From the repository root, use a regular Python interpreter with assertions enabled.

```sh
python -B scripts/check_computations.py
```

The script runs `finite.py` from this directory and compares its entire output with `expected.txt`.

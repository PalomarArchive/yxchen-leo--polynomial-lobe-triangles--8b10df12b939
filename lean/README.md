# Lean development

Lean 4.35.0 is fixed by [lean-toolchain](lean-toolchain). [lakefile.toml](lakefile.toml) pins Mathlib to [56a0058](https://github.com/leanprover-community/mathlib4/tree/56a005855ea17e0b0958f73ec801ae140b0a1679). [lake-manifest.json](lake-manifest.json) records the dependency revisions.

## Entry points

- [Challenge.lean](Challenge.lean) imports Mathlib only and states 5 questions. Each deliberate `sorry` marks one proof obligation.
- [Solution.lean](Solution.lean) imports [LobeTriangles.lean](LobeTriangles.lean) and proves the same 5 statements using the development. It never imports the challenge.
- [comparator.json](comparator.json) names the 5 statements. It leaves no definition open for replacement. [audit.json](audit.json) adds 22 theorems and lists all 17 modules in build order.

The question and answer intentionally have matching names in separate environments. Import `LobeTriangles` to use the library or `Solution` to use the paper-facing declarations. Importing both question and answer in one environment would duplicate the declarations.

## Check locally

Run `lake exe cache get` and `lake build` here. The question module produces 5 expected placeholder warnings. From the repository root run `python scripts/check_lean.py` to reconstruct the modules in fresh storage, compare the theorem statements and replay the exported dependencies. See the [reproduction guide](../docs/reproducibility.md) for the trust assumptions and the optional Linux command.

## Module order

| Module | Direct imports |
| --- | --- |
| [LobeTriangles.Normalization](LobeTriangles/Normalization.lean) | `Mathlib` |
| [LobeTriangles.Arithmetic](LobeTriangles/Arithmetic.lean) | `LobeTriangles.Normalization` |
| [LobeTriangles.Gaussian](LobeTriangles/Gaussian.lean) | `LobeTriangles.Arithmetic` |
| [LobeTriangles.LogTest](LobeTriangles/LogTest.lean) | `LobeTriangles.Gaussian` |
| [LobeTriangles.Quadrature](LobeTriangles/Quadrature.lean) | `LobeTriangles.LogTest` |
| [LobeTriangles.Cover](LobeTriangles/Cover.lean) | `LobeTriangles.Quadrature` |
| [LobeTriangles.Center](LobeTriangles/Center.lean) | `LobeTriangles.Cover` |
| [LobeTriangles.Comparison](LobeTriangles/Comparison.lean) | `LobeTriangles.Center` |
| [LobeTriangles.Survey](LobeTriangles/Survey.lean) | `LobeTriangles.Comparison` |
| [LobeTriangles.Precision](LobeTriangles/Precision.lean) | `LobeTriangles.Survey` |
| [LobeTriangles.Nonattainment](LobeTriangles/Nonattainment.lean) | `LobeTriangles.Survey` |
| [LobeTriangles.Geometry](LobeTriangles/Geometry.lean) | `LobeTriangles.Nonattainment` |
| [LobeTriangles.PlaneArea](LobeTriangles/PlaneArea.lean) | `LobeTriangles.Geometry` |
| [LobeTriangles.FixedExponent](LobeTriangles/FixedExponent.lean) | `LobeTriangles.PlaneArea` |
| [LobeTriangles](LobeTriangles.lean) | `LobeTriangles.Precision`, `LobeTriangles.FixedExponent` |
| [Solution](Solution.lean) | `LobeTriangles` |
| [Challenge](Challenge.lean) | `Mathlib` |

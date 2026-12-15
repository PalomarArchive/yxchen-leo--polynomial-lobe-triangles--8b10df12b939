module

public import LobeTriangles

/-!
# Solution for the paper

Complete proofs of the statements compared with the separate challenge.
See NOTICE for the external statements and contributions.
-/

@[expose] public section
noncomputable section
namespace LobeTrianglesClaim

open Set Polynomial MeasureTheory Filter
open scoped Topology Polynomial Interval

def band (L U : ℝ) (f g : ℝ → ℝ) : Set (ℝ × ℝ) :=
  {p | p.1 ∈ Icc L U ∧ p.2 ∈ Icc (f p.1) (g p.1)}

def lobe (P : ℝ[X]) (L U : ℝ) :=
  band L U (fun x => min 0 (P.eval x)) (fun x => max 0 (P.eval x))

def triangle (l u a d : ℝ) : Set (ℝ × ℝ) :=
  {p | ∃ z ∈ Icc l u, ∃ t ∈ Icc (0:ℝ) 1, p = ((1-t)*z+t*a,t*d)}

def ratios : Set ℝ :=
  {r | ∃ (P : ℝ[X]) (L U l u a d : ℝ), P.Splits ∧
    P.eval L = 0 ∧ P.eval U = 0 ∧ (∀ x ∈ Ioo L U, P.eval x ≠ 0) ∧
    l < u ∧ d ≠ 0 ∧ triangle l u a d ⊆ lobe P L U ∧
    r = volume.real (triangle l u a d) / volume.real (lobe P L U)}

def region (A : ℝ) (n : ℕ) :=
  band (-1) 1 (fun _ => 0) (fun x => (-1:ℝ)^(n-1)*(x^2-1)*((x/A)^2-1)^n)

def family (A : ℝ) : Set ℝ :=
  {r | ∃ (n : ℕ) (l u a d : ℝ), 0 < n ∧ l < u ∧ d ≠ 0 ∧
    triangle l u a d ⊆ region A n ∧
    r = volume.real (triangle l u a d) / volume.real (region A n)}

def gaussian (d x : ℝ) := (1-x^2)*Real.exp (-d*x^2)

open Lobe.Dual in
theorem value :
    ∃ (d t w : ℝ), d ∈ Icc (1.88 : ℝ) 1.89 ∧ 0 < t ∧ t < w ∧ w < 1 ∧
      gaussian d t = 1 - t/w ∧
      1/(w-t) = 2*t/(1-t^2) + 2*d*t ∧
      (w-t)*t = (∫ x in (-1:ℝ)..1, x^2 * gaussian d x) / (∫ x in (-1:ℝ)..1, gaussian d x) ∧
      (∀ x : ℝ, 0 ≤ x → 1-x/w ≤ gaussian d x) ∧
      sSup ratios = w / (∫ x in (-1:ℝ)..1, gaussian d x) := by
  refine ⟨D.v, T.v, W.v, ⟨d0, d1⟩, tp, tw, w1, center1, center2, ?_, tent_ge, ?_⟩
  · rw [tz]
    change raw D.v 2 false / normJ D.v = _ / _
    rw [normJ_int]
    apply congrArg (fun u : ℝ => u / (∫ x in (-1:ℝ)..1, ker D.v x))
    unfold raw
    apply intervalIntegral.integral_congr
    intro x _
    simp only [bas, psi, Bool.false_eq_true, ↓reduceIte, mul_one, gaussian]
    ring
  · change sSup Lobe.Dual.Plane.ratios = W.v / (∫ x in (-1:ℝ)..1, ker D.v x)
    rw [Lobe.Dual.Plane.answer.1, ← normJ_int]
    rfl

theorem digits :
    (895530951209085040898990814777983:ℝ) / 10^33 < sSup ratios ∧
    sSup ratios < (895530951209085040898990814777984:ℝ) / 10^33 := by
  change _ < sSup Lobe.Dual.Plane.ratios ∧ sSup Lobe.Dual.Plane.ratios < _
  rw [Lobe.Dual.Plane.same_ratios, Lobe.Dual.Geometry.same_supremum]
  exact Lobe.Dual.Precision.precise

theorem not_attained : sSup ratios ∉ ratios := by
  exact Lobe.Dual.Plane.answer.2.2.1

theorem fixed {A : ℝ} (hA : 1 < A) :
    ∃ (n : ℕ) (w h : ℝ), 0 < n ∧ n ≤ 2000 * ⌈100000*A^4⌉₊ ∧ 0 < w ∧ 0 < h ∧
      triangle (-w) w 0 h ⊆ region A n ∧
      IsGreatest (family A) (volume.real (triangle (-w) w 0 h) / volume.real (region A n)) := by
  exact Lobe.Fixed.maximum hA

theorem limit :
    (∀ A : ℝ, 1 < A → sSup (family A) < sSup ratios) ∧
    Tendsto (fun A => sSup (family A)) atTop (𝓝 (sSup ratios)) := by
  exact Lobe.Fixed.answer.2

end LobeTrianglesClaim
end

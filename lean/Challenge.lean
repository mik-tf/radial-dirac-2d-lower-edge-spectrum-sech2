import Mathlib

/-!
Compact statement-audit file (`Challenge.lean`) for:
  "Exact Lower-Edge Threshold Spectrum, Endpoint Classification, and Certified
   Hyperbolic-Secant Enclosure for Two-Dimensional Radial Massive Dirac Wells"
-/

namespace RadialDirac2D

noncomputable def vThresh (n : ℕ) (l : ℤ) (m : ℝ) : ℝ :=
  let A : ℝ := 2 * (n : ℝ) + |(l : ℝ)| + 1
  A + m + Real.sqrt (m ^ 2 + 2 * m * A + ((l : ℝ) + 1) ^ 2)

theorem jacobi_pullback (l : ℤ) (m v x F0 Fp Fpp : ℝ)
    (hx : 0 < x) (hm : 0 ≤ m) (hv : 0 ≤ v) :
    (let h : ℤ := |l|
     let u : ℤ := (h - l) / 2
     let s : ℝ := Real.sqrt (((l : ℝ) + 1) ^ 2 + 2 * m * v)
     let b : ℝ := ((h : ℝ) + 1 + s) / 2
     let t : ℝ := x / (1 + x)
     let tp : ℝ := 1 / (1 + x) ^ 2
     let tpp : ℝ := -2 / (1 + x) ^ 3
     let Llog : ℝ := (u : ℝ) / x - b / (1 + x)
     let Lplog : ℝ := -(u : ℝ) / x ^ 2 + b / (1 + x) ^ 2
     let yp_rel : ℝ := Llog * F0 + tp * Fp
     let ypp_rel : ℝ := (Llog ^ 2 + Lplog) * F0 + (2 * Llog * tp + tpp) * Fp + tp ^ 2 * Fpp
     let radial_res : ℝ :=
       x * (1 + x) * ypp_rel + ((l : ℝ) + 1 + ((l : ℝ) + 2) * x) * yp_rel +
         (v ^ 2 / (4 * (1 + x)) - m * v / 2) * F0
     let jacobi_res : ℝ :=
       t * (1 - t) * Fpp + ((h : ℝ) + 1 - ((h : ℝ) + s + 2) * t) * Fp + (v ^ 2 / 4 - b ^ 2) * F0
     radial_res * (1 + x) = jacobi_res) := by
  sorry

theorem truncation_iff (m A B v : ℝ) (hm : 0 < m) (hA : 0 < A) (hB : 0 ≤ B) :
    (v = A + Real.sqrt (B + 2 * m * v) ∧ v > A) ↔
      v = A + m + Real.sqrt (m ^ 2 + 2 * m * A + B) := by
  sorry

theorem paired_channels (l n : ℕ) (m : ℝ) :
    vThresh n (-(l : ℤ) - 2) m = vThresh (n + 1) (l : ℤ) m := by
  sorry

theorem marginal_iff (A m v : ℝ) (hm : 0 < m) (hA : 0 < A)
    (hv : v = A + m + Real.sqrt (m ^ 2 + 2 * m * A)) :
    1 < Real.sqrt (2 * m * v) ↔ 1 < 2 * m * (A + 1) := by
  sorry

theorem lower_multiplier_deriv (r : ℝ) :
    (let a : ℝ := 113 / 100
     let b : ℝ := 3 / 10
     let c : ℝ := 11 / 200
     HasDerivAt (fun t : ℝ => t * (a + b * t ^ 2 + c * t ^ 4))
       (a + 3 * b * r ^ 2 + 5 * c * r ^ 4) r) := by
  sorry

theorem lower_residual_pos (x : ℝ) (hx : 0 ≤ x) :
    (let v : ℝ := 17 / 4
     let a : ℝ := 113 / 100
     let b : ℝ := 3 / 10
     let c : ℝ := 11 / 200
     0 < (2 + 2 * a + 4 * b * x + 6 * c * x ^ 2) *
           (1 + x + x ^ 2 / 3 + 2 * x ^ 3 / 45 + x ^ 4 / 315) -
         v * (1 + x * (a + b * x + c * x ^ 2) ^ 2)) := by
  sorry

theorem upper_tail_ratio (j : ℕ) (hj : 6 ≤ j) :
    ((j + 2 : ℚ)) / (((2 * j + 2) * (2 * j + 1) : ℚ)) ≤ 1 / 20 := by
  sorry

theorem upper_energy_neg :
    (let T : ℕ → ℚ := fun j => (Nat.factorial (j + 1) : ℚ) / (Nat.factorial (2 * j) : ℚ)
     (1 + (∑ j ∈ Finset.range 7, T j) + T 6 / 19) / 2 < (219 / 50 : ℚ) ^ 2 / 5 - (219 / 50 : ℚ) / 2) := by
  sorry

end RadialDirac2D

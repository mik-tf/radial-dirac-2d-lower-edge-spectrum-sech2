import Mathlib

/-!
Complete zero-sorry Lean 4 formalization of the algebraic core for:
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
  dsimp only
  set s : ℝ := Real.sqrt (((l : ℝ) + 1) ^ 2 + 2 * m * v)
  have hnonneg : 0 ≤ ((l : ℝ) + 1) ^ 2 + 2 * m * v := by positivity
  have hs2 : s ^ 2 = ((l : ℝ) + 1) ^ 2 + 2 * m * v := Real.sq_sqrt hnonneg
  have hx0 : x ≠ 0 := hx.ne'
  have hx1 : 1 + x ≠ 0 := by positivity
  by_cases hl : 0 ≤ l
  · have h1 : |l| = l := abs_of_nonneg hl
    rw [h1]
    have h2 : (l - l) / 2 = 0 := by omega
    rw [h2]
    push_cast
    field_simp [hx0, hx1]
    linear_combination 4 * x * (1 + x) ^ 3 * F0 * hs2
  · have hlt : l < 0 := lt_of_not_ge hl
    have h1 : |l| = -l := abs_of_neg hlt
    rw [h1]
    have h2 : (-l - l) / 2 = -l := by omega
    rw [h2]
    push_cast
    field_simp [hx0, hx1]
    linear_combination 4 * x * (1 + x) ^ 3 * F0 * hs2

theorem truncation_iff (m A B v : ℝ) (hm : 0 < m) (hA : 0 < A) (hB : 0 ≤ B) :
    (v = A + Real.sqrt (B + 2 * m * v) ∧ v > A) ↔
      v = A + m + Real.sqrt (m ^ 2 + 2 * m * A + B) := by
  constructor
  · rintro ⟨hv, hvA⟩
    have hrad : 0 ≤ B + 2 * m * v := by nlinarith
    have hw : v - A = Real.sqrt (B + 2 * m * v) := by linarith
    have hw2 : (v - A) ^ 2 = B + 2 * m * v := by
      rw [hw, Real.sq_sqrt hrad]
    have hcomp : (v - (A + m)) ^ 2 = m ^ 2 + 2 * m * A + B := by linarith
    have hnonneg : 0 ≤ m ^ 2 + 2 * m * A + B := by positivity
    have hpos : 0 < v - (A + m) := by
      by_contra hle
      push Not at hle
      have hwpos : 0 < v - A := by linarith
      have h1 : 0 ≤ (A + m) - v := by linarith
      have h2 : (A + m) - v < m := by linarith
      have hsq : ((A + m) - v) ^ 2 < m ^ 2 := by nlinarith
      have heq : ((A + m) - v) ^ 2 = (v - (A + m)) ^ 2 := by ring
      nlinarith
    have hsqrt : Real.sqrt (m ^ 2 + 2 * m * A + B) = v - (A + m) := by
      rw [← hcomp, Real.sqrt_sq hpos.le]
    linarith
  · intro hv
    have hnonneg : 0 ≤ m ^ 2 + 2 * m * A + B := by positivity
    have hsqrt_nonneg : 0 ≤ Real.sqrt (m ^ 2 + 2 * m * A + B) := Real.sqrt_nonneg _
    refine ⟨?_, by linarith⟩
    have hsq : (Real.sqrt (m ^ 2 + 2 * m * A + B)) ^ 2 = m ^ 2 + 2 * m * A + B :=
      Real.sq_sqrt hnonneg
    have hinner : B + 2 * m * v = (m + Real.sqrt (m ^ 2 + 2 * m * A + B)) ^ 2 := by
      rw [hv]
      nlinarith [hsq]
    have hpos : 0 ≤ m + Real.sqrt (m ^ 2 + 2 * m * A + B) := by linarith
    rw [hinner, Real.sqrt_sq hpos]
    linarith

theorem paired_channels (l n : ℕ) (m : ℝ) :
    vThresh n (-(l : ℤ) - 2) m = vThresh (n + 1) (l : ℤ) m := by
  unfold vThresh
  have h1 : |(((-(l : ℤ) - 2 : ℤ) : ℝ))| = (l : ℝ) + 2 := by
    push_cast
    rw [abs_of_nonpos (by linarith [Nat.cast_nonneg (α := ℝ) l])]
    ring
  have h2 : |((l : ℤ) : ℝ)| = (l : ℝ) := by
    push_cast
    exact abs_of_nonneg (Nat.cast_nonneg l)
  rw [h1, h2]
  have hsq : ((((-(l : ℤ) - 2 : ℤ) : ℝ) + 1) ^ 2) = (((l : ℤ) : ℝ) + 1) ^ 2 := by
    push_cast
    ring
  rw [hsq]
  push_cast
  ring_nf

theorem marginal_iff (A m v : ℝ) (hm : 0 < m) (hA : 0 < A)
    (hv : v = A + m + Real.sqrt (m ^ 2 + 2 * m * A)) :
    1 < Real.sqrt (2 * m * v) ↔ 1 < 2 * m * (A + 1) := by
  have hnonneg : 0 ≤ m ^ 2 + 2 * m * A := by positivity
  have hsq : (Real.sqrt (m ^ 2 + 2 * m * A)) ^ 2 = m ^ 2 + 2 * m * A := Real.sq_sqrt hnonneg
  have hvpos : 0 < v := by
    have : 0 ≤ Real.sqrt (m ^ 2 + 2 * m * A) := Real.sqrt_nonneg _
    linarith
  have h2mv_pos : 0 < 2 * m * v := by positivity
  have hsqrt_gt : 1 < Real.sqrt (2 * m * v) ↔ 1 < 2 * m * v := by
    constructor
    · intro h
      have h1 : (1 : ℝ) ^ 2 < (Real.sqrt (2 * m * v)) ^ 2 := by nlinarith
      rwa [one_pow, Real.sq_sqrt h2mv_pos.le] at h1
    · intro h
      rw [← Real.sqrt_one]
      exact Real.sqrt_lt_sqrt (by norm_num) h
  rw [hsqrt_gt]
  constructor
  · intro hmv
    by_contra hle
    push Not at hle
    have hm_lt : m < 1 := by nlinarith
    have hdiff : m ^ 2 + 2 * m * A ≤ (1 - m) ^ 2 := by nlinarith
    have hrt : Real.sqrt (m ^ 2 + 2 * m * A) ≤ 1 - m := by
      rw [← Real.sqrt_sq (by linarith : 0 ≤ 1 - m)]
      exact Real.sqrt_le_sqrt hdiff
    have hv_le : v ≤ A + 1 := by linarith
    have : 2 * m * v ≤ 2 * m * (A + 1) := by nlinarith
    linarith
  · intro hbig
    by_cases hm1 : 1 ≤ m
    · have : 0 ≤ Real.sqrt (m ^ 2 + 2 * m * A) := Real.sqrt_nonneg _
      nlinarith
    · push Not at hm1
      have hdiff : (1 - m) ^ 2 < m ^ 2 + 2 * m * A := by nlinarith
      have hrt : 1 - m < Real.sqrt (m ^ 2 + 2 * m * A) := by
        rw [← Real.sqrt_sq (by linarith : 0 ≤ 1 - m)]
        exact Real.sqrt_lt_sqrt (by positivity) hdiff
      have hv_gt : A + 1 < v := by linarith
      nlinarith

theorem lower_multiplier_deriv (r : ℝ) :
    (let a : ℝ := 113 / 100
     let b : ℝ := 3 / 10
     let c : ℝ := 11 / 200
     HasDerivAt (fun t : ℝ => t * (a + b * t ^ 2 + c * t ^ 4))
       (a + 3 * b * r ^ 2 + 5 * c * r ^ 4) r) := by
  dsimp only
  have hid : (fun t : ℝ => t * ((113 / 100 : ℝ) + (3 / 10 : ℝ) * t ^ 2 + (11 / 200 : ℝ) * t ^ 4)) =
      (fun t : ℝ => (113 / 100 : ℝ) * t + (3 / 10 : ℝ) * t ^ 3 + (11 / 200 : ℝ) * t ^ 5) := by
    ext t; ring
  rw [hid]
  have h1 : HasDerivAt (fun t : ℝ => (113 / 100 : ℝ) * t) (113 / 100 : ℝ) r := by
    simpa using (hasDerivAt_id r).const_mul (113 / 100 : ℝ)
  have h3 : HasDerivAt (fun t : ℝ => (3 / 10 : ℝ) * t ^ 3) ((3 / 10 : ℝ) * (3 * r ^ 2)) r := by
    simpa using ((hasDerivAt_pow 3 r).const_mul (3 / 10 : ℝ))
  have h5 : HasDerivAt (fun t : ℝ => (11 / 200 : ℝ) * t ^ 5) ((11 / 200 : ℝ) * (5 * r ^ 4)) r := by
    simpa using ((hasDerivAt_pow 5 r).const_mul (11 / 200 : ℝ))
  convert (h1.add h3).add h5 using 1
  ring

theorem lower_residual_pos (x : ℝ) (hx : 0 ≤ x) :
    (let v : ℝ := 17 / 4
     let a : ℝ := 113 / 100
     let b : ℝ := 3 / 10
     let c : ℝ := 11 / 200
     0 < (2 + 2 * a + 4 * b * x + 6 * c * x ^ 2) *
           (1 + x + x ^ 2 / 3 + 2 * x ^ 3 / 45 + x ^ 4 / 315) -
         v * (1 + x * (a + b * x + c * x ^ 2) ^ 2)) := by
  dsimp only
  have hid :
      (2 + 2 * (113 / 100 : ℝ) + 4 * (3 / 10 : ℝ) * x + 6 * (11 / 200 : ℝ) * x ^ 2) *
          (1 + x + x ^ 2 / 3 + 2 * x ^ 3 / 45 + x ^ 4 / 315) -
          (17 / 4 : ℝ) * (1 + x * ((113 / 100 : ℝ) + (3 / 10 : ℝ) * x + (11 / 200 : ℝ) * x ^ 2) ^ 2) =
        1 / 100 + 1327 / 40000 * x + 137 / 2000 * x ^ 2 + 1027 / 120000 * x ^ 3 +
          41 / 1120 * x ^ 4 + 18883 / 3360000 * x ^ 5 + 11 / 10500 * x ^ 6 := by
    ring
  rw [hid]
  positivity

theorem upper_tail_ratio (j : ℕ) (hj : 6 ≤ j) :
    ((j + 2 : ℚ)) / (((2 * j + 2) * (2 * j + 1) : ℚ)) ≤ 1 / 20 := by
  have hden : (0 : ℚ) < ((2 * j + 2) * (2 * j + 1) : ℚ) := by positivity
  rw [div_le_div_iff₀ hden (by norm_num)]
  have hjq : (6 : ℚ) ≤ (j : ℚ) := by exact_mod_cast hj
  nlinarith

theorem upper_energy_neg :
    (let T : ℕ → ℚ := fun j => (Nat.factorial (j + 1) : ℚ) / (Nat.factorial (2 * j) : ℚ)
     (1 + (∑ j ∈ Finset.range 7, T j) + T 6 / 19) / 2 < (219 / 50 : ℚ) ^ 2 / 5 - (219 / 50 : ℚ) / 2) := by
  dsimp only
  norm_num [Finset.sum_range_succ, Nat.factorial]

end RadialDirac2D

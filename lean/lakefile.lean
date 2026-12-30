import Lake
open Lake DSL

package radial_dirac_2d where
  leanOptions := #[⟨`autoImplicit, false⟩]

require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "v4.36.0"

@[default_target] lean_lib RadialDirac2D

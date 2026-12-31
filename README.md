# Exact lower-edge threshold spectrum, endpoint classification, and certified hyperbolic-secant enclosure for two-dimensional radial massive Dirac wells

Michaël Perreault (ORCID 0009-0003-0017-7658), Independent researcher

Version 1.0.1, 2026-12-31.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822581.svg)](https://doi.org/10.5281/zenodo.25822581)

(DOI: [10.5281/zenodo.25822581](https://doi.org/10.5281/zenodo.25822581))

Exact lower-edge ($E = -m$) threshold coupling spectrum, square-integrability classification, Schur-complement crossing count, and certified rational $\mathrm{sech}^2(r)$ enclosure for a single-valley two-dimensional radial massive Dirac fermion ($m > 0$) in attractive electrostatic wells $V(r) = -v W(r)$.

## Main results

- **Exact Lorentzian threshold ladder and channel pairing (Theorem 1.1):** For $W(r) = (1 + r^2)^{-1}$, an algebraic Jacobi pullback yields the closed-form lower-edge coupling tower $v_n(\ell) = A + m + \sqrt{m^2 + 2mA + (\ell+1)^2}$ ($A = 2n + |\ell| + 1$, $n \ge 0$) and the universal all-mass channel pairing $v_n(-\ell - 2) = v_{n+1}(\ell)$ ($\ell \ge 0$).
- **Sharp $L^2(r\,dr)$ endpoint classification (Theorem 1.2):** The selected threshold spinor belongs to $L^2((0,\infty), r\,dr)^2$ if and only if $s = \sqrt{(\ell+1)^2 + 2mv} > 1$. Only $\ell = -1$ ($\kappa = -1/2$) can fail: $s > 1 \iff 2m(A + 1) > 1$, with marginal logarithmic divergence at $m = 1/(2(A+1))$ ($m = 1/6$ at $n = 0$).
- **Threshold form-index and gap Schur-complement count (Theorem 1.3):** The negative Morse index of $H_v$ equals $\#\{n \ge 0 : v_n(\ell) < v\}$ for Lorentzian $W$, agrees with the gap Schur complement $H_{v,\delta}$ as $\delta \to 0^+$ away from threshold roots, and yields $v_n^{\mathrm{sech}^2}(\ell) \ge v_n^{\mathrm{Lor}}(\ell)$ by pointwise well comparison.
- **Certified rational $\mathrm{sech}^2(r)$ enclosure (Theorem 1.4):** At $m = 1, \ell = 0$, polynomial completion of the square on $[0, 10]$ with a continuous tail cap and a factorial-tail Gaussian trial bound certify $17/4 < v_0^{\mathrm{sech}^2}(0) < 219/50$ ($4.25 < v_0^{\mathrm{sech}^2}(0) < 4.38$, consistent with the finite-radius shooting value $4.27926$ at $R = 40, \delta = 10^{-4}$).

## Contents

- `radial-dirac-2d-lower-edge-spectrum-sech2.pdf` and `paper.md`: the research paper.
- `intro/`: companion introduction (`intro.md`, `intro.pdf`) and figure (`intro/figures/make_intro_figures.py`, `intro/figures/fig1_dirac_wells_intro.pdf`).
- `lean/`: standalone Lean 4 formalization (`RadialDirac2D.lean`, statement-audit boundary `Challenge.lean` covering 8 algebraic targets, `AxiomsCheck.lean`, `lakefile.lean`, `lean-toolchain`).
- `code/`: zero-`libm` C99 directed-rounding interval certifier (`radial_dirac_cert.c`), pure-Python SymPy/`mpmath`/RK45 verifier (`verify_radial_dirac.py`), and reproduction script (`replay.sh`).
- `figures/`: publication figure generator (`make_figures.py`) and PDF figures (`fig1_lorentzian_ladder.pdf`, `fig2_sech2_enclosure.pdf`).
- `results/`: archived C99, Python, Lean, and boundary-scan outputs and `SHA256SUMS`.
- `PROVENANCE.md`: timeline, authorship, unformalized-prose inventory, and priority audit record.

## Verification

On x86-64 Linux with `gcc` (verified on GCC 13.3 and GCC 15.2), `objdump`, `nm`, Python 3 (`sympy`, `mpmath`, `numpy`, `matplotlib`), and Lean 4.36.0 (`lake`):

```bash
bash code/replay.sh
python3 figures/make_figures.py
python3 intro/figures/make_intro_figures.py
cd lean && lake build RadialDirac2D && lake env lean AxiomsCheck.lean && lake env leanchecker RadialDirac2D
```

## Licenses

The manuscripts and figures are under CC BY 4.0 (`LICENSE-paper.md`). The code and Lean 4 formalization are under the MIT license (`LICENSE`).

---
title: "When Planar Relativistic Electrons Dive Below the Gap: Exact Thresholds and Secant-Squared Brackets"
author: "Michaël Perreault"
description: "A plain-language companion to the exact lower-edge coupling spectrum, square-integrability transition, and certified sech^2 enclosure for two-dimensional radial massive Dirac wells."
date: "2026-12-31"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Planar radial massive Dirac wells"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** In two spatial dimensions, a massive relativistic electron governed by the Dirac equation exhibits discrete bound-state energies that dive across the mass gap $(-m, +m)$ as an attractive electrostatic well deepens, touching the lower continuum edge $E = -m$ at discrete threshold couplings. This companion introduction explains the exact closed-form threshold couplings for the radial Lorentzian well, the surprising mass-driven switch in square-integrability at a single angular channel, and a rigorous rational enclosure for the hyperbolic-secant well.

**Keywords.** two-dimensional Dirac fermions, threshold bound states, Lorentzian potential, hyperbolic-secant well, supercriticality, Lean 4.

**MSC 2020.** 35P15, 35Q41, 81Q05, 81Q10.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822581](https://doi.org/10.5281/zenodo.25822581). Preprint. CC BY 4.0.*

# From graphene dots to massive lower-edge diving {#sec.intro}

In a flat two-dimensional crystal such as gapped graphene or the surface of a topological insulator, electrons obey the two-dimensional Dirac equation with an effective mass $m > 0$ that opens an energy gap between $-m$ and $+m$ [Tha92]. When an attractive radial potential well $V(r) = -v W(r)$ of depth $v > 0$ is turned on, bound states peel off the upper threshold $+m$ and sink through the gap. Once $v$ reaches a critical threshold $v_n(\ell)$, the $n$-th bound state in angular momentum channel $\ell \in \mathbb{Z}$ arrives at the lower edge $E = -m$.

In the massless limit $m = 0$, Downing, Stone, and Portnoi [DSP11] discovered that the Lorentzian well $W(r) = (1 + r^2)^{-1}$ admits exact polynomial zero-energy states, whose degeneracies Correa, Inzunza, and Jakubský [CIJ24] linked to supersymmetric shape invariance. More recently, Manukyan and Ishkhanyan [MI26] analyzed massive radial wells near the upper edge $E \to +m$ while noting the distinct character of the lower edge $E = -m$. It accompanies the research paper *Exact lower-edge threshold spectrum, endpoint classification, and certified hyperbolic-secant enclosure for two-dimensional radial massive Dirac wells*.

# Exact Lorentzian ladder and the special channel {#sec.ladder}

At $E = -m$, eliminating the lower spinor component for $W(r) = (1 + r^2)^{-1}$ and pulling back to the compactified coordinate $t = r^2/(1+r^2)$ transforms the radial system into the Jacobi hypergeometric equation. Requiring bounded transformed factor $F(t)$ at $t = 1$ (equivalently, finite upper-component mass $\int_0^\infty |f|^2 r\,dr < \infty$) forces a polynomial truncation, giving the exact closed-form threshold couplings
$$v_n(\ell) = A + m + \sqrt{m^2 + 2mA + (\ell + 1)^2}, \qquad A = 2n + |\ell| + 1 \quad (n \ge 0).$$
For every mass $m > 0$, adjacent positive and negative angular channels lock together through the exact pairing $v_n(-\ell - 2) = v_{n+1}(\ell)$ ($\ell \ge 0$).

A striking subtlety appears when we ask whether the threshold spinor itself is square-integrable under the two-dimensional radial area element $r\,dr$. Across every channel except one, the lower spinor component decays strictly faster than $1/r$ for all $m > 0$. In the single special channel $\ell = -1$, however, the decay exponent $s = \sqrt{2mv}$ drops below $1$ at small mass: the threshold state is square-integrable if and only if $2m(A + 1) > 1$, breaking down with a logarithmic divergence at $m = 1/6$ in the ground mode ($n = 0$).

# Trapping the secant-squared well {#sec.sech2}

For short-range wells such as $W(r) = \mathrm{sech}^2(r)$, no known closed-form hypergeometric truncation applies, and along the decaying $f(\infty) = 0$ threshold branch in channel $\ell = 0$ at $E = -m$, the lower spinor component exhibits a marginal $1/r$ tail even when $m = 1$. Defining the threshold via the gap limit $E = -m + \delta$ ($\delta \to 0^+$) through the Schur-complement quadratic form avoids any arbitrary phase convention at infinity. Because $\cosh r \ge \sqrt{1 + r^2}$ everywhere, the hyperbolic-secant well satisfies $-\mathrm{sech}^2(r) \ge -(1+r^2)^{-1}$ ($W_{\mathrm{sech}^2} \le W_{\mathrm{Lor}}$) pointwise and must therefore cross the lower edge at a coupling no smaller than the Lorentzian value, $v_0^{\mathrm{sech}^2}(0) \ge v_0^{\mathrm{Lor}}(0) = 4$.

![Pointwise well comparison and certified coupling bracket for the hyperbolic-secant well. Panel (a) compares the normalized Lorentzian well $-1/(1+r^2)$ (blue) with the narrower hyperbolic-secant well $-\mathrm{sech}^2(r)$ (red), illustrating why the deeper Lorentzian tail requires less coupling to bind a state. Panel (b) displays the finite-radius gap-limit shooting trajectory $v(\delta)$ ($R = 40$, red circles), entering the certified rational bracket $\lbrack 17/4, 219/50 \rbrack$ (teal band) by $\delta = 10^{-2}$ and ending at $4.27926$ ($\delta = 10^{-4}$), well above the Lorentzian floor $4.0$.](figures/fig1_dirac_wells_intro.pdf)

<!-- audio-description
Two-panel figure. Panel (a) plots normalized potential wells -W(r) against radius r from 0 to 4, showing the Lorentzian well -1/(1+r^2) in blue lying everywhere at or below the hyperbolic secant well -sech^2(r) in red, with light blue shading between them. Panel (b) plots coupling strength v against logarithmic gap distance delta from 1e-1 down to 1e-4 on an inverted x-axis, showing the sech^2 crossing curve in red climbing from 4.115 to 4.279 inside a translucent teal band spanning [4.25, 4.38] above a blue dotted horizontal line at 4.0.
-->

Figure 1 shows how we pin down $v_0^{\mathrm{sech}^2}(0)$ at $m = 1, \ell = 0$ without relying on numerical differential equation solvers. Completing the square on the inner disk with a quintic polynomial multiplier $K(r) = r(a + b r^2 + c r^4)$ and a continuous tail cap beyond $R = 10$, paired with a fourth-order Taylor lower bound for $\cosh^2 r$, yields a degree-6 polynomial residual in $x = r^2$ with strictly positive rational coefficients at $v = 17/4 = 4.25$, while evaluating a simple Gaussian trial state $\exp(-2r^2)$ against an exact factorial tail proves negative energy at $v = 219/50 = 4.38$. Together, these establish $17/4 < v_0^{\mathrm{sech}^2}(0) < 219/50$. Both algebraic certificates and the Lorentzian formulas are formally checked in Lean 4 and cross-checked in zero-`libm` C99 interval arithmetic.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Charles A. Downing, David A. Stone, and Mikhail E. Portnoi, whose massless Lorentzian analysis in *Zero-energy states in graphene quantum dots and rings* [DSP11], together with Vahe Manukyan and Artur Ishkhanyan's mass-gap Lorentzian study in *Mass-gap control of Lorentzian graphene zero modes: Exact retuning, multiplet splitting, and local density of states resonances* [MI26], led us to the massive lower-edge threshold classification on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

The full proofs, Lean 4 formalization, zero-`libm` C99 interval certifier, and pure-Python shooting checks are presented in the accompanying research paper *Exact lower-edge threshold spectrum, endpoint classification, and certified hyperbolic-secant enclosure for two-dimensional radial massive Dirac wells*.

# References {#sec.refs .unnumbered}

**[CIJ24]** F. Correa, L. Inzunza, and V. Jakubský, *Zero-energy bound states and shape invariance for two-dimensional massless Dirac wells*, Phys. Rev. B **110** (2024), 075120, arXiv:2401.13864.

**[DSP11]** C. A. Downing, D. A. Stone, and M. E. Portnoi, *Zero-energy states in graphene quantum dots and rings*, Phys. Rev. B **84** (2011), 155437, arXiv:1105.0891.

**[MI26]** V. Manukyan and A. Ishkhanyan, *Mass-gap control of Lorentzian graphene zero modes: Exact retuning, multiplet splitting, and local density of states resonances*, Phys. Rev. B **114** (2026), 285413, doi:10.1103/bbps-dcjq.

**[Tha92]** B. Thaller, *The Dirac Equation*, Texts and Monographs in Physics, Springer-Verlag, Berlin, 1992, doi:10.1007/978-3-662-02753-0.

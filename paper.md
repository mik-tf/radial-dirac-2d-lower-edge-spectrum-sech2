---
title: "Exact lower-edge threshold spectrum, endpoint classification, and certified hyperbolic-secant enclosure for two-dimensional radial massive Dirac wells"
author: "Michaël Perreault"
description: "Closed-form lower-edge coupling ladder, all-mass channel pairing, sharp L^2 endpoint classification, Schur-complement crossing count, and certified rational sech^2 enclosure for two-dimensional radial massive Dirac wells."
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
header_title: "Two-dimensional radial massive Dirac wells"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We determine the exact lower-edge ($E = -m$) threshold coupling spectrum for a single-valley two-dimensional radial massive Dirac fermion ($m > 0$) in an attractive electrostatic well $V(r) = -v W(r)$ ($v > 0$, $W > 0$) across all integer angular channels $\ell = \kappa - 1/2 \in \mathbb{Z}$. For the Lorentzian well $W(r) = (1 + r^2)^{-1}$, an algebraic Jacobi pullback yields the exact threshold coupling tower $v_n(\ell) = A + m + \sqrt{m^2 + 2mA + (\ell+1)^2}$ ($A = 2n + |\ell| + 1$, $n \ge 0$) and the universal all-mass channel pairing $v_n(-\ell - 2) = v_{n+1}(\ell)$ ($\ell \ge 0$). Asymptotic expansion classifies $L^2((0,\infty), r\,dr)^2$ normalizability sharply by $s = \sqrt{(\ell+1)^2 + 2mv} > 1$, showing that only $\ell = -1$ fails when $2m(A + 1) \le 1$. Via the threshold form $H_v$ and gap Schur complement $H_{v,\delta}$ ($E = -m + \delta$, $\delta \to 0^+$), the negative Morse index counts $\{n \ge 0 : v_n(\ell) < v\}$ and transfers monotonically to decaying $W_1 \le W_2$. For $W(r) = \mathrm{sech}^2(r)$ at $m = 1, \ell = 0$, polynomial completion of the square and a factorial-tail Gaussian trial bound certify $17/4 < v_0^{\mathrm{sech}^2}(0) < 219/50$, with the algebraic cores checked in Lean 4 and sampled bounds cross-checked in zero-`libm` C99 interval arithmetic.

**Keywords.** two-dimensional Dirac operator, massive fermion, threshold bound states, Jacobi polynomials, endpoint classification, Sturm-Liouville Schur complement, interval arithmetic, Lean 4.

**MSC 2020.** 35P15, 35Q41, 81Q05, 81Q10.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822581](https://doi.org/10.5281/zenodo.25822581). Preprint. CC BY 4.0.*

# Introduction {#sec.intro}

Two-dimensional massive Dirac fermions in smooth radially symmetric electrostatic potentials $V(r) = -v W(r)$ model gapped graphene quantum dots, topological insulator interfaces, and planar relativistic bound-state problems [Tha92, DSP11]. When an attractive potential well deepens ($v > 0$), bound-state eigenvalues descend from the upper continuum edge $+m$ across the spectral gap $(-m, m)$ and reach the lower continuum threshold $E = -m$ at critical coupling constants $v_n(\ell)$. Understanding the exact values of these lower-edge threshold couplings, whether the resulting threshold spinor remains square-integrable under the planar radial measure $r\,dr$, and how the crossing count behaves for short-range wells such as $W(r) = \mathrm{sech}^2(r)$ is fundamental to planar supercriticality.

In the massless limit $m = 0$, Downing, Stone, and Portnoi [DSP11] solved the zero-energy radial Dirac equation in a Lorentzian well $W(r) = (1 + r^2)^{-1}$ via hypergeometric truncation, identifying threshold degeneracies and marginal $1/r$ tails, and Correa, Inzunza, and Jakubský [CIJ24] explained the massless zero-mode degeneracy through supersymmetric shape invariance. Related waveguide and variable-phase studies include Stone, Downing, and Portnoi [SDP12] and Hartmann and Portnoi [HP17] for Cartesian channels, Hartmann and Portnoi [HP14] for one-dimensional hyperbolic-secant potentials, and Downing, Pearce, Churchill, and Portnoi [DPCP15] for variable-phase radial traps without a mass gap. For massive radial Dirac operators, Hall and Zorin [HZ14, HZ15] established Prüfer-angle oscillation and comparison theorems strictly inside the spectral gap $(-m, m)$. Most recently, Manukyan and Ishkhanyan [MI26] analyzed massive radial Lorentzian wells near the upper continuum edge $E \to +m$ at fixed coupling, proving geometric eigenvalue accumulation while explicitly distinguishing the real-order behavior at the lower edge $E = -m$.

A literature search conducted on 30 December 2026 across arXiv, Crossref, Zenodo (partial on one query), GitHub, Hexagon, targeted proof-body inspection, and the static Lean Zulip archive through 25 October 2026 (with OpenAlex returning HTTP 429 rate-limit errors, and Google Scholar, MathSciNet, and zbMATH not separately searched) found no prior work establishing the closed-form massive lower-edge Lorentzian tower $v_n(\ell)$, the universal all-mass channel pairing $v_n(-\ell-2) = v_{n+1}(\ell)$, the sharp $s > 1$ endpoint transition at $\ell = -1$, or a certified rational enclosure for the hyperbolic-secant $\mathrm{sech}^2(r)$ threshold coupling.

We resolve all four questions for a single-valley two-dimensional radial massive Dirac operator ($m > 0$) in angular momentum channel $\ell = \kappa - 1/2 \in \mathbb{Z}$, writing $D_\ell f := f' - (\ell/r) f$ so that at $E = -m$ the regular-origin threshold system takes the form
$$D_\ell f = -v W(r) g, \qquad g' + \frac{\ell+1}{r} g = \bigl(v W(r) - 2m\bigr) f.$$
Our main results are summarized in the following four theorems.

```{=latex}
\begin{theorem}[Exact Lorentzian threshold ladder and channel pairing]\label{thm.lorentzian}
Let $m > 0$, $v > 0$, $\ell \in \mathbb{Z}$, and $W(r) = (1 + r^2)^{-1}$. Setting $x = r^2$, $t = x/(1 + x)$, $h = |\ell|$, $s = \sqrt{(\ell+1)^2 + 2mv}$, and $b = (h + 1 + s)/2$, the substitution $f(r) = r^h (1 + x)^{-b} F(t)$ pulls the eliminated second-order threshold equation back to the Jacobi hypergeometric equation
\[t(1 - t)F'' + \bigl[h + 1 - (h + s + 2)t\bigr]F' + \left(\frac{v^2}{4} - b^2\right)F = 0.\]
The regular-origin solution avoids the growing or mass-divergent $r^{-1+s}$ branch at infinity if and only if $b - v/2 = -n$ for some integer $n \ge 0$, yielding the exact closed-form threshold coupling tower
\[v_n(\ell) = A + m + \sqrt{m^2 + 2mA + (\ell + 1)^2}, \qquad A := 2n + |\ell| + 1 \quad (n \ge 0).\]
For every $\ell \in \mathbb{Z}_{\ge 0}$, every radial index $n \ge 0$, and every mass $m > 0$, the exact channel pairing
\[v_n(-\ell - 2) = v_{n+1}(\ell)\]
holds identically, and these are the only all-mass distinct-channel degeneracies.
\end{theorem}
```

<!-- statement
id: thm-lorentzian
label: PROVED
certificate: [results/c99_cert_output.txt, results/python_verify.txt]
-->

Next, we classify exact square-integrability of the selected threshold spinor $(f, g)$ under the planar radial measure $r\,dr$.

```{=latex}
\begin{theorem}[Sharp $L^2(r\,dr)$ endpoint classification]\label{thm.endpoint}
Let $m > 0$, $\ell \in \mathbb{Z}$, $n \ge 0$, and $W(r) = (1 + r^2)^{-1}$ at the threshold coupling $v = v_n(\ell)$. On the selected branch, as $r \to \infty$,
\[f(r) \sim C r^{-1-s}, \qquad g(r) \sim \frac{C(1 + s + \ell)}{v}\,r^{-s},\]
with $C \neq 0$ and $1 + s + \ell > 0$ for every $m > 0$. Consequently, $(f, g) \in L^2((0, \infty), r\,dr)^2$ if and only if $s > 1$. For all $\ell \neq -1$, $s > 1$ holds unconditionally; for $\ell = -1$ ($\kappa = -1/2$),
\[s > 1 \iff 2m(A + 1) > 1 \qquad (A = 2n + 2),\]
with marginal logarithmic divergence $s = 1$ at $m = 1/(2(A + 1))$ ($m = 1/6$ for $n = 0$) and strictly non-$L^2$ threshold spinors for $0 < m < 1/(2(A + 1))$.
\end{theorem}
```

<!-- statement
id: thm-endpoint
label: PROVED
certificate: [results/c99_cert_output.txt]
-->

Because non-$L^2$ endpoint behavior occurs both at small mass in $\ell = -1$ and for rapidly decaying potentials such as $W(r) = \mathrm{sech}^2(r)$, we formulate the threshold count without assuming a normalized zero mode or an endpoint phase convention at infinity.

```{=latex}
\begin{theorem}[Threshold form-index, gap Schur complement, and monotonicity]\label{thm.count}
For any positive continuous bounded weight $W > 0$ on $[0, \infty)$ and $m > 0$, define the threshold quadratic form on regular compactly supported radial tests $f \in \mathcal{C}_\ell$ by
\[H_v[f] := \int_0^\infty \left(\frac{|D_\ell f|^2}{v W(r)} + \bigl(2m - v W(r)\bigr)|f|^2\right) r\,dr,\]
completed in the form norm $\|f\|_{H_v}^2 := \int_0^\infty (|D_\ell f|^2/(vW) + 2m|f|^2)\,r\,dr$, and for $E = -m + \delta$ ($0 < \delta < 2m$) define the gap Schur complement
\[H_{v,\delta}[f] := \int_0^\infty \left(\frac{|D_\ell f|^2}{\delta + v W(r)} + \bigl(2m - \delta - v W(r)\bigr)|f|^2\right) r\,dr.\]
Then:
\begin{enumerate}[label=(\arabic*)]
\item For Lorentzian $W(r) = (1 + r^2)^{-1}$, the negative Morse index $\mathrm{ind}_-(H_v)$ equals $\#\{n \ge 0 : v_n(\ell) < v\}$ (with zero negative index for $v \le 2m$), and for every fixed $v \notin \{v_n(\ell)\}$ the negative index of $H_{v,\delta}$ equals $\mathrm{ind}_-(H_v)$ for all sufficiently small $\delta > 0$.
\item If $0 < W_1(r) \le W_2(r)$ pointwise for all $r \ge 0$, then $H_{v,\delta}^{(W_1)}[f] \ge H_{v,\delta}^{(W_2)}[f]$ on $\mathcal{C}_\ell$ for every $0 < \delta < 2m$ (and $H_v^{(W_1)}[f] \ge H_v^{(W_2)}[f]$). Whenever $W_1, W_2$ additionally satisfy $W_j(r) \to 0$ as $r \to \infty$, the gap crossing thresholds $v_n^{(W_j)}(\ell; \delta) := \inf\{v > 0 : \mathrm{ind}_-(H_{v,\delta}^{(W_j)}) \ge n + 1\}$ are finite, increase monotonically as $\delta \to 0^+$ to finite limits $v_n^{(W_j)}(\ell)$, and satisfy $v_n^{(W_1)}(\ell) \ge v_n^{(W_2)}(\ell)$. In particular, $v_n^{\mathrm{sech}^2}(\ell) \ge v_n^{\mathrm{Lor}}(\ell)$ for all $n \ge 0$ and $\ell \in \mathbb{Z}$.
\end{enumerate}
\end{theorem}
```

<!-- statement
id: thm-count
label: PROVED
-->

Finally, we trap the ground-state lower-edge crossing coupling for the hyperbolic-secant well $W(r) = \mathrm{sech}^2(r)$ at $m = 1, \ell = 0$ inside an explicit rational interval of width $0.13$.

```{=latex}
\begin{theorem}[Certified rational enclosure for $W(r) = \mathrm{sech}^2(r)$ at $m = 1, \ell = 0$]\label{thm.sech2}
For $W(r) = \mathrm{sech}^2(r)$, $m = 1$, and $\ell = 0$, the first gap-crossing coupling $v_0^{\mathrm{sech}^2}(0) := \lim_{\delta \to 0^+} v_0^{\mathrm{sech}^2}(0; \delta)$ satisfies the strict rational enclosure
\[\frac{17}{4} = 4.25 < v_0^{\mathrm{sech}^2}(0) < \frac{219}{50} = 4.38.\]
Specifically, at $v = 17/4$, completing the square with the polynomial Riccati multiplier $K(r) = r(a + b r^2 + c r^4)$ ($a = 113/100$, $b = 3/10$, $c = 11/200$), truncated continuously at the fixed outer radius $R = 10$, leaves a strictly positive uniform floor, proving $H_{v',\delta} > 0$ for a fixed $v' > 17/4$ and all sufficiently small $\delta > 0$; at $v = 219/50$, the Gaussian test $f(r) = \exp(-2r^2)$ gives $2v H_v[f] \le 10385663/6320160 + v/2 - v^2/5 < 0$, persisting under compact cutoff, slightly smaller $v'' < 219/50$, and all $\delta > 0$.
\end{theorem}
```

<!-- statement
id: thm-sech2
label: PROVED
certificate: [results/c99_cert_output.txt, results/python_verify.txt]
-->

The rest of the paper is organized as follows. Section 2 derives the radial Dirac elimination, the algebraic Jacobi pullback, and Theorem 1.1. Section 3 proves the asymptotic tail formulas and Theorem 1.2. Section 4 establishes the quadratic-form Morse index, the gap Schur-complement limit, and the comparison inequality of Theorem 1.3. Section 5 proves Theorem 1.4 and presents the Lean 4, zero-`libm` C99 interval, and pure-Python RK45 shooting verifications.

# Radial reduction and exact Lorentzian spectrum {#sec.lorentzian}

Consider the single-valley two-dimensional massive Dirac Hamiltonian in polar coordinates $(r, \theta)$ with mass $m > 0$ and attractive radial electrostatic potential $V(r) = -v W(r)$ ($v > 0$, $W > 0$ continuous and bounded on $[0, \infty)$). Expanding in partial waves labeled by total angular momentum $\kappa \in \mathbb{Z} + \frac{1}{2}$, we set the integer channel index $\ell := \kappa - \frac{1}{2} \in \mathbb{Z}$ and write the two-component radial spinor as $(f(r), g(r))^T$ relative to the radial measure $r\,dr$ [Tha92]. At energy $E \in [-m, m)$, the radial eigenvalue equations are
$$f' - \frac{\ell}{r} f = -(E + m + v W(r)) g, \qquad g' + \frac{\ell + 1}{r} g = (E - m + v W(r)) f.$$
At the lower continuum threshold $E = -m$, setting $D_\ell f := f' - (\ell/r) f$, this reduces to
$$D_\ell f = -v W(r) g, \qquad g' + \frac{\ell + 1}{r} g = \bigl(v W(r) - 2m\bigr) f.$$

By integrating $(r^{\ell+1} g)' = (v W(r) - 2m) r^{\ell+1} f$ (for $\ell \ge 0$) or $(r^j f)' = -v W(r) r^j g$ (for $\ell = -j < 0$) from $r = 0$, the regular-origin solution splits into two sectors according to the sign of $\ell$. When $\ell \ge 0$, regularity fixes $f(r) = r^\ell(1 + o(1))$ and $g(r) = \frac{v W(0) - 2m}{2\ell + 2} r^{\ell + 1} + o(r^{\ell + 1})$ (for even analytic $W$ such as $(1+r^2)^{-1}$ and $\mathrm{sech}^2(r)$, the error is $O(r^2)$, and if $v W(0) = 2m$ then $g$ begins at $O(r^{\ell+3})$). When $\ell = -j < 0$ ($j \ge 1$), regularity requires $g(r) = r^{j-1}(1 + o(1))$ and $f(r) = -\frac{v W(0)}{2j} r^j(1 + o(1))$. In both sectors, for analytic even $W$ such as $(1+r^2)^{-1}$, writing $f(r) = r^\ell y(x)$ with $x = r^2$ keeps $y(x)$ real-analytic on $[0, \infty)$ (with $y(x) = O(1)$ for $\ell \ge 0$ and $y(x) = O(x^{|\ell|})$ for $\ell < 0$, normalizing $F(0) = 1$ after factoring out $r^h$).

```{=latex}
\begin{lemma}[Second-order elimination and Jacobi pullback]\label{lem.pullback}
For $W(r) = (1 + r^2)^{-1}$ and $f(r) = r^\ell y(x)$ ($x = r^2$, $r > 0$), eliminating $g = -(1 + x) D_\ell f / v$ yields
\[x(1 + x) y''(x) + \bigl[\ell + 1 + (\ell + 2)x\bigr] y'(x) + \left(\frac{v^2}{4(1+x)} - \frac{mv}{2}\right) y(x) = 0.\]
Writing $h := |\ell|$, $u := (h - \ell)/2 \in \{0, -\ell\}$, $s := \sqrt{(\ell+1)^2 + 2mv}$, $b := (h + 1 + s)/2$, $t := x/(1 + x)$, and $y(x) = x^u (1 + x)^{-b} F(t)$, the radial residual $\mathcal{R}_{\mathrm{rad}}[F]$ (obtained after factoring out $x^u (1 + x)^{-b}$) and the Jacobi residual $\mathcal{R}_{\mathrm{Jac}}[F]$ satisfy the exact algebraic identity $(1 + x)\,\mathcal{R}_{\mathrm{rad}}[F] = \mathcal{R}_{\mathrm{Jac}}[F]$.
\end{lemma}
```

<!-- statement
id: lem-pullback
label: PROVED
certificate: [results/python_verify.txt]
-->

```{=latex}
\begin{proof}
Since $D_\ell(r^\ell y(r^2)) = 2 r^{\ell+1} y'(x)$, we have $g = -(2/v)(1 + x) r^{\ell+1} y'(x)$. Substituting $g$ into $g' + (\ell+1)g/r = (v/(1+x) - 2m) r^\ell y(x)$ and multiplying by $-v/(4 r^\ell)$ produces the stated second-order ODE for $y(x)$. Next, note that $u(u + \ell) = 0$, $2u + \ell = h$, and $h^2 = \ell^2$ for every $\ell \in \mathbb{Z}$. Setting $L(x) = u/x - b/(1+x)$, $t'(x) = (1+x)^{-2}$, and $t''(x) = -2(1+x)^{-3}$, the logarithmic product rule gives
\[y'/y_{\mathrm{pref}} = L F + t' F', \qquad y''/y_{\mathrm{pref}} = (L^2 + L') F + (2 L t' + t'') F' + (t')^2 F'',\]
where $y_{\mathrm{pref}} := x^u (1 + x)^{-b}$. Substituting these expressions into $\mathcal{R}_{\mathrm{rad}}[F]$ and using $4b^2 - 4b(h + 1) = s^2 - (h + 1)^2 = 2mv - 4u(u + \ell + 1)$ reduces $(1 + x)\mathcal{R}_{\mathrm{rad}}[F]$ identically to
\[t(1 - t)F'' + \bigl[h + 1 - (h + s + 2)t\bigr]F' + \left(\frac{v^2}{4} - b^2\right)F = \mathcal{R}_{\mathrm{Jac}}[F].\]
This algebraic pullback identity is formalized for arbitrary jets $(F, F', F'')$ in Lean 4 (\texttt{jacobi\_pullback}).
\end{proof}
```

We can now prove Theorem 1.1 directly from the Jacobi normal form.

```{=latex}
\begin{proof}[Proof of Theorem~\ref{thm.lorentzian}]
The differential operator in $\mathcal{R}_{\mathrm{Jac}}[F] = 0$ is the standard Gauss hypergeometric equation with parameters $\alpha = b - v/2$, $\beta = b + v/2$, and $\gamma = h + 1 \ge 1$ [AS64, Ch.~15]. At $t = 0$ ($r = 0$), the unique analytic branch normalized by $F(0) = 1$ is $F(t) = {}_2F_1(b - v/2,\, b + v/2;\, h + 1;\, t)$, matching $f(r) \sim r^h = r^{\ell + 2u}$ in both $\ell \ge 0$ ($u = 0$) and $\ell < 0$ ($u = -\ell$). Since $\gamma - \alpha - \beta = h + 1 - 2b = -s < 0$, Euler's transformation followed by Gauss's summation theorem at $t = 1$ [AS64, Eqs.~15.3.3, 15.1.20] (interpreted via $1/\Gamma$, and valid for all $s > 0$ via the transformed connection expansion around $t = 1$, whose singular $(1-t)^{-s}$ mode dominates whenever $1/\Gamma(b - v/2) \neq 0$) yields
\[{}_2F_1(\alpha, \beta; \gamma; t) = (1 - t)^{-s}\,\frac{\Gamma(h + 1)\Gamma(s)}{\Gamma(b - v/2)\Gamma(b + v/2)}\bigl(1 + o(1)\bigr) + O(1) \qquad (t \to 1^-).\]
Because $f(r) = r^h (1 + x)^{-b} F(t)$ and $r^h (1 + x)^{-b} (1 - t)^{-s} = r^h (1 + x)^{(s - h - 1)/2} \sim r^{s - 1}$, the unwanted $r^{s - 1}$ branch fails the mass integral $\int |f|^2 r\,dr$ for every $s > 0$ because $\int_1^\infty r^{2s - 1}\,dr = \infty$ for all $s > 0$. Since $b + v/2 > 0$ for all $v > 0, m > 0$, the coefficient $1/\Gamma(b - v/2)$ vanishes if and only if $b - v/2 = -n$ for some integer $n \ge 0$. Under truncation, $F(t) = \frac{n!}{(h+1)_n} P_n^{(h, s)}(1 - 2t)$ in terms of the Jacobi polynomials $P_n^{(h, s)}$ orthogonal with weight $t^h(1-t)^s$ on $(0, 1)$, which satisfy $F(1) = (-1)^n (s+1)_n / (h+1)_n \neq 0$ and have $n$ simple roots in $(0, 1)$ [Sze75, Ch.~4].

Setting $A := 2n + h + 1 = 2n + |\ell| + 1$, the truncation condition $b - v/2 = -n$ reads $v = A + s = A + \sqrt{(\ell + 1)^2 + 2mv}$ with $v > A$. As formalized in Lean 4 (\texttt{truncation\_iff}), for $m > 0, A > 0, B = (\ell+1)^2 \ge 0$, the equation $v = A + \sqrt{B + 2mv}$ with $v > A$ is equivalent to $(v - A - m)^2 = m^2 + 2mA + B$ with $v > A + m$, selecting the unique admissible positive root
\[v_n(\ell) = A + m + \sqrt{m^2 + 2mA + (\ell + 1)^2}.\]
For any $\ell \ge 0$ and $n \ge 0$, replacing $(\ell, n)$ by $(-\ell - 2, n)$ versus $(\ell, n + 1)$ gives $A_1 = 2n + |-\ell - 2| + 1 = 2n + \ell + 3 = 2(n+1) + |\ell| + 1 = A_2$ and $(-\ell - 2 + 1)^2 = (-\ell - 1)^2 = (\ell + 1)^2$, proving $v_n(-\ell - 2) = v_{n+1}(\ell)$ for all $m > 0$ (\texttt{paired\_channels}). Finally, if $v_{n_1}(\ell_1) = v_{n_2}(\ell_2)$ holds for all $m > 0$, expanding $v_n(\ell) - 2m = 2A + O(1/m)$ as $m \to \infty$ forces $A_1 = A_2$, and then comparing the squared radical $m^2 + 2mA + (\ell + 1)^2$ forces $(\ell_1 + 1)^2 = (\ell_2 + 1)^2$; for distinct $\ell_1 \neq \ell_2$ this yields $\ell_1 + \ell_2 = -2$ and hence the stated pairing.
\end{proof}
```

Figure 1(a) plots the Lorentzian threshold ladder $v_n(\ell)$ against the Dirac mass $m$, confirming exact analytical agreement with pure-Python adaptive Dormand-Prince RK45 radial shooting and highlighting the overlapping paired branch $v_0(-2) \equiv v_1(0)$.

![Exact Lorentzian threshold coupling ladder and sharp $L^2(r\,dr)$ endpoint transition. Panel (a) plots the closed-form threshold couplings $v_n(\ell)$ versus mass $m$ for $n = 0$ ($\ell = 0, -1, 1$) and the overlapping paired branches $v_1(0) \equiv v_0(-2)$ (solid teal and dashed gold), overlaid with adaptive RK45 shooting roots (black circles). Panel (b) plots the decay exponent $s = \sqrt{2 m v_n(-1)}$ in the $\ell = -1$ channel for $n = 0, 1$, showing the sharp transition across $s = 1$ at $m_* = 1/6$ ($n=0$) and $m_* = 1/10$ ($n=1$) separating non-$L^2$ threshold states ($s \le 1$, pink region) from $L^2(r\,dr)$ bound states ($s > 1$, blue region).](figures/fig1_lorentzian_ladder.pdf)

<!-- audio-description
Two-panel figure. Panel (a) plots the closed-form Lorentzian lower-edge threshold couplings v_n(l) over mass m in [0.05, 2.05] for l = 0, -1, 1 at n = 0 and the overlapping paired curves v_1(0) and v_0(-2), overlaid with adaptive RK45 shooting points at m in {0.5, 1.0, 2.0}. Panel (b) plots s = sqrt(2 m v_n(-1)) versus mass m in [0.015, 0.45] for n = 0 and n = 1 against a horizontal reference line s = 1, shading s <= 1 in pale pink and s > 1 in pale blue, with critical masses highlighted at (1/6, 1) and (1/10, 1).
-->

These paired threshold branches and transitional masses are further analyzed in the asymptotic spinor classification next.

# Sharp endpoint classification {#sec.endpoint}

When $b - v/2 = -n$, $F(t)$ is a polynomial of degree $n$ satisfying $F(1) \neq 0$, so term-by-term differentiation of the convergent expansion in $r^{-2}$ yields the exact asymptotic decay of both spinor components $(f, g)$ as $r \to \infty$ and classifies membership in $L^2((0, \infty), r\,dr)^2$.

```{=latex}
\begin{proof}[Proof of Theorem~\ref{thm.endpoint}]
At $v = v_n(\ell)$, the selected polynomial $F(t) = c_n P_n^{(h, s)}(1 - 2t)$ satisfies $C := F(1) \neq 0$ and $F(t) = C + O(1 - t) = C + O(r^{-2})$ as $r \to \infty$, with $t'(r) = 2r(1+r^2)^{-2} = O(r^{-3})$. Because $h + 1 - 2b = -s$, we have
\[f(r) = r^h (1 + r^2)^{-(h + 1 + s)/2} F(t) = C r^{-1 - s}\bigl(1 + O(r^{-2})\bigr).\]
Differentiating $f(r)$ termwise gives $f'(r) = -C(1 + s) r^{-2 - s}(1 + O(r^{-2}))$, so
\[D_\ell f(r) = f'(r) - \frac{\ell}{r} f(r) = -C(1 + s + \ell) r^{-2 - s}\bigl(1 + O(r^{-2})\bigr).\]
Using $g(r) = -(1 + r^2) D_\ell f(r) / v$, we obtain the exact leading lower-component tail
\[g(r) = \frac{C(1 + s + \ell)}{v}\,r^{-s}\bigl(1 + O(r^{-2})\bigr).\]
We claim that $1 + s + \ell > 0$ for every $\ell \in \mathbb{Z}$, $m > 0$, and $v > 0$. Indeed, when $\ell \ge -1$, $1 + \ell \ge 0$ and $s > 0$ imply $1 + s + \ell > 0$. When $\ell \le -2$, $-(\ell + 1) > 0$ and $2mv > 0$ imply $s = \sqrt{(\ell + 1)^2 + 2mv} > |\ell + 1| = -1 - \ell$, so $1 + s + \ell > 0$ strictly as well.

Under the planar radial measure $r\,dr$, we have $|f(r)|^2 r \sim |C|^2 r^{-1 - 2s}$, which is integrable at infinity for all $s > 0$, whereas $|g(r)|^2 r \sim |C|^2 (1 + s + \ell)^2 v^{-2} r^{1 - 2s}$ is integrable at infinity if and only if $1 - 2s < -1$, that is, $s > 1$. When $s = 1$, $|g(r)|^2 r \sim c / r$, so the radial integral $\int_1^\infty |g(r)|^2 r\,dr$ diverges logarithmically (even though $r|g(r)|^2 = O(1/r) \to 0$).

Now examine $s = \sqrt{(\ell + 1)^2 + 2mv}$ across $\ell \in \mathbb{Z}$. For $\ell \neq -1$, $|\ell + 1| \ge 1$ and $2mv > 0$ immediately force $s > 1$. For $\ell = -1$ ($\kappa = -1/2$), $(\ell + 1)^2 = 0$, so $s = \sqrt{2mv}$ with $A = 2n + 2$ and $v = A + m + \sqrt{m^2 + 2mA}$. As formalized in Lean 4 (\texttt{marginal\_iff}), for $m > 0$ and $A > 0$,
\[s > 1 \iff 2mv > 1 \iff 2m(A + 1) > 1.\]
In particular, at $m = 1/(2(A + 1))$, we have $m^2 + 2mA = (1 - m)^2$ with $m < 1$, giving $v = A + 1$ and $s = 1$ (marginal logarithmic divergence: $m = 1/6, v_0 = 3$ for $n = 0$, and $m = 1/10, v_1 = 5$ for $n = 1$), whereas for $0 < m < 1/(2(A + 1))$ we obtain $s < 1$ and a strictly non-$L^2$ threshold spinor (for example, $m = 1/10, n = 0$ gives $v_0(-1) \approx 2.740312$ and $s \approx 0.740312 < 1$).
\end{proof}
```

Figure 1(b) displays this sharp mass-induced endpoint transition in the $\ell = -1$ channel, contrasting with the massless case $m = 0$ where the gap closes and $\ell = 0$ is non-$L^2$ while $\ell \le -2$ recovers integrability by coefficient cancellation $1 + |\ell + 1| + \ell = 0$.

# Threshold form index and gap Schur-complement count {#sec.count}

To relate the exact threshold couplings to bound-state crossings inside the gap $E = -m + \delta$ ($0 < \delta < 2m$) and compare distinct potentials without relying on a limiting phase angle at infinity, we work with the threshold quadratic form $H_v$ and the gap Schur complement $H_{v,\delta}$.

Let $\mathcal{C}_\ell := C_c^\infty((0, \infty))$ when $\ell \le -1$, and for $\ell \ge 0$ let $\mathcal{C}_\ell$ denote smooth functions on $[0, \infty)$ compactly supported in $[0, \infty)$ of the form $f(r) = r^\ell \phi(r^2)$ with $\phi \in C_c^\infty([0, \infty))$. On the global core $\mathcal{C}_\ell$, expanding $|D_\ell f|^2 = |f'|^2 + \ell^2 |f|^2/r^2 - \frac{\ell}{r} (|f|^2)'$ and integrating by parts on $(0, \infty)$ gives zero boundary contribution at both $r = 0$ (where $\ell = 0$ or $f(0) = 0$) and $r = \infty$ (by compact support), yielding the global identity
$$\int_0^\infty |D_\ell f|^2 r\,dr = \int_0^\infty \left(|f'|^2 + \frac{\ell^2}{r^2} |f|^2\right) r\,dr \qquad (\forall f \in \mathcal{C}_\ell).$$
Consequently, the planar spinor-harmonic lift $\psi(r,\theta) := f(r) e^{i\ell\theta}$ satisfies $\int_{\mathbb{R}^2} |\nabla \psi|^2\,dx = 2\pi \int_0^\infty |D_\ell f|^2 r\,dr$, so the form norm $\|f\|_{H_v}$ on $\mathcal{C}_\ell$ controls the planar $H^1(\mathbb{R}^2)$ norm of $\psi$ (modulo $2\pi$ and bounded $W \le W_{\max}$) [Tha92].

```{=latex}
\begin{lemma}[Compactness and finite negative spectrum of $H_v$ and $H_{v,\delta}$]\label{lem.form}
Let $m > 0$, $v > 0$, and let $W > 0$ be continuous and bounded on $[0, \infty)$ with $W(r) \le W_{\max}$. Then:
\begin{enumerate}[label=(\arabic*)]
\item If $v W_{\max} \le 2m$, then $H_v[f] \ge 0$ for all $f \in \mathcal{C}_\ell$, so $\mathrm{ind}_-(H_v) = 0$.
\item If in addition $W(r) \to 0$ as $r \to \infty$, then multiplication by $\sqrt{W}$ is form-compact relative to the closed positive form $Q_v[f] := \int_0^\infty (|D_\ell f|^2/(v W) + 2m |f|^2)\,r\,dr$, so the essential spectrum of the associated operator is bounded below by $2m > 0$ and $\mathrm{ind}_-(H_v) < \infty$. Similarly, for fixed $0 < \delta < 2m$, the gap form $H_{v,\delta}$ has essential spectrum bounded below by $2m - \delta > 0$ and finite negative index $\mathrm{ind}_-(H_{v,\delta}) < \infty$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-form
label: PROVED
-->

```{=latex}
\begin{proof}
Part (1) is immediate from $2m - v W(r) \ge 2m - v W_{\max} \ge 0$ and $|D_\ell f|^2 / (v W) \ge 0$. For part (2), since $W(r) \le W_{\max}$, the global identity $\int_0^\infty |D_\ell f|^2 r\,dr = \int_0^\infty (|f'|^2 + \ell^2 |f|^2/r^2)\,r\,dr$ implies that $Q_v[f]$ controls the full planar $H^1(\mathbb{R}^2)$ norm of $\psi(r,\theta) = f(r) e^{i\ell\theta}$:
\[\frac{1}{v W_{\max}} \|\nabla \psi\|_{L^2(\mathbb{R}^2)}^2 + 2m \|\psi\|_{L^2(\mathbb{R}^2)}^2 \le 2\pi Q_v[f].\]
For any $L > 0$, Rellich-Kondrachov compactness on the bounded disc $B_L(0) \subset \mathbb{R}^2$ embeds $\mathcal{D}(Q_v)$ compactly into $L^2((0, L), W r\,dr)$, while on $[L, \infty)$ we have $\int_L^\infty W |f|^2 r\,dr \le (\sup_{r \ge L} W(r)) \frac{1}{2m} Q_v[f]$. Since $\sup_{r \ge L} W(r) \to 0$ as $L \to \infty$, multiplication by $\sqrt{W}$ is $Q_v$-form-compact, so $H_v = Q_v - v W$ has essential spectrum in $[2m, \infty)$ and finite discrete negative spectrum. Replacing $v W$ in the denominator by $\delta + v W$ and $2m$ by $2m - \delta$ leaves $\delta + v W \le \delta + v W_{\max}$ and $2m - \delta > 0$, giving the same relative compactness and essential lower bound $2m - \delta > 0$ for $H_{v,\delta}$.
\end{proof}
```

We now prove Theorem 1.3, identifying the negative Morse index of $H_v$, its convergence from the gap Schur complement $H_{v,\delta}$, and the pointwise potential comparison inequality.

```{=latex}
\begin{proof}[Proof of Theorem~\ref{thm.count}]
First consider the Lorentzian weight $W(r) = (1 + r^2)^{-1}$. By Lemma~\ref{lem.form}, $H_v$ has finite negative spectrum starting empty on $(0, 2m]$, with common form domain $\mathcal{D}(H_v)$ and locally equivalent positive norms on compact intervals of $v > 0$. Moreover, $H_v[f]$ is strictly decreasing in $v$ on every non-zero $f \in \mathcal{D}(H_v)$ because $\frac{d}{dv} H_v[f] = -\int_0^\infty (|D_\ell f|^2/(v^2 W) + W |f|^2)\,r\,dr < 0$, so each negative eigenvalue is continuous and strictly decreasing in $v$. Defining $g := -D_\ell f / (v W)$, integrating the first variation $\int_0^\infty (D_\ell \phi)(D_\ell f)/(vW)\,r\,dr = \int_0^\infty \phi (g' + (\ell + 1)g/r)\,r\,dr$ by parts on $\phi \in \mathcal{C}_\ell$ (for which $r g \bar{\phi}$ vanishes at $r = 0$ and by compact support) and extending by density shows that $f \in \ker H_v$ if and only if $(f, g)$ solves the regular-origin threshold Dirac equation weakly on $(0, \infty)$; indeed, any linearly independent origin-singular solution behaves as $r^{-h}$ ($h \ge 1$, violating $\int |f|^2 r\,dr < \infty$) or $\log r$ ($h = 0$, violating $\int |f'|^2 r\,dr < \infty$). By Lemma~\ref{lem.pullback}, the regular-origin solution lies in $\mathcal{D}(H_v)$ if and only if $v = v_n(\ell)$ for some $n \ge 0$ (selecting the polynomial branch $f(r) \sim C r^{-1-s}$). Indeed, the unwanted $r^{-1+s}$ branch diverges in $\int |f|^2 r\,dr$ for all $s > 0$, whereas on the selected branch we have $f(r) \sim C r^{-1-s}$ and $D_\ell f(r) \sim -C(1+s+\ell) r^{-2-s}$. Taking a smooth outer cutoff $\chi(r/R)$ supported on $[0, 2R]$ (and, when $\ell = -j < 0$, an inner cutoff $\eta(r/\varepsilon)$ supported on $[\varepsilon, \infty)$ with $f = O(r^j)$, whose derivative error is $O(\varepsilon^{2j}) \to 0$ as $\varepsilon \to 0^+$), the outer annulus error satisfies
\[\int_R^{2R} \left(\frac{|D_\ell f|^2}{v W} + \frac{|f|^2 |\chi'(r/R)|^2}{R^2\, v W} + 2m |f|^2\right) r\,dr = O(R^{-2s}) \to 0 \qquad (R \to \infty)\]
for every $s > 0$ (using $1/W = 1 + r^2$), placing $f \in \mathcal{D}(H_v)$ even when $s \le 1$ and $g \notin L^2$. Since each kernel is simple and $\frac{d}{dv} H_v[f] < 0$ on $\ker H_v$, $\mathrm{ind}_-(H_v)$ increases by $1$ across each simple root $v_n(\ell)$ and equals $\#\{n \ge 0 : v_n(\ell) < v\}$.

Next, at $E = -m + \delta$ ($0 < \delta < 2m$), set $p_\delta(r) := \delta + v W(r)$. At fixed $\delta > 0$, $p_\delta$ and $1/p_\delta$ are bounded above and below by positive constants, so $g = -D_\ell f / p_\delta \in L^2(r\,dr)$ for every $f \in \mathcal{D}(H_{v,\delta})$, and $\ker H_{v,\delta}$ matches regular $L^2$ gap eigenstates. Let $v \notin \{v_n(\ell)\}$ be fixed and $N := \mathrm{ind}_-(H_v)$. On $\mathcal{C}_\ell$, $H_{v,\delta} \le H_v$, so testing on an $N$-dimensional compactly supported negative subspace of $H_v$ yields $\mathrm{ind}_-(H_{v,\delta}) \ge N$ for every $\delta > 0$. Conversely, suppose $\mathrm{ind}_-(H_{v,\delta_k}) \ge N + 1$ along a sequence $\delta_k \to 0^+$. Let $V_k$ be an $(N+1)$-dimensional non-positive subspace for $H_{v,\delta_k}$ equipped with an orthonormal basis $\{f_{k,1}, \dots, f_{k,N+1}\}$ in the weighted Hilbert space $L^2((0, \infty), p_{\delta_k} r\,dr)$. For every unit vector $f_k = \sum_{j=1}^{N+1} c_j f_{k,j}$ ($\sum |c_j|^2 = 1$), $H_{v,\delta_k}[f_k] \le 0$ gives the uniform energy bound
\[\int_0^\infty \left(\frac{|D_\ell f_k|^2}{\delta_k + v W} + (2m - \delta_k)|f_k|^2\right) r\,dr \le \int_0^\infty (\delta_k + v W)|f_k|^2 r\,dr = 1.\]
Hence the $\delta_k$-portion of each Gram entry $\delta_k \int f_{k,i} \bar{f}_{k,j} r\,dr = O(\delta_k) \to 0$, and the exterior $v W$ tails are uniformly $O(\sup_{r \ge L} W(r))$. Along a subsequence, $f_{k,j} \to f_j$ weakly in $H^1_{\mathrm{loc}}$ and strongly in $L^2_{\mathrm{loc}}(W r\,dr)$ on every disc, with limiting Gram matrix $\int_0^\infty v W f_i \bar{f}_j r\,dr = \delta_{ij}$, preserving dimension $N + 1$. By weak lower semicontinuity on each compact disc and exhaustion, every unit linear combination $f = \sum c_j f_j$ satisfies $\int_0^\infty (|D_\ell f|^2/(vW) + 2m |f|^2)\,r\,dr \le \int_0^\infty v W |f|^2 r\,dr$. For Lorentzian $W$, approximating $f$ on $[0, \infty)$ by smooth elements of $\mathcal{C}_\ell$ via an outer cutoff $\chi(r/R)$ (and an inner cutoff $\eta(r/\varepsilon)$ when $\ell < 0$), and noting that $\int_0^\infty |f|^2 r\,dr$ is bounded while $1/(R^2 W(R)) = O(1)$, we find that the outer cutoff derivative error obeys $\int_R^{2R} |f|^2 |\chi'(r/R)|^2 / (R^2 v W)\,r\,dr \le C \int_R^{2R} |f|^2 r\,dr \to 0$ as $R \to \infty$, placing $V_\infty := \mathrm{span}\{f_1, \dots, f_{N+1}\} \subset \mathcal{D}(H_v)$ with $H_v|_{V_\infty} \le 0$. Since $v \notin \{v_n(\ell)\}$, $\ker H_v = \{0\}$, so the spectral projection onto the negative space of $H_v$ is injective on $V_\infty$, contradicting $\mathrm{ind}_-(H_v) = N$. Thus $\mathrm{ind}_-(H_{v,\delta}) = N$ for all sufficiently small $\delta > 0$, proving (1).

For (2), if $0 < W_1(r) \le W_2(r)$ for all $r \ge 0$, then term-by-term on $\mathcal{C}_\ell$,
\[\frac{|D_\ell f|^2}{\delta + v W_1(r)} + \bigl(2m - \delta - v W_1(r)\bigr)|f|^2 \ge \frac{|D_\ell f|^2}{\delta + v W_2(r)} + \bigl(2m - \delta - v W_2(r)\bigr)|f|^2,\]
so $H_{v,\delta}^{(W_1)}[f] \ge H_{v,\delta}^{(W_2)}[f]$ (and $H_v^{(W_1)}[f] \ge H_v^{(W_2)}[f]$). When $W_j(r) \to 0$ as $r \to \infty$, Lemma~\ref{lem.form}(2) guarantees a positive essential floor $2m - \delta > 0$ for $H_{v,\delta}^{(W_j)}$; testing on $n + 1$ disjoint compact bumps where $W_j$ is strictly positive makes $H_{v,\delta}^{(W_j)}$ negative on an $(n+1)$-dimensional subspace for all sufficiently large $v$ uniformly in $\delta \in (0, m)$, while small $v$ keeps $H_{v,\delta}^{(W_j)} > 0$. Thus $v_n^{(W_j)}(\ell; \delta) = \inf\{v > 0 : \mathrm{ind}_-(H_{v,\delta}^{(W_j)}) \ge n + 1\}$ is finite, strictly increasing as $\delta$ decreases (since $H_{v,\delta}$ decreases in $\delta$), and uniformly bounded above as $\delta \to 0^+$, so its limit $v_n^{(W_j)}(\ell) := \lim_{\delta \to 0^+} v_n^{(W_j)}(\ell; \delta)$ exists and is finite. Pointwise form ordering implies $v_n^{(W_1)}(\ell; \delta) \ge v_n^{(W_2)}(\ell; \delta)$ for every $\delta > 0$, and taking $\delta \to 0^+$ gives $v_n^{(W_1)}(\ell) \ge v_n^{(W_2)}(\ell)$. Since $\cosh^2 r \ge 1 + r^2$ for all $r \ge 0$, $\mathrm{sech}^2(r) \le (1 + r^2)^{-1}$, giving $v_n^{\mathrm{sech}^2}(\ell) \ge v_n^{\mathrm{Lor}}(\ell)$ (note that for Lorentzian $W$, part (1) squeezes $\lim_{\delta \to 0^+} v_n^{\mathrm{Lor}}(\ell; \delta) = v_n(\ell)$ from $v_n(\ell) \pm \eta$).
\end{proof}
```

Table 1 compares the exact Lorentzian threshold roots against pure-Python adaptive Dormand-Prince RK45 radial shooting across $m \in \{0.5, 1.0, 2.0\}$ and $\ell \in \{-2, -1, 0, 1\}$, and Table 2 displays the finite-radius ($R = 40$) $\delta \to 0^+$ gap-limit sample trajectory at $m = 1, \ell = 0$ for both $W(r) = (1 + r^2)^{-1}$ and $W(r) = \mathrm{sech}^2(r)$.

| Mass $m$ | Channel $\ell$ | Exact $v_0(\ell)$ | Shooting $v_0$ | Exact $v_1(\ell)$ | Shooting $v_1$ |
|---:|:---:|---:|---:|---:|---:|
| $0.5$ | $-2$ | $5.5615528$ | $5.5615534$ | $8.0000000$ | $8.0000003$ |
| $0.5$ | $-1$ | $4.0000000$ | $4.0000106$ | $6.5615528$ | $6.5615551$ |
| $0.5$ | $0$ | $3.0000000$ | $3.0000035$ | $5.5615528$ | $5.5615538$ |
| $0.5$ | $1$ | $5.0000000$ | $5.0000000$ | $7.3722813$ | $7.3722813$ |
| $1.0$ | $-2$ | $6.8284271$ | $6.8284271$ | $9.4641016$ | $9.4641016$ |
| $1.0$ | $-1$ | $5.2360680$ | $5.2360680$ | $8.0000000$ | $8.0000000$ |
| $1.0$ | $0$ | $4.0000000$ | $4.0000000$ | $6.8284271$ | $6.8284271$ |
| $1.0$ | $1$ | $6.0000000$ | $6.0000000$ | $8.6055513$ | $8.6055513$ |
| $2.0$ | $-2$ | $9.1231056$ | $9.1231056$ | $12.0000000$ | $12.0000000$ |
| $2.0$ | $-1$ | $7.4641016$ | $7.4641016$ | $10.4721360$ | $10.4721360$ |
| $2.0$ | $0$ | $6.0000000$ | $6.0000000$ | $9.1231056$ | $9.1231056$ |
| $2.0$ | $1$ | $8.0000000$ | $8.0000000$ | $10.8989795$ | $10.8989795$ |

: Exact Lorentzian threshold couplings $v_n(\ell)$ versus adaptive RK45 shooting ($R = 35$, `xtol` $= 10^{-10}$, scan $v \in [0.5, 12.6]$). All 24/24 roots match exact closed forms to $< 1.1 \times 10^{-5}$.

The gap-limit sample trajectory in Table 2 illustrates Theorem 1.3(1) and Theorem 1.3(2) at $m = 1, \ell = 0$: the Lorentzian sample approaches $v_0^{\mathrm{Lor}}(0) = 4$, whereas the hyperbolic-secant sample enters our certified rational enclosure $[17/4, 219/50]$ by $\delta = 10^{-2}$ and ends at $4.2792579$ ($R = 40, \delta = 10^{-4}$).

| Gap offset $\delta$ | $v_0^{\mathrm{Lor}}(0; \delta)$ | $v_0^{\mathrm{sech}^2}(0; \delta)$ |
|---:|---:|---:|
| $10^{-1}$ | $3.8498018$ | $4.1150498$ |
| $10^{-2}$ | $3.9849995$ | $4.2614355$ |
| $10^{-3}$ | $3.9985000$ | $4.2774751$ |
| $10^{-4}$ | $3.9998500$ | $4.2792579^*$ |

: Finite-radius ($R = 40$) gap-crossing sample couplings $v_0(0; \delta)$ at $m = 1, \ell = 0$. Asterisk $^*$ marks the $\delta = 10^{-4}$ numerical sample $4.2792579$ inside the certified enclosure $(17/4, 219/50)$.

We now prove the rigorous rational enclosure bounding the hyperbolic-secant crossing threshold observed in these finite-radius samples.

# Certified rational sech-squared enclosure and formal verification {#sec.sech2}

For the short-range hyperbolic-secant well $W(r) = \mathrm{sech}^2(r)$ at $m = 1, \ell = 0$, Theorem 1.3(2) immediately gives the coarse lower bound $v_0^{\mathrm{sech}^2}(0) \ge v_0^{\mathrm{Lor}}(0) = 4$. We sharpen this into the certified rational enclosure $17/4 < v_0^{\mathrm{sech}^2}(0) < 219/50$ of Theorem 1.4 without relying on numerical ODE integration.

```{=latex}
\begin{proof}[Proof of Theorem~\ref{thm.sech2}]
We prove the strict lower and upper bounds separately on the gap Schur complement $H_{v,\delta}$.

\medskip
\noindent\textbf{Lower bound ($v = 17/4 = 4.25$).}
For any $f \in \mathcal{C}_0$ and any locally Lipschitz function $K(r)$ on $[0, \infty)$ with $K(0) = 0$ and bounded derivative almost everywhere, put $p(r) := \delta + v W(r)$. Expanding $|f' + p K f|^2 / p$ (where the cross term $K (|f|^2)'$ holds for complex $f$ and real $K$) and integrating by parts against $r\,dr$ (with zero boundary terms at $r = 0$ and compact support, and no jump term across a continuous cap) gives the exact identity
\[
\begin{aligned}
H_{v,\delta}[f] &= \int_0^\infty \frac{|f' + p K f|^2}{p}\,r\,dr \\
&\quad + \int_0^\infty \Bigl(2 + K' + \frac{K}{r} - (\delta + v W(r))\bigl(1 + K^2\bigr)\Bigr) |f|^2 r\,dr \qquad \text{(a.e.)}.
\end{aligned}
\]
On $[0, 10]$, choose the polynomial Riccati multiplier $K(r) := r(a + b r^2 + c r^4)$ with $a = 113/100$, $b = 3/10$, and $c = 11/200$. Differentiating $K$ (\texttt{lower\_multiplier\_deriv} in Lean 4) gives $K'(r) + K(r)/r = 2a + 4b x + 6c x^2$ with $x = r^2$. Clearing the positive factor $\cosh^2(r)$ and applying the Taylor lower bound $\cosh^2(r) = \frac{1 + \cosh(2r)}{2} \ge C_4(x) := 1 + x + \frac{x^2}{3} + \frac{2 x^3}{45} + \frac{x^4}{315}$ for all $x \ge 0$, the threshold ($\delta = 0, v = 17/4$) residual multiplied by $\cosh^2(r)$ is bounded below by
\[P(x) := \bigl(2 + 2a + 4bx + 6c x^2\bigr) C_4(x) - \frac{17}{4}\bigl(1 + x(a + bx + c x^2)^2\bigr).\]
Direct rational expansion (\texttt{lower\_residual\_pos} in Lean 4) yields for all $x \ge 0$
\[
\begin{aligned}
P(x) &= \frac{1}{100} + \frac{1327}{40000} x + \frac{137}{2000} x^2 + \frac{1027}{120000} x^3 \\
&\quad + \frac{41}{1120} x^4 + \frac{18883}{3360000} x^5 + \frac{11}{10500} x^6 > 0.
\end{aligned}
\]
Thus on $[0, 10]$ the threshold residual $2 + K' + K/r - \frac{17}{4}W(1+K^2)$ has the uniform positive lower bound $\eta_{\mathrm{in}} := 1/(100\cosh^2 10) > 0$. Now cap $K$ continuously at $R = 10$ by $K_{\mathrm{cap}}(r) := K(\min(r, 10))$. For $r > 10$, $K_{\mathrm{cap}}'(r) = 0$, $K_{\mathrm{cap}}(r)/r > 0$, $K(10) = 58113/10$, and summing the first eleven even terms $\sum_{j=0}^{10} 20^{2j}/(2j)!$ gives $\cosh^2(10) > 7.3 \times 10^7$, so $\frac{17}{4}\mathrm{sech}^2(r)(1 + K(10)^2) < 1.97$, leaving an exterior floor $\eta_{\mathrm{out}} > 0.03$ (roughly $0.8166$ using full $\cosh 10$). Setting $\eta := \min(\eta_{\mathrm{in}}, \eta_{\mathrm{out}}) > 0$ and $M := 1 + (58113/10)^2$, fix $\varepsilon = \delta_0 := \eta / (4 M) > 0$. Because $0 < W(r) \le 1$, at $v' = 17/4 + \varepsilon$ and every $0 < \delta \le \delta_0$ the residual satisfies almost everywhere
\[2 + K_{\mathrm{cap}}' + \frac{K_{\mathrm{cap}}}{r} - \bigl(\delta + (17/4 + \varepsilon)W\bigr)(1 + K_{\mathrm{cap}}^2) \ge \eta - (\varepsilon + \delta) M \ge \frac{\eta}{2} > 0\]
everywhere except $r = 10$. Hence $H_{v',\delta}[f] > 0$ for all non-zero $f \in \mathcal{C}_0$ and all $0 < \delta \le \delta_0$, proving $v_0^{\mathrm{sech}^2}(0) \ge v' > 17/4$.

\medskip
\noindent\textbf{Upper bound ($v = 219/50 = 4.38$).}
Test the radial trial state $f(r) = \exp(-2r^2)$ ($\ell = 0$) in $2v H_v[f]$. Changing variables to $x = r^2$ ($r\,dr = dx/2$) gives:
\begin{enumerate}[label=(\roman*)]
\item Mass integral: $2v \int_0^\infty 2 e^{-4x} r\,dr = 2v \int_0^\infty e^{-4x} dx = \frac{v}{2}$.
\item Well attraction: since $\cosh r \le e^{r^2/2}$ for all $r \ge 0$ (comparing Taylor series $r^{2j}/(2j)! \le r^{2j}/(2^j j!)$), $\mathrm{sech}^2(r) \ge e^{-r^2} = e^{-x}$, so
\[-2v^2 \int_0^\infty \mathrm{sech}^2(r) e^{-4r^2} r\,dr \le -v^2 \int_0^\infty e^{-5x}\,dx = -\frac{v^2}{5}.\]
\item Kinetic integral: since $f'(r) = -4r e^{-2r^2}$ and $\cosh^2(\sqrt{x}) = \frac{1}{2}(1 + \sum_{j=0}^\infty \frac{4^j x^j}{(2j)!})$ with nonnegative terms, Tonelli's theorem justifies integrating termwise via $\int_0^\infty x^{j+1} e^{-4x} dx = (j+1)!/4^{j+2}$, giving
\[K := 2 \int_0^\infty |f'(r)|^2 \cosh^2(r)\,r\,dr = 16 \int_0^\infty x e^{-4x} \cosh^2(\sqrt{x})\,dx = \frac{1}{2}\left(1 + \sum_{j=0}^\infty T_j\right),\]
where $T_j := (j + 1)! / (2j)!$. For every $j \ge 6$, $T_{j+1}/T_j = (j+2)/((2j+2)(2j+1)) \le 1/20$ (\texttt{upper\_tail\_ratio} in Lean 4), so the tail $\sum_{j=7}^\infty T_j$ is bounded above by $T_6 \sum_{k=1}^\infty 20^{-k} = T_6 / 19$.
\end{enumerate}
Summing the first seven terms exactly (\texttt{upper\_energy\_neg} in Lean 4) gives
\[K \le K_{\mathrm{bound}} := \frac{1}{2}\left(1 + \sum_{j=0}^6 T_j + \frac{T_6}{19}\right) = \frac{10385663}{6320160} < \frac{10293}{6250} = \frac{v^2}{5} - \frac{v}{2}\]
at $v = 219/50$, with rational slack $14301313 / 3950100000 > 0$. Thus $2v H_{219/50}[f] < 0$. Multiplying $f$ by a smooth cutoff $\chi(r/R)$ yields a derivative error bounded by a polynomial multiple of $\exp(-4r^2 + 2r)$ on $[R, 2R]$ in radial measure, so fixing $R$ sufficiently large keeps $H_{219/50}[f_R] < 0$, and continuity preserves $H_{v'',\delta}[f_R] \le H_{v''}[f_R] < 0$ for a slightly smaller $v'' < 219/50$ and all $\delta > 0$. By Theorem 1.3(2), $v_0^{\mathrm{sech}^2}(0) \le v'' < 219/50$.
\end{proof}
```

Figure 2 illustrates both Theorem 1.3(1) and Theorem 1.4: panel (a) displays the finite-radius gap-limit sample trajectory entering $[17/4, 219/50]$ by $\delta = 10^{-2}$ strictly above the Lorentzian floor $v_0^{\mathrm{Lor}}(0) = 4$, and panel (b) plots the certified lower-bound polynomial $P(x) > 0$ on $x \in [0, 2.5]$.

![Certified rational $\mathrm{sech}^2(r)$ enclosure and finite-radius gap-crossing samples at $m = 1, \ell = 0$. Panel (a) shows the numerical sample couplings $v_0(0; \delta)$ ($R = 40$) for the Lorentzian well (blue squares, approaching $4.0$) and the $\mathrm{sech}^2$ well (red circles, entering $[17/4, 219/50]$ by $\delta = 10^{-2}$ and ending at $4.27926$ at $\delta = 10^{-4}$). Panel (b) compares the exact weighted completion-of-the-square residual against the degree-6 Taylor certificate polynomial $P(x)$ at $v = 17/4$, showing $P(0) = 1/100 > 0$ and strict positivity throughout.](figures/fig2_sech2_enclosure.pdf)

<!-- audio-description
Two-panel figure at m = 1, l = 0. Panel (a) plots finite-radius (R = 40) gap-crossing couplings v_0(0; delta) against logarithmic gap offset delta from 1e-1 to 1e-4 on an inverted axis, showing the Lorentzian trajectory approaching the dotted line at 4.0 and the sech^2 trajectory entering the shaded teal enclosure [17/4, 219/50] = [4.25, 4.38] by delta = 1e-2 and ending at 4.27926. Panel (b) plots the weighted completion-of-the-square residual against x = r^2 in [0, 2.5] at v = 17/4, comparing the exact cosh^2(sqrt(x)) weighted residual with the dashed degree-6 Taylor polynomial P(x); both equal 1/100 at x = 0 and the exact residual lies strictly above P(x) for x > 0 on the plotted interval, with translucent teal fill below P(x) and an annotation marking P(0) = 1/100 > 0.
-->

The core algebraic identities, rational estimates, and numerical thresholds are audited across three complementary layers covering distinct portions of the argument:

1. **Lean 4 formalization (`lean/RadialDirac2D.lean`, `lean/Challenge.lean`):** All eight core algebraic, differentiation, and rational targets (`jacobi_pullback`, `truncation_iff`, `paired_channels`, `marginal_iff`, `lower_multiplier_deriv`, `lower_residual_pos`, `upper_tail_ratio`, `upper_energy_neg`) are formally proved with zero `sorry` placeholders and verified by `leanchecker` and `lean-challenge-check` using only the three standard axioms (`propext`, `Classical.choice`, `Quot.sound`). Analytic steps outside Mathlib (such as the spectral theorem, outer cap persistence, and full operator enclosure) are proved in Sections 2-5 and cataloged in `PROVENANCE.md`.
2. **Zero-`libm` C99 directed-rounding interval certifier (`code/radial_dirac_cert.c`):** Compiled with strict IEEE-754 flags (`-std=c99 -ffp-contract=off -frounding-math -fno-fast-math -mno-fma -mno-80387 -fno-builtin`, no `-lm`), using inline x86-64 SSE2 MXCSR upward rounding (`RC = +inf`), binary64 `%a` hexadecimal output, and exact 64-bit integer rational arithmetic. Machine-code disassembly (`objdump -d`) and undefined-symbol checks (`nm -u`) confirm zero FMA, zero hardware square-root, and zero external math symbols, with byte-identical `-O0 == -O2 == UBSan` SHA-256 outputs (`ee3941dc...`) across both GCC 13.3 and GCC 15.2 (`results/c99_audit.txt`). It checks interval overlap across sampled parameter tuples and the universal tail ratio at $J = 6$, together with an aggregate baseline `--selftest` across three routines (one baseline and six corrupted mutants).
3. **Pure-Python verification (`code/verify_radial_dirac.py`):** SymPy confirms zero residual for the 1st-to-2nd order elimination, Jacobi pullback ($\ell \in \{-3, \dots, 3\}$), general positive-$\delta$ completion-of-the-square identity, and symbolic differentiation of $K(r)$ against $P(x)$; 50-digit `mpmath` confirms channel pairing and quadrature-vs-series agreement for $K$ to $< 10^{-45}$ (rounded decimal $1.64325946941066075$); and an adaptive Dormand-Prince RK45 radial shooter confirms all 24/24 threshold roots in Table 1 and the $\delta \to 0^+$ samples in Table 2.

Running `bash code/replay.sh` and `lake build` reproduces all certificates and numerical tables, and running `python3 figures/make_figures.py` and `python3 intro/figures/make_intro_figures.py` (with `matplotlib`) generates every figure from `results/verified_data.json`.

# Concluding remarks {#sec.concluding}

We have established the exact lower-edge ($E = -m$) threshold coupling ladder for the two-dimensional radial massive Dirac operator with a Lorentzian electrostatic well, proved the universal all-mass channel pairing $v_n(-\ell - 2) = v_{n+1}(\ell)$, classified square-integrability sharply by $s = \sqrt{(\ell+1)^2 + 2mv} > 1$ (showing that only $\ell = -1$ fails at small mass $2m(A + 1) \le 1$), proved equivalence between the threshold form negative index and the $\delta \to 0^+$ gap Schur-complement crossing count off threshold roots $v \notin \{v_n(\ell)\}$ alongside potential comparison $v_n^{(W_1)}(\ell) \ge v_n^{(W_2)}(\ell)$ for decaying $W_1 \le W_2$, and certified the rational enclosure $17/4 < v_0^{\mathrm{sech}^2}(0) < 219/50$ for the hyperbolic-secant $\mathrm{sech}^2(r)$ well at $m = 1, \ell = 0$, with the algebraic cores verified in Lean 4 and sampled rational bounds and tail ratio cross-checked in zero-`libm` C99 interval arithmetic.

Three scope boundaries apply to these results. First, Theorems 1.1 through 1.4 treat single-valley planar electrostatic couplings $V(r) = -v W(r)$ with $m > 0$ at the lower continuum edge $E = -m$ and its immediate gap limit $\delta \to 0^+$; Lorentz-scalar mass potentials, magnetic vector couplings, and resonance trajectories inside the negative continuum $E < -m$ are outside the scope of this work. Second, exact closed-form threshold couplings are proved for the Lorentzian profile $W(r) = (1 + r^2)^{-1}$, whereas for short-range wells such as $W(r) = \mathrm{sech}^2(r)$ the lower-edge threshold is defined via the $\delta \to 0^+$ gap limit because along any nontrivial decaying threshold branch satisfying $f(r) \to 0$ as $r \to \infty$ ($\ell = 0, E = -m$), integrating $(rg)' = (v\,\mathrm{sech}^2(r) - 2m)rf$ implies bounded $f$ and hence $g = O(r)$, so integrating $f' = -v\,\mathrm{sech}^2(r)g$ from infinity using $f(\infty) = 0$ gives $f(r) = O(r e^{-2r})$; consequently $(rg)'$ is integrable and $rg(r) \to C$, where $C = 0$ would make $S(r) := \sup_{t \ge r} |tg(t)|$ satisfy $|f(t)| \le 2v S(r) e^{-2t}/t$ and $|tg(t)| \le v(2m + v) S(r) e^{-2t}$ for $t \ge r > 0$, forcing $S(r) = 0$ for large $r$ and $f \equiv g \equiv 0$, so every such decaying branch has a marginal $1/r$ lower component. Third, the certified rational enclosure $[17/4, 219/50]$ targets the ground crossing $v_0^{\mathrm{sech}^2}(0)$ at $m = 1, \ell = 0$; excited radial modes and higher angular channels are bounded from below by $v_n^{\mathrm{Lor}}(\ell)$ via Theorem 1.3(2) without individual rational upper brackets.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/radial-dirac-2d-lower-edge-spectrum-sech2 (DOI: 10.5281/zenodo.25822581).

All verification scripts, Lean 4 proofs, C99 interval certifiers, archived outputs, and figure scripts accompany this manuscript in `lean/`, `code/`, `results/`, and `figures/`. The Lean 4 formalization (`lean/RadialDirac2D.lean`, statement-audit boundary `lean/Challenge.lean`, axiom check `lean/AxiomsCheck.lean`) builds under Lean 4.36.0 and passes `lake env leanchecker RadialDirac2D`. The standalone zero-`libm` C99 certifier (`code/radial_dirac_cert.c`) builds and runs via `bash code/replay.sh` under strict IEEE-754 flags (`-std=c99 -ffp-contract=off -frounding-math -fno-fast-math -mno-fma -mno-80387 -fno-builtin`), verifying `FMA=0`, `-O0 == -O2 == UBSan` byte-identity across GCC 13.3 and GCC 15.2, and one baseline plus six corrupted mutant checks. The pure-Python verification script (`code/verify_radial_dirac.py`) uses only standard libraries, `sympy`, `mpmath`, and `numpy`, and `figures/make_figures.py` and `intro/figures/make_intro_figures.py` generate all figures from `results/verified_data.json`.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Charles A. Downing, David A. Stone, and Mikhail E. Portnoi, whose massless Lorentzian hypergeometric analysis in *Zero-energy states in graphene quantum dots and rings* [DSP11], together with Vahe Manukyan and Artur Ishkhanyan's mass-gap Lorentzian analysis in *Mass-gap control of Lorentzian graphene zero modes: Exact retuning, multiplet splitting, and local density of states resonances* [MI26], is the starting point of the massive lower-edge classification here.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, figures, literature search and drafting.

# References {#sec.refs .unnumbered}

**[AS64]** M. Abramowitz and I. A. Stegun (eds.), *Handbook of Mathematical Functions*, Applied Mathematics Series **55**, U.S. National Bureau of Standards, Washington, D.C., 1964.

**[CIJ24]** F. Correa, L. Inzunza, and V. Jakubský, *Zero-energy bound states and shape invariance for two-dimensional massless Dirac wells*, Phys. Rev. B **110** (2024), 075120, arXiv:2401.13864.

**[DPCP15]** C. A. Downing, A. J. Pearce, R. J. Churchill, and M. E. Portnoi, *Optimal traps in graphene*, Phys. Rev. B **92** (2015), 165401, arXiv:1503.08200.

**[DSP11]** C. A. Downing, D. A. Stone, and M. E. Portnoi, *Zero-energy states in graphene quantum dots and rings*, Phys. Rev. B **84** (2011), 155437, arXiv:1105.0891.

**[HP14]** R. R. Hartmann and M. E. Portnoi, *Quasi-exact solution to the Dirac equation for the hyperbolic secant potential*, Phys. Rev. A **89** (2014), 012101, arXiv:1305.4652.

**[HP17]** R. R. Hartmann and M. E. Portnoi, *Two-dimensional Dirac particles in a Pöschl-Teller waveguide*, Sci. Rep. **7** (2017), 11599, arXiv:1709.07147.

**[HZ14]** R. L. Hall and P. Zorin, *Nodal theorems for the Dirac equation in d >= 1 dimensions*, Ann. Phys. **347** (2014), 107-120, arXiv:1309.1749.

**[HZ15]** R. L. Hall and P. Zorin, *Comparison theorems for radial Dirac operators*, J. Phys. A **48** (2015), 375201, arXiv:1506.00486.

**[MI26]** V. Manukyan and A. Ishkhanyan, *Mass-gap control of Lorentzian graphene zero modes: Exact retuning, multiplet splitting, and local density of states resonances*, Phys. Rev. B **114** (2026), 285413, doi:10.1103/bbps-dcjq.

**[SDP12]** D. A. Stone, C. A. Downing, and M. E. Portnoi, *Searching for confined modes in graphene channels: The variable phase method*, Phys. Rev. B **86** (2012), 075464, arXiv:1112.4034.

**[Sze75]** G. Szegő, *Orthogonal Polynomials*, 4th ed., American Mathematical Society Colloquium Publications **23**, Providence, RI, 1975.

**[Tha92]** B. Thaller, *The Dirac Equation*, Texts and Monographs in Physics, Springer-Verlag, Berlin, 1992, doi:10.1007/978-3-662-02753-0.

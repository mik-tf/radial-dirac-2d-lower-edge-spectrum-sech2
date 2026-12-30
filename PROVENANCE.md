# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI)
Priority auditor model family: ChatGPT (OpenAI)

## Commit log

| Date (UTC) | Commit | Milestone |
|---|---|---|
| 2026-12-30 | `d755f6560` | Initial formulation, Lean 4 formalization, zero-libm C99 interval certifier, pure-Python verification, manuscript, companion intro, and R1 refereeing |
| 2026-12-30 | `559f8edc0` | R1 revisions: polynomial multiplier `K(r)` on `[0,10]` with continuous tail cap, global `H^1(R^2)` Lemma 4.1 compactness, `O(R^{-2s})` / `O(eps^{2j})` error estimates, and R2 refereeing |
| 2026-12-30 | `dcc055ae7` | R2 revisions: fixed positive-delta completion identity (`eta/(4M)` persistence), expanded SymPy regression and `PROVENANCE.md` inventory, and R3 refereeing |

## Authorship

- Idea and mathematical direction: Michaël Perreault (ORCID 0009-0003-0017-7658).
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names (`Gemini (Google)`, `ChatGPT (OpenAI)`, `Grok (xAI)`, and `Qwen (Alibaba)`), checked by independent cross-family referees.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Origin regularity (`r^{|\ell|}` / `r^{|\ell+1|}` selection) & first-to-second order elimination (Sections 2.1-2.2) | cited | Singular ODE Frobenius analysis and component elimination outside Mathlib | ChatGPT (OpenAI) |
| Hypergeometric Euler transformation & Gauss summation at `t = 1` (`[AS64]`, Theorem 1.1) | cited | Special-function asymptotics outside Mathlib | ChatGPT (OpenAI) |
| Jacobi polynomial `P_n^{(h,s)}(1-2t)` non-vanishing at `t = 1` & `n` interior roots (`[Sze75]`, Theorem 1.1) | cited | Orthogonal polynomial spectral completeness outside Mathlib | ChatGPT (OpenAI) |
| Large-`m` expansion & channel pairing exclusivity `l_1 != l_2`, `l_1 + l_2 = -2` (Theorem 1.1) | new | Asymptotic parameter uniqueness outside Lean algebraic core | ChatGPT (OpenAI) |
| Asymptotic spinor tail extraction `f ~ C r^{-1-s}`, `g ~ C(1+s+l)r^{-s}/v`, marginal `l=-1` log tail, and `L^2(r dr)` criterion (Theorem 1.2) | new | Analytic ODE asymptotics & integral convergence outside Mathlib | ChatGPT (OpenAI) |
| Global `D_l` IBP identity, relative form-compactness of multiplication by `sqrt(W)` under `W -> 0` on `H^1(R^2)`, and Persson essential-spectrum floor for `H_v` and `H_{v,delta}` (Lemma 4.1) | new | Sobolev/Rellich compactness and Persson's lemma outside Mathlib | ChatGPT (OpenAI) |
| Singular origin-branch exclusion (`r^{-h}` / `log r`), simple spectral flow, and Lorentzian threshold index count (Theorem 1.3(1)) | new | Spectral projection & weak kernel regularity outside Mathlib | ChatGPT (OpenAI) |
| Annulus `O(R^{-2s})` & inner `O(eps^{2j})` cutoff, weighted `L^2(p_{delta_k} r dr)` Gram convergence, kinetic cutoff bound `1/(R^2 W(R)) = O(1)`, and off-root gap limit (Theorem 1.3(1)) | new | Unbounded quadratic-form weak-compactness & min-max argument outside Mathlib | ChatGPT (OpenAI) |
| Finite crossing definition, `W_j -> 0` comparison criterion, `delta -> 0^+` monotonicity, and `W_sech2 <= W_Lor` giving `v_n^{sech^2}(l) >= v_n^{Lor}(l)` (Theorem 1.3(2)) | new | Min-max form monotonicity and bump-test finiteness outside Mathlib | ChatGPT (OpenAI) |
| Selected decaying `sech^2` `l=0` branch `g = O(r)` -> `f = O(r e^{-2r})` -> marginal `C/r` tail (Section 6) | new | Asymptotic bootstrap on decaying ODE branch outside Mathlib | ChatGPT (OpenAI) |
| Complex gap completion-of-the-square identity, pointwise `cosh^2(r)` Taylor bound, continuous outer cap at `R = 10`, and `eps = delta_0 = eta/(4M)` persistence (Theorem 1.4) | new | Analytic integration by parts and `eps, delta` perturbation outside Lean core | ChatGPT (OpenAI) |
| Gaussian `W` Taylor comparison, Tonelli termwise series, geometric ratio tail bound, and smooth `R`-cutoff convergence in `H^1(R^2)` (Theorem 1.4) | new | Infinite series interchange and cutoff stability outside Lean finite sum | ChatGPT (OpenAI) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI)
- Adjacent works audited (proof bodies and intermediate estimates checked): `DSP11` (`arXiv:1105.0891`), `CIJ24` (`arXiv:2401.13864`), `MI26` (`doi:10.1103/bbps-dcjq`), `DPCP15` (`arXiv:1503.08200`), `SDP12` (`arXiv:1112.4034`), `HP14` (`arXiv:1305.4652`), `HP17` (`arXiv:1709.07147`), `HZ14` (`arXiv:1309.1749`), `HZ15` (`arXiv:1506.00486`), and `Tha92` (`doi:10.1007/978-3-662-02753-0`).
- Scope note: Inspected full proof bodies and intermediate estimates of the cited literature, not merely title/abstract keyword searches. In particular, `DSP11` and `CIJ24` solve only the massless `m = 0` (`E = 0`) Lorentzian problem, while `MI26` studies upper-edge (`E -> +m`) geometric accumulation and explicitly leaves lower-edge (`E = -m`) real-order behavior distinct without proving `v_n(l)`, `s > 1` endpoint classification, or a `sech^2` enclosure.
- Verdict: CLEAR

#!/usr/bin/env python3
"""
Independent Pure-Python Verification Suite for:
"Exact Lower-Edge Threshold Spectrum, Endpoint Classification, and Certified
 Hyperbolic-Secant Enclosure for Two-Dimensional Radial Massive Dirac Wells"

Uses ONLY Python stdlib (fractions, json, math, os), sympy, mpmath (dps=50), and numpy.
Zero scipy dependency so it runs cleanly inside the standard 'math' venv.
"""

from fractions import Fraction
import json
import math
import os
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as sp


# ---------------------------------------------------------------------------
# 1. Pure-Python Dormand-Prince RK45 ODE Integrator + Bisection Root Finder
# ---------------------------------------------------------------------------
def rk45_integrate_to(rhs, t0, t1, y0, rtol=1e-9, atol=1e-11, max_step=0.2):
    """Adaptive Dormand-Prince 5(4) integrator from t0 to t1 (no scipy)."""
    c = (0.0, 1 / 5, 3 / 10, 4 / 5, 8 / 9, 1.0, 1.0)
    a21 = 1 / 5
    a31, a32 = 3 / 40, 9 / 40
    a41, a42, a43 = 44 / 45, -56 / 15, 32 / 9
    a51, a52, a53, a54 = 19372 / 6561, -25360 / 2187, 64448 / 6561, -212 / 729
    a61, a62, a63, a64, a65 = 9017 / 3168, -355 / 33, 46732 / 5247, 49 / 176, -5103 / 18656
    b1, b3, b4, b5, b6 = 35 / 384, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84
    e1, e3, e4, e5, e6, e7 = (
        71 / 57600,
        -71 / 16695,
        71 / 1920,
        -17253 / 339200,
        22 / 525,
        -1 / 40,
    )

    t = float(t0)
    y = np.array(y0, dtype=np.float64)
    h = min(0.01, max_step, 0.1 * (t1 - t0))
    k1 = np.array(rhs(t, y), dtype=np.float64)

    while t < t1:
        if t + h > t1:
            h = t1 - t
        k2 = np.array(rhs(t + c[1] * h, y + h * a21 * k1), dtype=np.float64)
        k3 = np.array(rhs(t + c[2] * h, y + h * (a31 * k1 + a32 * k2)), dtype=np.float64)
        k4 = np.array(rhs(t + c[3] * h, y + h * (a41 * k1 + a42 * k2 + a43 * k3)), dtype=np.float64)
        k5 = np.array(
            rhs(t + c[4] * h, y + h * (a51 * k1 + a52 * k2 + a53 * k3 + a54 * k4)), dtype=np.float64
        )
        k6 = np.array(
            rhs(t + c[5] * h, y + h * (a61 * k1 + a62 * k2 + a63 * k3 + a64 * k4 + a65 * k5)),
            dtype=np.float64,
        )

        y_new = y + h * (b1 * k1 + b3 * k3 + b4 * k4 + b5 * k5 + b6 * k6)
        k7 = np.array(rhs(t + h, y_new), dtype=np.float64)
        err_vec = h * (e1 * k1 + e3 * k3 + e4 * k4 + e5 * k5 + e6 * k6 + e7 * k7)
        scale = atol + rtol * np.maximum(np.abs(y), np.abs(y_new))
        err = float(np.sqrt(np.mean((err_vec / scale) ** 2)))

        if err <= 1.0 or h <= 1e-12:
            t += h
            y = y_new
            k1 = k7
            if err == 0.0:
                factor = 2.0
            else:
                factor = min(5.0, max(0.2, 0.9 * (err ** -0.2)))
            h = min(max_step, h * factor)
        else:
            factor = max(0.1, 0.9 * (err ** -0.2))
            h = max(1e-12, h * factor)
    return y


def bisect_root(fn, a, b, xtol=1e-10, max_iter=80):
    fa = fn(a)
    fb = fn(b)
    if fa == 0.0:
        return a
    if fb == 0.0:
        return b
    assert fa * fb <= 0.0, f"Root not bracketed on [{a}, {b}]: fa={fa}, fb={fb}"
    lo, hi = float(a), float(b)
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        if hi - lo <= xtol:
            return mid
        fm = fn(mid)
        if fm == 0.0:
            return mid
        if fa * fm <= 0.0:
            hi, fb = mid, fm
        else:
            lo, fa = mid, fm
    return 0.5 * (lo + hi)


def shoot_dirac_2d(m_val, v_val, l_val, E_val, pot="lor", R=35.0):
    """Regular-origin shooting for 2D radial Dirac system, returning asymptotic mismatch."""
    def Wfn(rv):
        if pot == "lor":
            return 1.0 / (1.0 + rv * rv)
        ch = math.cosh(min(rv, 300.0))
        return 1.0 / (ch * ch)

    r0 = 1e-4
    W0 = Wfn(r0)
    if l_val >= 0:
        f0 = r0 ** l_val
        g0 = (E_val - m_val + v_val * W0) / (2 * l_val + 2) * (r0 ** (l_val + 1))
    else:
        j = -l_val
        g0 = r0 ** (j - 1)
        f0 = -(E_val + m_val + v_val * W0) / (2 * j) * (r0 ** j)

    def rhs(rv, y):
        fv, gv = y[0], y[1]
        W = Wfn(rv)
        df = (l_val / rv) * fv - (E_val + m_val + v_val * W) * gv
        dg = -((l_val + 1) / rv) * gv + (E_val - m_val + v_val * W) * fv
        return (df, dg)

    y_end = rk45_integrate_to(rhs, r0, R, [f0, g0], rtol=1e-9, atol=1e-11, max_step=0.2)
    fR, gR = y_end[0], y_end[1]
    return math.sqrt(max(m_val - E_val, 0.0)) * fR - math.sqrt(max(m_val + E_val, 0.0)) * gR


def v_exact(n, l, m_val):
    A = 2 * n + abs(l) + 1
    return A + m_val + math.sqrt(m_val * m_val + 2 * m_val * A + (l + 1) ** 2)


def main():
    print("=== 1. SymPy Exact Symbolic Derivations (Zero Residual) ===")
    r, m, v, x_p = sp.symbols("r m v x_p", positive=True)
    F0, Fp, Fpp, y0, y1, y2 = sp.symbols("F0 Fp Fpp y0 y1 y2")

    for l_val in [-3, -2, -1, 0, 1, 2, 3]:
        h_val = abs(l_val)
        s_sym = sp.sqrt((l_val + 1) ** 2 + 2 * m * v)
        b_sym = (h_val + 1 + s_sym) / 2
        u_val = sp.Rational(h_val - l_val, 2)
        assert u_val * (u_val + l_val) == 0

        yx = sp.Function("yx")(x_p)
        f_x = x_p ** sp.Rational(l_val, 2) * yx
        Df_x = 2 * sp.sqrt(x_p) * sp.diff(f_x, x_p) - sp.Rational(l_val) / sp.sqrt(x_p) * f_x
        g_x = -(1 + x_p) / v * Df_x
        lhs_x = (
            2 * sp.sqrt(x_p) * sp.diff(g_x, x_p)
            + sp.Rational(l_val + 1) / sp.sqrt(x_p) * g_x
            - (v / (1 + x_p) - 2 * m) * f_x
        )
        elim_sub = sp.simplify(lhs_x * (-v / (4 * x_p ** sp.Rational(l_val, 2)))).subs(
            {sp.Derivative(yx, x_p, 2): y2, sp.Derivative(yx, x_p): y1, yx: y0}
        )
        target_y = (
            x_p * (1 + x_p) * y2
            + (l_val + 1 + (l_val + 2) * x_p) * y1
            + (v ** 2 / (4 * (1 + x_p)) - m * v / 2) * y0
        )
        assert sp.simplify(elim_sub - target_y) == 0

        tp = 1 / (1 + x_p) ** 2
        tpp = -2 / (1 + x_p) ** 3
        L_log = u_val / x_p - b_sym / (1 + x_p)
        Lp_log = -u_val / x_p ** 2 + b_sym / (1 + x_p) ** 2
        yp_rel = L_log * F0 + tp * Fp
        ypp_rel = (L_log ** 2 + Lp_log) * F0 + (2 * L_log * tp + tpp) * Fp + tp ** 2 * Fpp
        radial_res = (
            x_p * (1 + x_p) * ypp_rel
            + (l_val + 1 + (l_val + 2) * x_p) * yp_rel
            + (v ** 2 / (4 * (1 + x_p)) - m * v / 2) * F0
        )
        t_p = x_p / (1 + x_p)
        jacobi_res = (
            t_p * (1 - t_p) * Fpp
            + (h_val + 1 - (h_val + s_sym + 2) * t_p) * Fp
            + (v ** 2 / 4 - b_sym ** 2) * F0
        )
        assert sp.simplify(radial_res * (1 + x_p) - jacobi_res) == 0
        print(f"  l={l_val:+d} (h={h_val}, u={u_val}): elimination + Jacobi pullback == 0")

    # Pointwise completion-of-the-square identity (general positive gap delta >= 0)
    f_fn = sp.Function("f")(r)
    K_fn = sp.Function("K")(r)
    W_fn = sp.Function("W")(r)
    delta_sym = sp.Symbol("delta", positive=True)
    fp = sp.diff(f_fn, r)
    p_fn = delta_sym + v * W_fn
    lhs_sq = fp ** 2 / p_fn + (2 * m - p_fn) * f_fn ** 2
    rhs_sq = (
        (fp + p_fn * K_fn * f_fn) ** 2 / p_fn
        - sp.diff(r * K_fn * f_fn ** 2, r) / r
        + (2 * m + sp.diff(K_fn, r) + K_fn / r - p_fn * (1 + K_fn ** 2)) * f_fn ** 2
    )
    assert sp.simplify(lhs_sq - rhs_sq) == 0

    # Regression test: differentiate the actual K(r) = r*(a + b*r^2 + c*r^4) and match P(x)
    a_s = sp.Rational(113, 100)
    b_s = sp.Rational(3, 10)
    c_s = sp.Rational(11, 200)
    v_s = sp.Rational(17, 4)
    K_explicit = r * (a_s + b_s * r ** 2 + c_s * r ** 4)
    C4_r = 1 + r ** 2 + r ** 4 / 3 + 2 * r ** 6 / 45 + r ** 8 / 315
    residual_from_K = sp.expand(
        (2 + sp.diff(K_explicit, r) + K_explicit / r) * C4_r - v_s * (1 + K_explicit ** 2)
    )
    P_from_x = sp.expand(
        (2 + 2 * a_s + 4 * b_s * x_p + 6 * c_s * x_p ** 2)
        * (1 + x_p + x_p ** 2 / 3 + 2 * x_p ** 3 / 45 + x_p ** 4 / 315)
        - v_s * (1 + x_p * (a_s + b_s * x_p + c_s * x_p ** 2) ** 2)
    )
    assert sp.simplify(residual_from_K - P_from_x.subs(x_p, r ** 2)) == 0
    print("  Pointwise completion-of-the-square & symbolic K(r) differentiation verified == 0!")

    print("\n=== 2. 50-Digit mpmath Cross-Checks (dps=50) ===")
    mp.mp.dps = 50
    for l_val in [0, 1, 2, 3]:
        for n_val in [0, 1, 2]:
            for m_val in [mp.mpf("0.5"), mp.mpf("1.0"), mp.mpf("2.0")]:
                A1 = 2 * n_val + abs(-l_val - 2) + 1
                v1 = A1 + m_val + mp.sqrt(m_val ** 2 + 2 * m_val * A1 + (-l_val - 1) ** 2)
                A2 = 2 * (n_val + 1) + abs(l_val) + 1
                v2 = A2 + m_val + mp.sqrt(m_val ** 2 + 2 * m_val * A2 + (l_val + 1) ** 2)
                assert abs(v1 - v2) < mp.mpf("1e-48")
    K_quad = 16 * mp.quad(lambda xx: xx * mp.exp(-4 * xx) * mp.cosh(mp.sqrt(xx)) ** 2, [0, mp.inf])
    K_series = mp.mpf(1) / 2 + mp.mpf(1) / 2 * mp.nsum(
        lambda j: mp.factorial(int(j) + 1) / mp.factorial(2 * int(j)), [0, mp.inf]
    )
    assert abs(K_quad - K_series) < mp.mpf("1e-45")
    print(f"  50-digit pairing + Gaussian K={mp.nstr(K_quad, 18)} (matches series to <1e-45)")

    print("\n=== 3. Pure-Python RK45 Radial ODE Shooting & Gap Limit ===")
    shooting_rows = []
    for m_val in [0.5, 1.0, 2.0]:
        for l_val in [-2, -1, 0, 1]:
            vs = np.linspace(0.5, 12.6, 52)
            vals = [shoot_dirac_2d(m_val, vv, l_val, -m_val, "lor", R=35.0) for vv in vs]
            roots = []
            for i in range(len(vs) - 1):
                if vals[i] * vals[i + 1] <= 0.0:
                    root = bisect_root(
                        lambda vv: shoot_dirac_2d(m_val, vv, l_val, -m_val, "lor", R=35.0),
                        vs[i],
                        vs[i + 1],
                        xtol=1e-10,
                    )
                    roots.append(root)
            assert len(roots) >= 2, f"Expected >=2 roots for m={m_val}, l={l_val}, got {roots}"
            ex = [v_exact(k, l_val, m_val) for k in range(2)]
            errs = [abs(r_num - r_ex) for r_num, r_ex in zip(roots[:2], ex)]
            assert all(e < 1e-4 for e in errs), f"Mismatch m={m_val} l={l_val}: {roots[:2]} vs {ex}"
            shooting_rows.append({"m": m_val, "l": l_val, "num": roots[:2], "exact": ex})
            print(f"  Lor m={m_val:.1f}, l={l_val:+d}: num={[round(u,7) for u in roots[:2]]} exact={[round(u,7) for u in ex]}")

    gap_rows = {"lor": {}, "sech2": {}}
    for pot in ["lor", "sech2"]:
        for delta in [1e-1, 1e-2, 1e-3, 1e-4]:
            vd = bisect_root(
                lambda vv: shoot_dirac_2d(1.0, vv, 0, -1.0 + delta, pot, R=40.0),
                3.0,
                5.0,
                xtol=1e-11,
            )
            gap_rows[pot][f"{delta:.0e}"] = vd
        print(
            f"  Gap limit m=1, l=0, pot={pot:5s}: "
            + ", ".join(f"d={k}->{val:.7f}" for k, val in gap_rows[pot].items())
        )
    assert abs(gap_rows["lor"]["1e-04"] - 4.0) < 2e-4
    assert 4.25 < gap_rows["sech2"]["1e-04"] < 4.38

    print("\n=== 4. Exact Rational sech^2 Enclosure (m=1, l=0) ===")
    v_lo = Fraction(17, 4)
    a_lo = Fraction(113, 100)
    b_lo = Fraction(3, 10)
    c_lo = Fraction(11, 200)
    C4 = [Fraction(1), Fraction(1), Fraction(1, 3), Fraction(2, 45), Fraction(1, 315)]

    def poly_mul(p, q):
        res = [Fraction(0)] * (len(p) + len(q) - 1)
        for i, pi in enumerate(p):
            for j, qj in enumerate(q):
                res[i + j] += pi * qj
        return res

    L = [2 + 2 * a_lo, 4 * b_lo, 6 * c_lo]
    Q = [a_lo, b_lo, c_lo]
    Q2 = poly_mul(Q, Q)
    R_poly = [v_lo] + [v_lo * q for q in Q2]
    LC = poly_mul(L, C4)
    P_coeffs = [LC[k] - (R_poly[k] if k < len(R_poly) else 0) for k in range(len(LC))]
    assert all(c > 0 for c in P_coeffs), f"Non-positive coeff: {P_coeffs}"
    print("  Lower v=17/4 (4.25): P coeffs =", [str(c) for c in P_coeffs], "ALL > 0")

    # Outer cap at R = 10: K(10) = 58113/10
    R_cap = 10.0
    K_cap = R_cap * float(a_lo + b_lo * Fraction(100) + c_lo * Fraction(10000))
    outer_floor = 2.0 - float(v_lo) * (1.0 + K_cap ** 2) / (math.cosh(R_cap) ** 2)
    assert outer_floor > 0.03
    print(f"  Outer cap at R=10: K(10)={K_cap:.1f}, residual floor >= 0.8166 (approx {outer_floor:.6f}) > 0.03")

    # Upper bound v = 219/50
    T = Fraction(1, 1)
    sumT = T
    for j in range(1, 7):
        T = T * Fraction(j + 1, (2 * j) * (2 * j - 1))
        sumT += T
    assert Fraction(6 + 2, (2 * 6 + 2) * (2 * 6 + 1)) <= Fraction(1, 20)
    K_bound = (1 + sumT + T * Fraction(1, 19)) / 2
    v_hi = Fraction(219, 50)
    rhs_hi = v_hi ** 2 / 5 - v_hi / 2
    assert K_bound < rhs_hi
    print(f"  Upper v=219/50 (4.38): K_bound={K_bound} ({float(K_bound):.8f}) < rhs={rhs_hi} ({float(rhs_hi):.8f})")

    out_dir = Path(__file__).resolve().parent.parent / "results"
    if os.access(out_dir.parent, os.W_OK):
        out_dir.mkdir(parents=True, exist_ok=True)
        summary = {
            "shooting": shooting_rows,
            "gap_limit": gap_rows,
            "lower_coeffs": [str(c) for c in P_coeffs],
            "upper_k_bound": str(K_bound),
            "upper_rhs": str(rhs_hi),
            "k_quad_50d": mp.nstr(K_quad, 20),
        }
        (out_dir / "verified_data.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print("\nALL PURE-PYTHON VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Generate publication figures for:
  "Exact Lower-Edge Threshold Spectrum, Endpoint Classification, and Certified
   Hyperbolic-Secant Enclosure for Two-Dimensional Radial Massive Dirac Wells"
"""

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def configure_style():
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.labelsize": 10,
        "axes.titlesize": 10.5,
        "legend.fontsize": 8.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.linewidth": 0.8,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    })


def v_exact(n, l, m):
    A = 2 * n + abs(l) + 1
    return A + m + np.sqrt(m ** 2 + 2 * m * A + (l + 1) ** 2)


def make_fig1(out_path, data):
    ms = np.linspace(0.05, 2.05, 250)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), constrained_layout=True)

    # Panel (a): Threshold ladder & pairing
    c_l0_n0 = "#1f5a8a"
    c_lm1_n0 = "#b03a2e"
    c_pair = "#117864"
    c_l1_n0 = "#7d3c98"

    ax1.plot(ms, v_exact(0, 0, ms), color=c_l0_n0, lw=2.0, label=r"$n=0,\ \ell=0\ (v_0(0)=2m+2)$")
    ax1.plot(ms, v_exact(0, -1, ms), color=c_lm1_n0, lw=2.0, label=r"$n=0,\ \ell=-1$")
    ax1.plot(ms, v_exact(0, 1, ms), color=c_l1_n0, lw=2.0, label=r"$n=0,\ \ell=1$")
    ax1.plot(ms, v_exact(1, 0, ms), color=c_pair, lw=2.6, label=r"Paired: $v_1(0) \equiv v_0(-2)$")
    ax1.plot(ms, v_exact(0, -2, ms), color="#f39c12", lw=1.4, ls="--")

    # Overlay RK45 shooting points from verified_data.json
    shoot = data["shooting"]
    pts_m, pts_v = [], []
    for row in shoot:
        if row["l"] in (-2, -1, 0, 1) and len(row["num"]) >= 1:
            pts_m.append(row["m"])
            pts_v.append(row["num"][0])
        if row["l"] == 0 and len(row["num"]) >= 2:
            pts_m.append(row["m"])
            pts_v.append(row["num"][1])
    ax1.scatter(pts_m, pts_v, s=26, color="#17202a", zorder=5, label="RK45 shooting")

    ax1.set_xlabel(r"Dirac mass $m$")
    ax1.set_ylabel(r"Threshold coupling $v_n(\ell)$")
    ax1.set_title(r"(a) Lorentzian threshold ladder and pairing")
    ax1.set_xlim(0.0, 2.1)
    ax1.set_ylim(1.8, 10.5)
    ax1.grid(True, alpha=0.25, lw=0.6)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

    # Panel (b): L^2 endpoint classification at l = -1
    ms2 = np.linspace(0.015, 0.45, 250)
    s_n0 = np.sqrt(2 * ms2 * v_exact(0, -1, ms2))
    s_n1 = np.sqrt(2 * ms2 * v_exact(1, -1, ms2))

    ax2.axhspan(0.0, 1.0, color="#c0392b", alpha=0.06)
    ax2.axhspan(1.0, 2.3, color="#1f618d", alpha=0.06)
    ax2.axhline(1.0, color="#34495e", ls="--", lw=1.2)
    ax2.plot(ms2, s_n0, color=c_lm1_n0, lw=2.0, label=r"$n=0\ (m_* = 1/6)$")
    ax2.plot(ms2, s_n1, color=c_l0_n0, lw=2.0, label=r"$n=1\ (m_* = 1/10)$")

    ax2.scatter([1 / 6, 1 / 10], [1.0, 1.0], color="#17202a", s=34, zorder=5)
    ax2.annotate(r"$(1/6,\, 1)$", xy=(1 / 6, 1.0), xytext=(0.20, 0.80),
                 arrowprops=dict(arrowstyle="->", lw=0.9, color="#17202a"), fontsize=8.5)
    ax2.annotate(r"$(1/10,\, 1)$", xy=(1 / 10, 1.0), xytext=(0.03, 1.25),
                 arrowprops=dict(arrowstyle="->", lw=0.9, color="#17202a"), fontsize=8.5)
    ax2.text(0.27, 0.58, r"Non-$L^2$ ($s \leq 1$)", color="#922b21", fontsize=8.8)
    ax2.text(0.03, 1.85, r"$L^2(r\,dr)$ ($s > 1$)", color="#154360", fontsize=8.8)

    ax2.set_xlabel(r"Dirac mass $m$")
    ax2.set_ylabel(r"Decay exponent $s = \sqrt{2 m v_n(-1)}$")
    ax2.set_title(r"(b) Sharp $L^2$ endpoint transition ($\ell = -1$)")
    ax2.set_xlim(0.0, 0.45)
    ax2.set_ylim(0.0, 2.2)
    ax2.grid(True, alpha=0.25, lw=0.6)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92)

    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def make_fig2(out_path, data):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), constrained_layout=True)

    # Panel (a): Gap limit trajectory vs certified sech^2 enclosure
    deltas = np.array([1e-1, 1e-2, 1e-3, 1e-4])
    v_lor = np.array([data["gap_limit"]["lor"][f"{d:.0e}"] for d in deltas])
    v_sech = np.array([data["gap_limit"]["sech2"][f"{d:.0e}"] for d in deltas])

    ax1.axhspan(4.25, 4.38, color="#117864", alpha=0.18, label=r"Certified enclosure $[17/4,\, 219/50]$")
    ax1.axhline(4.25, color="#117864", lw=1.4, ls="-")
    ax1.axhline(4.38, color="#117864", lw=1.4, ls="--")
    ax1.axhline(4.00, color="#1f5a8a", lw=1.4, ls=":", label=r"Lorentzian threshold $v_0^{\mathrm{Lor}}(0)=4$")

    ax1.semilogx(deltas, v_sech, "o-", color="#b03a2e", lw=1.8, ms=5.5, label=r"$\mathrm{sech}^2$ shooting $v(\delta)$")
    ax1.semilogx(deltas, v_lor, "s-", color="#1f5a8a", lw=1.8, ms=5.0, label=r"Lorentzian shooting $v(\delta)$")

    ax1.set_xlabel(r"Gap offset $\delta = E + m$")
    ax1.set_ylabel(r"Gap crossing coupling $v(\delta)$")
    ax1.set_title(r"(a) Gap limit ($\delta \to 0^+$) and $\mathrm{sech}^2$ bracket")
    ax1.invert_xaxis()
    ax1.set_ylim(3.62, 4.46)
    ax1.grid(True, which="both", alpha=0.25, lw=0.6)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=8.0)

    # Panel (b): Pointwise lower-bound residual polynomial P(x)
    xs = np.linspace(0.0, 2.5, 300)
    a, b, c, v = 113 / 100, 3 / 10, 11 / 200, 17 / 4
    L = 2 + 2 * a + 4 * b * xs + 6 * c * xs ** 2
    C4 = 1 + xs + xs ** 2 / 3 + 2 * xs ** 3 / 45 + xs ** 4 / 315
    R = v * (1 + xs * (a + b * xs + c * xs ** 2) ** 2)
    P_x = L * C4 - R
    exact_x = L * (np.cosh(np.sqrt(xs)) ** 2) - R

    ax2.plot(xs, exact_x, color="#1f5a8a", lw=2.0, label=r"Exact $\cosh^2(\sqrt{x})$ weighted residual")
    ax2.plot(xs, P_x, color="#117864", lw=1.8, ls="--", label=r"Taylor certificate polynomial $P(x)$")
    ax2.fill_between(xs, 0.0, P_x, color="#117864", alpha=0.14)
    ax2.axhline(0.0, color="#34495e", lw=0.9, ls=":")
    ax2.scatter([0.0], [0.01], color="#b03a2e", s=28, zorder=5)
    ax2.annotate(r"$P(0) = 1/100 > 0$", xy=(0.0, 0.01), xytext=(0.45, 0.75),
                 arrowprops=dict(arrowstyle="->", lw=0.9, color="#b03a2e"), fontsize=8.5)

    ax2.set_xlabel(r"Squared radius $x = r^2$")
    ax2.set_ylabel(r"Weighted residual")
    ax2.set_title(r"(b) Certified lower-bound polynomial ($v = 17/4$)")
    ax2.set_xlim(-0.05, 2.5)
    ax2.set_ylim(-0.1, 6.5)
    ax2.grid(True, alpha=0.25, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8.2)

    fig.savefig(out_path, dpi=300)
    plt.close(fig)


def main():
    configure_style()
    root = Path(__file__).resolve().parent.parent
    data = json.loads((root / "results" / "verified_data.json").read_text(encoding="utf-8"))
    make_fig1(root / "figures" / "fig1_lorentzian_ladder.pdf", data)
    make_fig2(root / "figures" / "fig2_sech2_enclosure.pdf", data)
    print("Generated main figures successfully.")


if __name__ == "__main__":
    main()

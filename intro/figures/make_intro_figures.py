#!/usr/bin/env python3
"""Generate companion introduction figure for 2D radial massive Dirac wells."""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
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

    root = Path(__file__).resolve().parents[2]
    data = json.loads((root / "results" / "verified_data.json").read_text(encoding="utf-8"))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), constrained_layout=True)

    # Panel (a): Well profiles W_Lor vs W_sech2
    rs = np.linspace(0.0, 4.0, 300)
    w_lor = 1.0 / (1.0 + rs ** 2)
    w_sech2 = 1.0 / (np.cosh(rs) ** 2)
    ax1.plot(rs, -w_lor, color="#1f5a8a", lw=2.0, label=r"Lorentzian $-1/(1+r^2)$ (deeper tail)")
    ax1.plot(rs, -w_sech2, color="#b03a2e", lw=2.0, label=r"Hyperbolic secant $-\mathrm{sech}^2(r)$")
    ax1.fill_between(rs, -w_lor, -w_sech2, color="#1f5a8a", alpha=0.14)
    ax1.axhline(0.0, color="#34495e", lw=0.8, ls=":")
    ax1.set_xlabel(r"Radius $r$")
    ax1.set_ylabel(r"Normalized well $-W(r)$")
    ax1.set_title(r"(a) Pointwise well comparison ($\cosh r \geq \sqrt{1+r^2}$)")
    ax1.set_xlim(0.0, 4.0)
    ax1.set_ylim(-1.08, 0.08)
    ax1.grid(True, alpha=0.25, lw=0.6)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=8.3)

    # Panel (b): Certified coupling bracket vs numerical shooting
    deltas = np.array([1e-1, 1e-2, 1e-3, 1e-4])
    v_sech = np.array([data["gap_limit"]["sech2"][f"{d:.0e}"] for d in deltas])
    ax2.axhspan(4.25, 4.38, color="#117864", alpha=0.18, label=r"Certified bracket $[17/4,\, 219/50]$")
    ax2.axhline(4.25, color="#117864", lw=1.4)
    ax2.axhline(4.38, color="#117864", lw=1.4, ls="--")
    ax2.axhline(4.00, color="#1f5a8a", lw=1.4, ls=":", label=r"Exact Lorentzian floor $v_0^{\mathrm{Lor}}(0)=4$")
    ax2.semilogx(deltas, v_sech, "o-", color="#b03a2e", lw=1.9, ms=5.5, label=r"$\mathrm{sech}^2$ crossing $v(\delta)$")
    ax2.invert_xaxis()
    ax2.set_xlabel(r"Gap distance $\delta = E + m$")
    ax2.set_ylabel(r"Coupling strength $v$")
    ax2.set_title(r"(b) Certified lower-edge threshold for $\mathrm{sech}^2(r)$")
    ax2.set_ylim(3.92, 4.44)
    ax2.grid(True, which="both", alpha=0.25, lw=0.6)
    ax2.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=8.2)

    out_path = root / "intro" / "figures" / "fig1_dirac_wells_intro.pdf"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    print("Generated intro figure successfully.")


if __name__ == "__main__":
    main()

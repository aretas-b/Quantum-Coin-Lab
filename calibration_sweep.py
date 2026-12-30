"""Quantum Coin Lab | How many measurements should go toward calibration?

Run: python calibration_sweep.py
Requires NumPy and Matplotlib. Writes a CSV and a graph in results/.

The original H-T-H experiment reserved 25% of its measurements for checking
known answers. Here the total budget stays fixed while that share changes.
The gates are ideal and each recorded bit has the same chance of flipping.
"""

import csv
from math import sqrt
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


BUDGETS = (100, 2000)
SHARES = (0, 10, 20, 25, 30, 40, 50, 60, 70, 80, 90)
REPEATS = 10_000
SEED = 42
FLIP_RATE = 0.15
IDEAL = (1 - 1 / sqrt(2)) / 2  # Probability of 1 after H, T, H on |0>.


def simulate(budget, percent, flip_rate=FLIP_RATE):
    """Compare estimates with the known ideal probability for this circuit."""
    calibration = budget * percent // 100
    zeros = calibration // 2
    ones = calibration - zeros
    target = budget - calibration
    if target <= 0 or (percent and min(zeros, ones) < 1):
        raise ValueError("Reserve shots for the circuit and both calibration states.")
    if not 0 <= flip_rate <= 1:
        raise ValueError("The flip rate must be between 0 and 1.")

    # Give each setting its own repeatable sequence, even if we reorder the sweep.
    rng = np.random.default_rng([SEED, budget, percent])

    # A recorded 1 comes from a flipped 0 or a correctly recorded 1.
    # The binomial draw counts the ones in many independent shots at once.
    recorded = (1 - IDEAL) * flip_rate + IDEAL * (1 - flip_rate)
    observed = rng.binomial(target, recorded, REPEATS) / target
    estimate = observed.copy()
    failures = 0

    if calibration:
        # Estimate the two error rates separately from known zeros and ones.
        e0 = rng.binomial(zeros, flip_rate, REPEATS) / zeros
        e1 = rng.binomial(ones, flip_rate, REPEATS) / ones
        scale = 1 - (e0 + e1)
        valid = scale > 0
        failures = int((~valid).sum())
        # If calibration fails, count the uncorrected target estimate instead
        # of dropping that run or spending extra shots on another attempt.
        estimate[valid] = (observed[valid] - e0[valid]) / scale[valid]
        estimate = np.clip(estimate, 0, 1)

    errors = 100 * np.abs(estimate - IDEAL)
    return {
        "budget": budget, "calibration_percent": percent,
        "known_zero": zeros, "known_one": ones, "target": target,
        "flip_rate": flip_rate, "repeats": REPEATS, "seed": SEED,
        "mean_error_pp": float(errors.mean()),
        "monte_carlo_se_pp": float(errors.std(ddof=1) / sqrt(REPEATS)),
        "fallbacks": failures,
    }


def plot_results(rows, path):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), sharey=True)
    fig.subplots_adjust(left=0.085, right=0.97, bottom=0.24, top=0.76, wspace=0.1)
    fig.suptitle("How many measurements should go toward calibration?",
                 fontsize=16, fontweight="bold", y=0.97)
    fig.text(0.5, 0.875, f"H-T-H circuit  |  {FLIP_RATE:.0%} readout error  |  "
             f"{REPEATS:,} simulations per setting", ha="center", color="#49566b")

    for ax, budget in zip(axes, BUDGETS):
        group = [row for row in rows if row["budget"] == budget]
        raw = next(row for row in group if row["calibration_percent"] == 0)
        corrected = [row for row in group if row["calibration_percent"] > 0]
        x = [row["calibration_percent"] for row in corrected]
        y = [row["mean_error_pp"] for row in corrected]
        ax.axhline(raw["mean_error_pp"], color="#a95419", linestyle="--",
                   label="No calibration", linewidth=1.6)
        ax.plot(x, y, "o-", color="#146677", linewidth=2, markersize=5,
                label="With calibration")
        ax.scatter(25, y[x.index(25)], s=115, facecolors="none",
                   edgecolors="#673db3", linewidths=1.8, zorder=3, label="Original 25%")
        ax.set_title(f"{budget:,} total measurements", fontsize=12, pad=9)
        ax.set_xticks([10, 25, 40, 50, 60, 70, 80, 90])
        ax.set_xlabel("Measurements used for calibration (%)", labelpad=8)
        ax.set_ylim(bottom=0)
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", alpha=0.2)
    axes[0].set_ylabel("Mean absolute error (percentage points)", labelpad=8)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center",
               ncol=3, frameon=False, bbox_to_anchor=(0.5, 0.01))
    fig.savefig(path, dpi=170)
    plt.close(fig)


def main():
    rows = [simulate(b, share) for b in BUDGETS for share in SHARES]
    folder = Path(__file__).resolve().parent / "results"
    folder.mkdir(exist_ok=True)
    with (folder / "calibration_sweep.csv").open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    plot_results(rows, folder / "calibration_sweep.png")

    print("Mean absolute error in percentage points (lower is better)")
    print("Budget    Calibration    Error    MC std. error    Fallbacks")
    for row in rows:
        print(f"{row['budget']:6,} {row['calibration_percent']:13}% "
              f"{row['mean_error_pp']:8.2f} {row['monte_carlo_se_pp']:15.3f} "
              f"{row['fallbacks']:12}")
    print("Small differences can reflect simulation noise. See results/ for details.")


if __name__ == "__main__":
    main()

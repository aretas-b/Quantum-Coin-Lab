# Quantum Coin Lab: one-qubit learning version
import random
import math
import csv
from pathlib import Path
import matplotlib.pyplot as plt


# Change the two amplitudes using a quantum gate.
def apply_gate(state, gate):
    a = state[0]
    b = state[1]
    if gate == "H":
        return [(a + b) / math.sqrt(2), (a - b) / math.sqrt(2)]
    if gate == "X":
        return [b, a]
    if gate == "Z":
        return [a, -b]
    if gate == "T":
        return [a, b * (1 + 1j) / math.sqrt(2)]
    raise ValueError("Unknown gate: " + gate)


# The square of the second amplitude's size is the chance of a one.
def measure(state):
    if random.random() < abs(state[1]) ** 2:
        return 1
    return 0


# Each trial begins at zero. M measures and resets the state.
def run_trial(gates, e0=0, e1=0):
    state = [1, 0]
    for gate in gates:
        if gate == "M":
            bit = measure(state)
            state = [1, 0] if bit == 0 else [0, 1]
        else:
            state = apply_gate(state, gate)

    # Only the final recorded bit is affected by readout error.
    bit = measure(state)
    if bit == 0 and random.random() < e0:
        return 1
    if bit == 1 and random.random() < e1:
        return 0
    return bit


# Return the fraction of trials that recorded a one.
def run_trials(gates, shots, e0=0, e1=0):
    ones = 0
    for _ in range(shots):
        ones += run_trial(gates, e0, e1)
    return ones / shots


# Both methods spend the same total number of shots.
def compare_methods(gates, budget, error):
    raw = run_trials(gates, budget, error, error)
    calibration = budget // 4
    zero_shots = calibration // 2
    one_shots = calibration - zero_shots
    target_shots = budget - calibration

    # Prepare known zero and one states to estimate the readout errors.
    e0 = run_trials([], zero_shots, error, error)
    e1 = 1 - run_trials(["X"], one_shots, error, error)
    observed = run_trials(gates, target_shots, error, error)

    # Undo the estimated readout bias and keep the result between 0 and 1.
    if 1 - e0 - e1 <= 0:
        return raw, None
    corrected = (observed - e0) / (1 - e0 - e1)
    corrected = max(0, min(1, corrected))
    return raw, corrected


# Check a few known outcomes before running the experiment.
def check_simulator():
    random.seed(7)
    assert run_trials(["H", "H"], 100) == 0
    assert run_trials(["H", "Z", "H"], 100) == 1
    assert run_trials(["X"], 100) == 1
    assert abs(run_trials(["H", "M", "H"], 4000) - 0.5) < 0.04
    assert abs(run_trials(["H", "T", "H"], 4000) - 0.146447) < 0.04
    assert run_trials(["X"], 100, 0, 1) == 0
    print("All six checks passed.")


# Repeat each condition 100 times with each of ten random seeds.
def experiment():
    gates = ["H", "T", "H"]
    ideal = (1 - 1 / math.sqrt(2)) / 2
    repeats = 100
    seed_rows = []
    for seed in range(1, 11):
        random.seed(seed)
        for budget in [100, 2000]:
            for error in [0, 0.15]:
                raw_error = 0
                corrected_error = 0
                failures = 0
                for _ in range(repeats):
                    raw, corrected = compare_methods(gates, budget, error)
                    raw_error += abs(raw - ideal)
                    if corrected is None:
                        failures += 1
                    else:
                        corrected_error += abs(corrected - ideal)
                valid = repeats - failures
                average = corrected_error / valid if valid else None
                seed_rows.append([seed, budget, error, repeats, ideal,
                                  raw_error / repeats, average, failures])
    return seed_rows


def save_results(seed_rows):
    folder = Path(__file__).resolve().parent / "results"
    folder.mkdir(exist_ok=True)
    with open(folder / "seed_results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["seed", "shots", "readout_error", "repeats", "ideal_p_one",
                         "raw_average_error", "calibrated_average_error", "failed_calibrations"])
        writer.writerows(seed_rows)

    # Summarize the average error for each seed and its range across seeds.
    rows = []
    for budget in [100, 2000]:
        for error in [0, 0.15]:
            group = [r for r in seed_rows if r[1] == budget and r[2] == error]
            raw = [r[5] for r in group]
            corrected = [r[6] for r in group if r[6] is not None]
            failures = sum(r[7] for r in group)
            rows.append([budget, error, len(group), group[0][3], group[0][4],
                         sum(raw) / len(raw),
                         sum(corrected) / len(corrected) if corrected else float("nan"),
                         min(raw), max(raw),
                         min(corrected) if corrected else float("nan"),
                         max(corrected) if corrected else float("nan"), failures])
    with open(folder / "summary.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["shots", "readout_error", "seeds", "repeats_per_seed", "ideal_p_one",
                         "raw_average_error", "calibrated_average_error", "raw_min", "raw_max",
                         "calibrated_min", "calibrated_max", "failed_calibrations"])
        writer.writerows(rows)

    labels = []
    raw_errors = []
    calibrated_errors = []
    for row in rows:
        labels.append(str(row[0]) + " shots\n" + str(int(row[1] * 100)) + "% error")
        raw_errors.append(row[5] * 100)
        calibrated_errors.append(row[6] * 100)
        print(labels[-1].replace("\n", ", "), "| Raw:", round(row[5] * 100, 2),
              "| Calibrated:", round(row[6] * 100, 2), "| Failed:", row[11])

    positions = list(range(len(rows)))
    raw_range = [[(r[5] - r[7]) * 100 for r in rows],
                 [(r[8] - r[5]) * 100 for r in rows]]
    calibrated_range = [[(r[6] - r[9]) * 100 for r in rows],
                        [(r[10] - r[6]) * 100 for r in rows]]
    plt.bar([x - 0.18 for x in positions], raw_errors, 0.36, label="Raw",
            yerr=raw_range, capsize=3)
    plt.bar([x + 0.18 for x in positions], calibrated_errors, 0.36, label="Calibrated",
            yerr=calibrated_range, capsize=3)
    plt.xticks(positions, labels)
    plt.ylabel("Average absolute error (percentage points)")
    plt.title("Is readout calibration worth the shots?\nBars: mean; whiskers: range across 10 seeds")
    plt.legend()
    plt.tight_layout()
    plt.savefig(folder / "readout_experiment.png", dpi=160)
    plt.close()


if __name__ == "__main__":
    check_simulator()
    save_results(experiment())

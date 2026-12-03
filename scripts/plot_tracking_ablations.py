"""Generate the three-panel projection version of the paper's Fig. 2."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "sources/evaluations"
OUTPUT = ROOT / "media/tracking-ablations.svg"

POLICIES = (
    ("nominal", "Nominal", "#4D4D4D"),
    ("pos-ref-only", "Pos-ref\nonly", "#66A61E"),
    ("no-history", "No\nhistory", "#7570B3"),
    ("history-20", "History-20", "#E7298A"),
)
METRICS = (
    ("error_anchor_pos", "Base position", "m"),
    ("error_anchor_rot", "Base orientation", "rad"),
    ("error_joint_vel", "Joint velocity", "rad/s"),
)


def load_evaluation(policy):
    """Read the successful, valid motions used by the paper figure."""
    path = DATA / f"{policy}.csv"
    with path.open(newline="", encoding="utf-8") as file:
        rows = [
            row for row in csv.DictReader(file)
            if all(row[key].strip().lower() in {"1", "true", "yes"}
                   for key in ("valid_for_success_eval", "success"))
        ]
    motions = [Path(row["motion_file"]).name for row in rows]
    values = np.asarray([[float(row[key]) for key, _, _ in METRICS] for row in rows])
    if len(motions) != 1024 or len(set(motions)) != len(motions) or not np.isfinite(values).all():
        raise ValueError(f"{path} must contain 1,024 unique valid motions with finite errors")
    return motions, values


def main():
    evaluations = [load_evaluation(policy) for policy, _, _ in POLICIES]
    nominal_motions = set(evaluations[0][0])
    if any(set(motions) != nominal_motions for motions, _ in evaluations[1:]):
        raise ValueError("The four policies were not evaluated on the same motions")

    figure, axes = plt.subplots(1, 3, figsize=(12.8, 4.8))
    figure.subplots_adjust(left=0.055, right=0.99, bottom=0.19, top=0.86, wspace=0.27)
    positions = np.arange(1, len(POLICIES) + 1)
    for index, (axis, (_, title, unit)) in enumerate(zip(axes, METRICS)):
        values = [metrics[:, index] for _, metrics in evaluations]
        axis.axhline(np.median(values[0]), color="#4d4d4d", linewidth=1.2, linestyle=":")
        rng = np.random.default_rng(7)
        for position, points, (_, _, color) in zip(positions, values, POLICIES):
            sample = rng.choice(points, 350, replace=False)
            jitter = rng.uniform(-0.15, 0.15, size=sample.size)
            axis.scatter(position + jitter, sample, s=6, c=color, alpha=0.12, linewidths=0)
        box = axis.boxplot(
            values, positions=positions, widths=0.52, whis=1.5, showfliers=False,
            patch_artist=True, medianprops={"color": "#222222", "linewidth": 1.5},
            whiskerprops={"color": "#555555"}, capprops={"color": "#555555"},
        )
        for patch, (_, _, color) in zip(box["boxes"], POLICIES):
            patch.set(facecolor=color, edgecolor=color, alpha=0.62)
        limits = np.concatenate([line.get_ydata() for line in box["whiskers"]])
        low, high = limits.min(), limits.max()
        margin = 0.04 * (high - low)
        axis.set_ylim(max(0, low - margin), high + margin)
        axis.set_title(f"{title} ({unit})", fontsize=17, pad=12, color="#142b44")
        axis.set_xticks(positions)
        axis.set_xticklabels([label for _, label, _ in POLICIES], fontsize=12)
        axis.tick_params(axis="both", length=0, pad=8)
        axis.tick_params(axis="y", labelsize=11)
        nominal_mean = np.mean(values[0])
        for position, points, (policy, _, _) in zip(positions[1:], values[1:], POLICIES[1:]):
            change = 100 * (np.mean(points) / nominal_mean - 1)
            label = f"{change:+.0f}%".replace("-", "−")
            emphasis = policy == "no-history" and index < 2
            axis.annotate(
                label, (position, 0), xycoords=axis.get_xaxis_transform(),
                xytext=(0, -42), textcoords="offset points", ha="center", va="top",
                color="#142b44", fontsize=13, fontweight="bold" if emphasis else "normal",
            )
        axis.grid(axis="y", color="#dce4e8", linewidth=0.8)
        axis.set_axisbelow(True)
        for side in ("top", "right"):
            axis.spines[side].set_visible(False)
        for side in ("bottom", "left"):
            axis.spines[side].set_color("#9babb4")

    with matplotlib.rc_context({"svg.hashsalt": "yahmp-tracking-ablations"}):
        figure.savefig(OUTPUT, format="svg", metadata={"Date": None}, facecolor="white")
    plt.close(figure)
    print(f"Saved {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

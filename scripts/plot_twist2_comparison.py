"""Plot the TWIST2 relative errors reported in Table II of the conference paper."""

from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from fontTools.ttLib import TTFont
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "media" / "twist2-comparison.svg"
RESULTS = (
    ("Base position", 0, 32),
    ("Base orientation", 1, 36),
    ("Key-body position", 2.3, -10),
    ("Key-body orientation", 3.3, 51),
    ("Joint position", 4.6, 38),
    ("Joint velocity", 5.6, 81),
)


def signed_percent(value):
    return f"{value:+d}%".replace("-", "−") if value else "0%"


def draw_comparison():
    ink, muted = "#142b44", "#475c70"
    better, worse = "#176b61", "#913d27"

    figure, axis = plt.subplots(figsize=(11.4, 3.45))
    figure.subplots_adjust(left=.20, right=.98, bottom=.12, top=.86)
    labels, positions, changes = zip(*RESULTS)
    colors = [better if change < 0 else worse for change in changes]
    axis.barh(positions, changes, height=.54, color=colors)
    axis.set_yticks(positions, labels)
    axis.invert_yaxis()
    axis.set_xlim(-28, 94)
    axis.set_xticks([0], ["0%"])
    axis.tick_params(axis="y", length=0, pad=10, labelsize=14, labelcolor=ink)
    axis.tick_params(axis="x", length=0, pad=7, labelsize=11, labelcolor=muted)
    axis.axvline(0, color=muted, linewidth=1)
    for spine in axis.spines.values():
        spine.set_visible(False)

    for position, change, color in zip(positions, changes, colors):
        offset = 2 if change > 0 else -2
        axis.text(change + offset, position, signed_percent(change), va="center",
                  ha="left" if change > 0 else "right", fontsize=14,
                  color=color)

    for midpoint, label, color in ((-14, "Lower TWIST2 error", better), (47, "Higher TWIST2 error", worse)):
        axis.text(midpoint, 1.035, label, transform=axis.get_xaxis_transform(),
                  ha="center", va="bottom", fontsize=12, color=color)

    figure.savefig(OUTPUT, format="svg", metadata={"Date": None})
    plt.close(figure)


def main():
    OUTPUT.parent.mkdir(exist_ok=True)
    with TemporaryDirectory() as directory:
        # Matplotlib needs the OpenType version of the deck's web font.
        font_path = Path(directory) / "Satoshi-Regular.otf"
        with TTFont(ROOT / "fonts" / "satoshi_regular.woff") as font:
            font.flavor = None
            font.save(font_path)
        font_manager.fontManager.addfont(str(font_path))
        with matplotlib.rc_context({
            "font.family": "Satoshi",
            "svg.fonttype": "path",
            "svg.hashsalt": "yahmp-twist2-comparison",
        }):
            draw_comparison()


if __name__ == "__main__":
    main()

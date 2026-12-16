"""Draw the compact policy-input sketches for the motion command ablation."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import PathPatch, Rectangle
from matplotlib.path import Path as PlotPath

MEDIA = Path(__file__).resolve().parents[1] / "media"
INK = "#142b44"
ACCENT = "#16687c"
MUTED = "#65788a"
REMOVED = "#913d27"


def draw_motion_reference_diagram(include_velocities, output):
    figure = plt.figure(figsize=(5.7, 1.53))
    axis = figure.add_axes((0, 0, 1, 1), xlim=(0, 12.2), ylim=(0.12, 3.40))
    axis.set_aspect("equal", adjustable="box")
    axis.set_axis_off()

    def label(x, y, text, *, size=13, color=INK, align="center"):
        return axis.text(x, y, text, ha=align, va="center", fontsize=size, color=color)

    def arrow(start, end):
        axis.annotate("", xy=end, xytext=start, arrowprops={
            "arrowstyle": "-|>", "color": "black", "linewidth": 1.25,
            "shrinkA": 0, "shrinkB": 0, "mutation_scale": 10,
        })

    position_y, velocity_y, base_y = 2.90, 2.29, 1.68
    proprioception_y, policy_y = .65, 1.46
    input_label_x, input_wire_x = 2.08, 5.14
    command_bus, observation_bus = 6.04, 7.59
    policy_x, policy_width = 8.53, 1.86

    # Group only the components of the motion command under the reference brace.
    brace = PlotPath(
        [(1.94, 3.08), (1.66, 3.08), (1.88, 2.37), (1.58, 2.29),
         (1.88, 2.21), (1.66, 1.50), (1.94, 1.50)],
        [PlotPath.MOVETO] + [PlotPath.CURVE4] * 6,
    )
    axis.add_patch(PathPatch(brace, fill=False, edgecolor=ACCENT, linewidth=1.15))
    label(.75, velocity_y, "Reference", size=10, color=ACCENT)

    label(input_label_x, position_y, "Joint positions", size=12, align="left")
    velocity_label = label(input_label_x, velocity_y, "Joint velocities", size=12,
                           color=INK if include_velocities else MUTED, align="left")
    label(input_label_x, base_y, "Base references", size=12, align="left")
    label(input_label_x, proprioception_y, "Proprioception", size=12, align="left")

    axis.plot([command_bus, command_bus], [base_y - .12, position_y + .12],
              color="black", linewidth=2.0, solid_capstyle="round")
    axis.plot([observation_bus, observation_bus], [proprioception_y - .12, velocity_y + .12],
              color="black", linewidth=2.0, solid_capstyle="round")

    arrow((input_wire_x, position_y), (command_bus, position_y))
    arrow((input_wire_x, base_y), (command_bus, base_y))
    if include_velocities:
        arrow((input_wire_x, velocity_y), (command_bus, velocity_y))
    else:
        figure.canvas.draw()
        label_right = velocity_label.get_window_extent().x1
        strike_end = axis.transData.inverted().transform((label_right, 0))[0] + .05
        axis.plot([input_label_x - .05, strike_end], [velocity_y, velocity_y],
                  color=REMOVED, linewidth=1.35, solid_capstyle="round")
        axis.plot([input_wire_x, 5.52], [velocity_y, velocity_y],
                  color=MUTED, linestyle="--", linewidth=1.15)
        label(5.73, velocity_y, "×", size=18, color=REMOVED)

    arrow((command_bus, velocity_y), (observation_bus, velocity_y))
    arrow((input_wire_x, proprioception_y), (observation_bus, proprioception_y))
    arrow((observation_bus, policy_y), (policy_x, policy_y))

    axis.add_patch(Rectangle(
        (policy_x, policy_y - .42), policy_width, .84,
        facecolor="white", edgecolor=INK, linewidth=1.25,
    ))
    label(policy_x + policy_width / 2, policy_y, "Policy")
    arrow((policy_x + policy_width, policy_y), (12, policy_y))

    figure.savefig(output, format="svg", transparent=True, metadata={"Date": None})
    plt.close(figure)


if __name__ == "__main__":
    MEDIA.mkdir(exist_ok=True)
    with matplotlib.rc_context({"mathtext.fontset": "cm", "svg.hashsalt": "yahmp-motion-reference"}):
        draw_motion_reference_diagram(True, MEDIA / "motion-reference-nominal.svg")
        draw_motion_reference_diagram(False, MEDIA / "motion-reference-pos-only.svg")

"""Draw the joint-target computation for the two action variants in Eqs. 4–5."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle

MEDIA = Path(__file__).resolve().parents[1] / "media"
INK = "#142b44"
ACCENT = "#16687c"


def draw_action_diagram(residual, output):
    figure = plt.figure(figsize=(5.4, 1.55))
    axis = figure.add_axes((0, 0, 1, 1), xlim=(0, 10.2), ylim=(.56, 3.48))
    axis.set_aspect("equal", adjustable="box")
    axis.set_axis_off()

    def label(x, y, text, *, size=13, color=INK, align="center"):
        axis.text(x, y, text, ha=align, va="center", fontsize=size, color=color)

    def wire(xs, ys, color=INK):
        axis.plot(xs, ys, color=color, linewidth=1.35, solid_capstyle="round")

    def arrow(start, end, color=INK):
        axis.annotate("", xy=end, xytext=start, arrowprops={
            "arrowstyle": "-|>", "color": color, "linewidth": 1.35,
            "shrinkA": 0, "shrinkB": 0, "mutation_scale": 11,
        })

    ref = r"\mathbf{q}_{\mathrm{ref}}"
    default = r"\mathbf{q}_{\mathrm{default}}"
    target = r"\mathbf{q}_{\mathrm{target}}"
    scaled_action = r"\alpha \odot \mathbf{a}"
    origin = ref if residual else default
    label(5.1, 3.15, fr"${target} = {origin} + {scaled_action}$", size=20)

    center_y = 1.45
    ref_y = 1.8
    other_y = 1.10
    bus_x = 2.2
    bus_width = .11
    policy_x = 2.67
    policy_width = 1.63
    gain_left = 5.31
    gain_right = 6.29
    sum_x = 7.83
    sum_radius = .26
    component_style = {"facecolor": "white", "edgecolor": INK, "linewidth": 1.25}
    axis.add_patch(Rectangle((policy_x, center_y - .42), policy_width, .84, **component_style))
    label(policy_x + policy_width / 2, center_y, "Policy")
    axis.add_patch(Polygon(
        [(gain_left, center_y - .42), (gain_left, center_y + .42), (gain_right, center_y)],
        **component_style,
    ))
    label(gain_left + .32, center_y, r"$\alpha$", size=14)
    axis.add_patch(Circle((sum_x, center_y), sum_radius, **component_style))
    label(sum_x, center_y, "+", size=13)

    axis.add_patch(Rectangle((bus_x, other_y - .12), bus_width, ref_y - other_y + .24, color=INK))
    label(.20, ref_y + .26, fr"${ref}$", align="left")
    label(.20, other_y - .24, "Other inputs", size=9, align="left")
    wire([.20, bus_x], [ref_y, ref_y])
    wire([.20, bus_x], [other_y, other_y])
    arrow((bus_x + bus_width, center_y), (policy_x, center_y))

    arrow((policy_x + policy_width, center_y), (gain_left, center_y))
    label(4.82, center_y + .25, r"$\mathbf{a}$")
    arrow((gain_right, center_y), (sum_x - sum_radius, center_y))
    label(6.96, center_y + .28, fr"${scaled_action}$", size=12)
    arrow((sum_x + sum_radius, center_y), (10.02, center_y))
    label(9.1, center_y + .29, fr"${target}$")

    if residual:
        tap_x, bypass_y = 1.44, 2.57
        wire([tap_x, tap_x, sum_x], [ref_y, bypass_y, bypass_y], ACCENT)
        axis.add_patch(Circle((tap_x, ref_y), .055, color=INK))
        label(sum_x + .19, 2.24, fr"${ref}$", color=ACCENT, align="left")
        arrow((sum_x, bypass_y), (sum_x, center_y + sum_radius), ACCENT)
    else:
        default_y = center_y + .75
        label(sum_x, default_y + .34, fr"${default}$", color=ACCENT)
        arrow((sum_x, default_y), (sum_x, center_y + sum_radius), ACCENT)

    figure.savefig(output, format="svg", transparent=True, metadata={"Date": None})
    plt.close(figure)


if __name__ == "__main__":
    MEDIA.mkdir(exist_ok=True)
    with matplotlib.rc_context({"mathtext.fontset": "cm", "svg.hashsalt": "yahmp-action-diagrams"}):
        draw_action_diagram(True, MEDIA / "residual-actions.svg")
        draw_action_diagram(False, MEDIA / "non-residual-actions.svg")

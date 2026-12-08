"""Rebuild every figure in The "Pro Enough" Guide to Ham Radio & Emergency Communications.

Run from anywhere:
  uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
Writes SVG files next to this script.
"""
from pathlib import Path

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Rectangle, Polygon, Arc, FancyBboxPatch

OUT = Path(__file__).resolve().parent
BLUE, RED, GREEN, INK, GRAY, LIGHT = "#2563eb", "#dc2626", "#16a34a", "#0f172a", "#64748b", "#e2e8f0"
ORANGE = "#d97706"
plt.rcParams.update({
    "svg.fonttype": "none", "font.size": 11, "axes.edgecolor": INK, "axes.labelcolor": INK,
    "xtick.color": INK, "ytick.color": INK, "axes.spines.top": False, "axes.spines.right": False,
    "figure.facecolor": "white", "axes.facecolor": "white", "legend.frameon": False,
    "font.family": "sans-serif",
})


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight")
    plt.close(fig)
    print("wrote", name)


def arrow(ax, p, q, color=INK, lw=1.8, style="-|>", ms=14):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, color=color, lw=lw))


# 1. Where the services live on the dial -----------------------------------
def fig_spectrum():
    fig, ax = plt.subplots(figsize=(7.0, 4.2))
    # (label, low MHz, high MHz, row, color)
    items = [
        ("80 m", 3.5, 4.0, 0, BLUE), ("40 m", 7.0, 7.3, 0, BLUE), ("20 m", 14.0, 14.35, 0, BLUE),
        ("15 m", 21.0, 21.45, 0, BLUE), ("10 m", 28.0, 29.7, 0, BLUE), ("6 m", 50, 54, 0, BLUE),
        ("2 m", 144, 148, 0, BLUE), ("1.25 m", 222, 225, 0, BLUE), ("70 cm", 420, 450, 0, BLUE),
        ("33 cm", 902, 928, 0, BLUE),
        ("CB", 26.965, 27.405, 1, ORANGE), ("MURS", 151.82, 154.6, 1, ORANGE),
        ("NOAA\nWeather", 162.4, 162.55, 2, GREEN), ("FRS /\nGMRS", 462.55, 467.725, 1, ORANGE),
        ("LoRa ISM\n(Meshtastic)", 902, 928, 2, RED),
    ]
    rows = {0: 2.0, 1: 1.0, 2: 0.0}
    for label, lo, hi, row, c in items:
        y = rows[row]
        # widen very narrow allocations so they are visible on a log axis
        if hi / lo < 1.04:
            mid = np.sqrt(lo * hi)
            lo, hi = mid / 1.02, mid * 1.02
        ax.add_patch(Rectangle((lo, y - 0.3), hi - lo, 0.6, color=c, alpha=0.85))
        if row == 0:
            stagger = {"15 m": 0.38, "1.25 m": 0.38, "40 m": 0.0}
            ty = y + 0.36 + stagger.get(label, 0.0)
        else:
            ty = y - 0.42
        va = "bottom" if row == 0 else "top"
        ax.text(np.sqrt(lo * hi), ty, label, ha="center", va=va, fontsize=9.5, color=INK)
    ax.set_xscale("log")
    ax.set_xlim(2.5, 1500)
    ax.set_ylim(-1.2, 3.5)
    ax.set_yticks([2, 1, 0])
    ax.set_yticklabels(["Amateur\n(license)", "License-free /\nGMRS", "Receive or\nISM"], fontsize=10)
    ax.set_xticks([3, 10, 30, 100, 300, 1000])
    ax.set_xticklabels(["3", "10", "30", "100", "300", "1000"])
    ax.set_xlabel("Frequency (MHz, log scale)")
    ax.axvspan(2.5, 30, color=LIGHT, alpha=0.5, zorder=0)
    ax.axvspan(30, 300, color="#f1f5f9", alpha=0.6, zorder=0)
    ax.text(8.5, 3.3, "HF: skips off the ionosphere", ha="center", fontsize=9, color=GRAY)
    ax.text(95, 3.3, "VHF: line of sight", ha="center", fontsize=9, color=GRAY)
    ax.text(650, 3.3, "UHF", ha="center", fontsize=9, color=GRAY)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    save(fig, "fig_spectrum.svg")


# 2. HF privileges by license class -----------------------------------------
def fig_hf_privileges():
    # segments in MHz: (lo, hi, kind) kind: 'cw' = CW/data, 'ph' = phone+CW, 'cwonly' = CW only
    bands = {
        "80 m": (3.5, 4.0, {
            "Extra": [(3.5, 3.6, "cw"), (3.6, 4.0, "ph")],
            "General": [(3.525, 3.6, "cw"), (3.8, 4.0, "ph")],
            "Technician": [(3.525, 3.6, "cwonly")]}),
        "40 m": (7.0, 7.3, {
            "Extra": [(7.0, 7.125, "cw"), (7.125, 7.3, "ph")],
            "General": [(7.025, 7.125, "cw"), (7.175, 7.3, "ph")],
            "Technician": [(7.025, 7.125, "cwonly")]}),
        "20 m": (14.0, 14.35, {
            "Extra": [(14.0, 14.15, "cw"), (14.15, 14.35, "ph")],
            "General": [(14.025, 14.15, "cw"), (14.225, 14.35, "ph")],
            "Technician": []}),
        "15 m": (21.0, 21.45, {
            "Extra": [(21.0, 21.2, "cw"), (21.2, 21.45, "ph")],
            "General": [(21.025, 21.2, "cw"), (21.275, 21.45, "ph")],
            "Technician": [(21.025, 21.2, "cwonly")]}),
        "10 m": (28.0, 29.7, {
            "Extra": [(28.0, 28.3, "cw"), (28.3, 29.7, "ph")],
            "General": [(28.0, 28.3, "cw"), (28.3, 29.7, "ph")],
            "Technician": [(28.0, 28.3, "cw"), (28.3, 28.5, "ph")]}),
    }
    colors = {"cw": BLUE, "ph": GREEN, "cwonly": "#93c5fd"}
    classes = ["Extra", "General", "Technician"]
    fig, axes = plt.subplots(len(bands), 1, figsize=(7.0, 5.6))
    for ax, (name, (blo, bhi, segs)) in zip(axes, bands.items()):
        for i, cls in enumerate(classes):
            y = 2 - i
            ax.add_patch(Rectangle((blo, y - 0.35), bhi - blo, 0.7, color="#f1f5f9"))
            for lo, hi, kind in segs[cls]:
                ax.add_patch(Rectangle((lo, y - 0.35), hi - lo, 0.7, color=colors[kind]))
        ax.set_xlim(blo, bhi)
        ax.set_ylim(-0.6, 2.6)
        ax.set_yticks([2, 1, 0])
        ax.set_yticklabels(["Extra", "General", "Tech"], fontsize=9)
        ax.tick_params(axis="y", length=0)
        ax.spines["left"].set_visible(False)
        ax.set_title(name, loc="left", fontsize=10, pad=2, color=INK)
        ticks = np.linspace(blo, bhi, 5)
        ax.set_xticks(ticks)
        ax.set_xticklabels([f"{t:.3f}".rstrip("0").rstrip(".") for t in ticks], fontsize=8.5)
    axes[-1].set_xlabel("Frequency (MHz)")
    handles = [Rectangle((0, 0), 1, 1, color=colors[k]) for k in ("cw", "ph", "cwonly")]
    fig.legend(handles, ["CW and data", "Phone (voice) and CW", "CW only (Technician, 200 W PEP)"],
               loc="lower center", ncol=3, fontsize=9, bbox_to_anchor=(0.5, -0.04))
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(fig, "fig_hf_privileges.svg")


# 3. Line of sight and why repeaters sit on hills -------------------------------
def fig_line_of_sight():
    fig, ax = plt.subplots(figsize=(7.0, 3.4))
    x = np.linspace(0, 100, 400)
    ground = 6 * np.exp(-((x - 50) / 9) ** 2) + 0.4 * np.sin(x / 4)
    ax.fill_between(x, -1, ground, color="#d9f99d", alpha=0.7)
    ax.plot(x, ground, color=GREEN, lw=1.5)
    # people with handhelds
    for px, lab in ((8, "Handheld A"), (92, "Handheld B")):
        gy = 0.4 * np.sin(px / 4)
        ax.plot([px, px], [gy, gy + 1.2], color=INK, lw=2)
        ax.text(px, gy - 0.9, lab, ha="center", fontsize=9.5)
    # repeater tower on hill
    top = 6 + 0.4 * np.sin(50 / 4)
    ax.plot([50, 50], [top, top + 2.2], color=INK, lw=2.5)
    ax.text(50, top + 2.6, "Repeater on the hill", ha="center", fontsize=10)
    # blocked direct path
    ax.plot([8, 92], [1.6, 1.6], color=RED, lw=1.6, ls="--")
    ax.text(50, -0.9, "direct simplex path blocked by the hill", color=RED, fontsize=9.5, ha="center")
    ax.plot([45.5, 54.5], [0.9, 2.3], color=RED, lw=2.5)
    ax.plot([45.5, 54.5], [2.3, 0.9], color=RED, lw=2.5)
    # paths via repeater
    arrow(ax, (8.5, 1.8), (49, top + 2.0), color=BLUE)
    arrow(ax, (51, top + 2.0), (91.5, 1.8), color=BLUE)
    ax.text(22, 5.5, "input\n(146.34 MHz)", color=BLUE, fontsize=9.5, ha="center")
    ax.text(78, 5.5, "output\n(146.94 MHz)", color=BLUE, fontsize=9.5, ha="center")
    ax.set_xlim(0, 100)
    ax.set_ylim(-1.5, 10.5)
    ax.axis("off")
    save(fig, "fig_line_of_sight.svg")


# 4. HF skywave and the skip zone --------------------------------------------
def fig_skywave():
    fig, ax = plt.subplots(figsize=(7.0, 3.6))
    R = 30.0
    th = np.linspace(np.pi / 2 - 0.55, np.pi / 2 + 0.55, 300)
    ax.fill_between(R * np.cos(th), R * np.sin(th) - R - 3, R * np.sin(th) - R, color="#d9f99d")
    ax.plot(R * np.cos(th), R * np.sin(th) - R, color=GREEN, lw=1.5)
    Ri = R + 6.0
    ax.fill_between(Ri * np.cos(th), Ri * np.sin(th) - R, (Ri + 1.4) * np.sin(th) - R,
                    color="#c7d2fe", alpha=0.9)
    ax.text(0, Ri - R + 1.9, "ionosphere (F layer, a few hundred km up)", ha="center", fontsize=9.5,
            color=INK)

    def gpt(a):
        return R * np.cos(np.pi / 2 - a), R * np.sin(np.pi / 2 - a) - R

    def ipt(a):
        return Ri * np.cos(np.pi / 2 - a), Ri * np.sin(np.pi / 2 - a) - R

    tx = gpt(-0.45)
    ax.plot(*tx, "o", color=INK)
    ax.text(tx[0], tx[1] - 1.3, "you", ha="center", fontsize=10)
    # one hop
    hop1 = ipt(-0.23)
    land = gpt(0.0)
    ax.plot([tx[0], hop1[0], land[0]], [tx[1], hop1[1], land[1]], color=BLUE, lw=2)
    hop2 = ipt(0.23)
    land2 = gpt(0.45)
    ax.plot([land[0], hop2[0], land2[0]], [land[1], hop2[1], land2[1]], color=BLUE, lw=2, ls="--")
    ax.text(land[0], land[1] - 1.3, "first landing", ha="center", fontsize=9.5)
    ax.text(land2[0] - 0.5, land2[1] - 1.3, "second hop", ha="center", fontsize=9.5)
    # ground wave
    gw = [gpt(a) for a in np.linspace(-0.45, -0.36, 20)]
    ax.plot([p[0] for p in gw], [p[1] + 0.25 for p in gw], color=GREEN, lw=3)
    ax.text(gpt(-0.33)[0] + 0.3, gpt(-0.33)[1] + 0.9, "ground wave", fontsize=9.5, color=GREEN)
    sk = gpt(-0.18)
    ax.text(sk[0], sk[1] - 1.3, "skip zone\n(nothing heard)", ha="center", fontsize=9.5, color=RED, va="top")
    ax.set_aspect("equal")
    ax.set_xlim(-17, 17)
    ax.set_ylim(-7.5, 9.5)
    ax.axis("off")
    save(fig, "fig_skywave.svg")


# 5. Two simple antennas ------------------------------------------------------
def fig_antennas():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.0, 3.4), gridspec_kw={"width_ratios": [1, 1.5]})
    # quarter-wave vertical over ground plane
    a1.plot([0, 0], [0, 4], color=BLUE, lw=4)
    for ang in (-28, 28):
        a1.plot([0, 3.2 * np.sign(ang)], [0, -1.6], color=INK, lw=2.5)
    a1.plot([0, 0], [0, -2.2], color=GRAY, lw=2)
    a1.text(0.3, -2.3, "coax to radio", fontsize=9.5, color=GRAY)
    a1.annotate("", xy=(-0.9, 4), xytext=(-0.9, 0), arrowprops=dict(arrowstyle="<->", color=INK))
    a1.text(-1.1, 2, "quarter\nwave\n(about 19 in\non 2 m)", ha="right", va="center", fontsize=9.5)
    a1.text(2.0, -0.5, "radials\n(ground\nplane)", fontsize=9.5, ha="left")
    a1.set_xlim(-4.6, 4.2)
    a1.set_ylim(-3, 5)
    a1.axis("off")
    a1.set_title("Quarter-wave vertical", fontsize=10.5)
    # half-wave dipole
    a2.plot([-4, -0.15], [2, 2], color=BLUE, lw=4)
    a2.plot([0.15, 4], [2, 2], color=BLUE, lw=4)
    a2.plot([0, 0], [2, -1.5], color=GRAY, lw=2)
    a2.plot(0, 2, "s", color=INK, ms=7)
    a2.text(0.2, -1.4, "coax feed at the center", fontsize=9.5, color=GRAY)
    a2.annotate("", xy=(-4, 3.0), xytext=(4, 3.0), arrowprops=dict(arrowstyle="<->", color=INK))
    a2.text(0, 3.3, "half wave total (about 66 ft on 40 m)", ha="center", fontsize=9.5)
    a2.annotate("", xy=(-4, 1.1), xytext=(-0.15, 1.1), arrowprops=dict(arrowstyle="<->", color=GRAY))
    a2.text(-2.1, 0.6, "quarter wave", ha="center", fontsize=9, color=GRAY)
    a2.plot([-4.6, -4.0], [2, 2], color=INK, lw=1)
    a2.plot([4.0, 4.6], [2, 2], color=INK, lw=1)
    a2.text(-4.7, 2, "insulator\nand rope", ha="right", va="center", fontsize=9)
    a2.set_xlim(-7, 5)
    a2.set_ylim(-2, 4.2)
    a2.axis("off")
    a2.set_title("Half-wave dipole", fontsize=10.5)
    save(fig, "fig_antennas.svg")


# 6. Coax loss: where the watts go ---------------------------------------------
def fig_coax_loss():
    # approximate matched loss per 100 ft near 146 MHz (typical manufacturer figures, rounded)
    cables = [("RG-58", 6.0), ("RG-8X", 4.5), ("LMR-240", 3.0), ("LMR-400", 1.5)]
    fig, ax = plt.subplots(figsize=(6.5, 3.2))
    names = [c[0] for c in cables]
    loss = np.array([c[1] for c in cables])
    watts = 50 * 10 ** (-loss / 10)
    bars = ax.barh(names, watts, color=[RED, ORANGE, BLUE, GREEN])
    ax.axvline(50, color=GRAY, ls="--", lw=1)
    ax.text(49.5, -0.45, "50 W from the radio", ha="right", fontsize=9.5, color=GRAY)
    for b, w, l in zip(bars, watts, loss):
        ax.text(w + 0.8, b.get_y() + b.get_height() / 2, f"{w:.0f} W  ({l:g} dB lost)", va="center",
                fontsize=9.5)
    ax.set_xlim(0, 62)
    ax.set_ylim(-0.6, 4.0)
    ax.invert_yaxis()
    ax.set_xlabel("Watts reaching the antenna through 100 ft of coax at 146 MHz (approximate)")
    save(fig, "fig_coax_loss.svg")


# 7. Repeater split and tone ------------------------------------------------------
def fig_repeater_split():
    fig, ax = plt.subplots(figsize=(7.0, 2.8))
    ax.set_xlim(146.1, 147.15)
    ax.set_ylim(0, 3)
    for f, lab, c in ((146.34, "Your radio transmits\n146.340 MHz\n+ 100.0 Hz tone", BLUE),
                      (146.94, "Repeater transmits\n146.940 MHz", GREEN)):
        ax.plot([f, f], [0, 1.6], color=c, lw=4)
        ax.text(f, 1.75, lab, ha="center", va="bottom", fontsize=9.5, color=INK)
    ax.annotate("", xy=(146.94, 0.6), xytext=(146.34, 0.6),
                arrowprops=dict(arrowstyle="<->", color=INK, lw=1.4))
    ax.text(146.64, 0.75, "offset: 600 kHz (− shift)", ha="center", fontsize=9.5)
    ax.spines["left"].set_visible(False)
    ax.set_yticks([])
    ax.set_xlabel("Frequency (MHz). The repeater is listed as \"146.940 − 100.0\"")
    save(fig, "fig_repeater_split.svg")


# 8. Power budget for a storm day -----------------------------------------------
def fig_power_budget():
    # mobile 50 W rig at 13.8 V: assumed current draws for illustration (check your manual)
    fig, ax = plt.subplots(figsize=(6.8, 3.2))
    hours = np.array([0, 24])
    labels = ["Listening\n(1.0 A x 21 h)", "Transmitting\n(10 A x 3 h)", "Phone and lights\n(USB, ~0.5 A x 24 h)"]
    ah = [1.0 * 21, 10 * 3, 0.5 * 24]
    left = 0
    cols = [BLUE, RED, GRAY]
    for l, a, c in zip(labels, ah, cols):
        ax.barh(0, a, left=left, color=c, height=0.5)
        ax.text(left + a / 2, 0.42 + (0.45 if l.startswith("Phone") else 0), l, ha="center", va="bottom", fontsize=9)
        ax.text(left + a / 2, 0, f"{a:.0f} Ah", ha="center", va="center", fontsize=10, color="white")
        left += a
    ax.axvline(100 * 0.8, color=GREEN, lw=2)
    ax.text(100 * 0.8 + 1, -0.35, "usable from a 100 Ah LiFePO4\n(about 80 Ah, leaving margin)", ha="left",
            va="top", fontsize=9, color=GREEN)
    ax.set_xlim(0, 100)
    ax.set_ylim(-1.1, 1.6)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Amp-hours used in 24 hours (total about 63 Ah)")
    save(fig, "fig_power_budget.svg")


# 9. An ICS-213 General Message, sketched ------------------------------------------
def fig_ics213():
    fig, ax = plt.subplots(figsize=(6.6, 4.6))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    ax.add_patch(Rectangle((1, 1), 98, 98, fill=False, color=INK, lw=1.5))
    ax.text(50, 94, "GENERAL MESSAGE (ICS 213)", ha="center", fontsize=12, weight="bold")
    rows = [
        (86, "1. Incident Name (optional):", "Hollis County Storm, Dec 2026"),
        (79, "2. To (name and position):", "Mass Care Lead, Hollis County EOC"),
        (72, "3. From (name and position):", "Pat Rivera, Block Captain, Elm St"),
        (65, "4. Subject:", "Oxygen user needs power"),
        (58, "5. Date:", "12/14/2026          6. Time:  1415"),
    ]
    for y, lab, val in rows:
        ax.text(3, y, lab, fontsize=9.5, weight="bold")
        ax.text(42, y, val, fontsize=9.5, color=BLUE)
        ax.plot([2, 98], [y - 2.5, y - 2.5], color=LIGHT, lw=1)
    ax.text(3, 51, "7. Message:", fontsize=9.5, weight="bold")
    msg = ("Resident at 40 Elm St uses home oxygen concentrator. Backup\n"
           "tanks last about 6 more hours. Requests transport to a shelter\n"
           "with power. Resident can walk with help. One adult caregiver.")
    ax.text(5, 46, msg, fontsize=9.5, color=BLUE, va="top", family="monospace")
    ax.plot([2, 98], [27, 27], color=LIGHT, lw=1)
    ax.text(3, 22, "8. Approved by:", fontsize=9.5, weight="bold")
    ax.text(42, 22, "Pat Rivera, Block Captain", fontsize=9.5, color=BLUE)
    ax.plot([2, 98], [18, 18], color=INK, lw=1)
    ax.text(3, 13, "9. Reply:", fontsize=9.5, weight="bold")
    ax.text(3, 5, "10. Replied by (name, position):", fontsize=9.5, weight="bold")
    save(fig, "fig_ics213.svg")


if __name__ == "__main__":
    fig_spectrum()
    fig_hf_privileges()
    fig_line_of_sight()
    fig_skywave()
    fig_antennas()
    fig_coax_loss()
    fig_repeater_split()
    fig_power_budget()
    fig_ics213()

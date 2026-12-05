#!/usr/bin/env python3
"""Figures for the weight 17 introductory text. Deterministic: run from this
folder with `python3 make_figures.py`. Every number drawn comes from the paper
(class counts per weight, 8258 and 8260, 458 files) except the floating point
leftover in figure 3, which is computed here."""
import cmath
import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, GREEN, RED, GREY, INK = "#1F4E79", "#2E7D32", "#B23A3A", "#8A8F98", "#222222"
LIGHT_BLUE, LIGHT_RED, LIGHT_GREY = "#E3EDF6", "#F6E4E4", "#EEEFF1"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13,
                     "axes.edgecolor": INK, "text.color": INK})


def save(fig, name):
    fig.savefig(os.path.join(HERE, name), dpi=200, bbox_inches="tight",
                metadata={"Software": None})
    plt.close(fig)


def arrow(ax, p, q, color=BLUE, lw=3.2, rad=0.0, z=3):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=18,
                                 lw=lw, color=color, shrinkA=0, shrinkB=0,
                                 connectionstyle=f"arc3,rad={rad}", zorder=z))


def chain(ax, angles, start=(0.0, 0.0), color=BLUE, rad=0.0):
    x, y = start
    pts = [(x, y)]
    for k, a in enumerate(angles):
        nx, ny = x + math.cos(math.radians(a)), y + math.sin(math.radians(a))
        r = rad if not isinstance(rad, (list, tuple)) else rad[k]
        arrow(ax, (x, y), (nx, ny), color=color, rad=r)
        x, y = nx, ny
        pts.append((x, y))
    return pts


def clean(ax, lim=1.75):
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.axis("off")


def dot(ax, p, color=GREEN, s=170):
    ax.scatter([p[0]], [p[1]], s=s, color=color, zorder=5)


# Figure 1: three small cancellations
def fig1():
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.9))
    # pair
    ax = axs[0]
    ax.add_patch(Circle((0, 0), 1, fill=False, ls="--", color=GREY, lw=1.5))
    arrow(ax, (0, 0), (0, 1))
    arrow(ax, (0, 0), (0, -1))
    dot(ax, (0, 0))
    ax.set_title("2 arrows\nopposite", fontsize=14)
    clean(ax)
    # triangle
    ax = axs[1]
    p = chain(ax, [90, 210, 330], start=(0.5, -0.43))
    dot(ax, p[0])
    ax.set_title("3 arrows\na triangle", fontsize=14)
    clean(ax)
    # pentagon
    ax = axs[2]
    p = chain(ax, [90 + 72 * k for k in range(5)], start=(0.6, -0.8))
    dot(ax, p[0])
    ax.set_title("5 arrows\na pentagon", fontsize=14)
    clean(ax)
    fig.tight_layout()
    save(fig, "fig1_small.png")


# Figure 2: minimal or not
def fig2():
    fig, axs = plt.subplots(1, 3, figsize=(10, 4.4))
    ax = axs[0]
    p = chain(ax, [90, 210, 330], start=(0.5, -0.43))
    dot(ax, p[0])
    ax.set_title("Minimal\nno shortcut", fontsize=14, color=GREEN)
    clean(ax)
    ax = axs[1]
    p = chain(ax, [90, 210, 330], start=(0.3, -0.3))
    # opposite pair glued on: out and back along one line
    s = p[-1]
    a = math.radians(20)
    q = (s[0] + math.cos(a), s[1] + math.sin(a))
    arrow(ax, s, q, color=RED, rad=-0.3)
    arrow(ax, q, s, color=RED, rad=-0.3)
    dot(ax, s)
    ax.annotate("already\nzero here", xy=s, xytext=(-1.6, -1.25), fontsize=12,
                ha="center", arrowprops=dict(arrowstyle="-", color=GREY, lw=1.2))
    ax.set_title("Not minimal\ntriangle plus a pair", fontsize=14, color=RED)
    clean(ax)
    ax = axs[2]
    p = chain(ax, [0, 90, 180, 270], start=(-0.5, -0.5))
    dot(ax, p[0])
    ax.annotate("right and left\narrows cancel\non their own", xy=(0.0, -0.5), xytext=(0.0, -1.5),
                fontsize=12, ha="center", va="top",
                arrowprops=dict(arrowstyle="-", color=GREY, lw=1.2))
    ax.set_title("Not minimal\ntwo pairs", fontsize=14, color=RED)
    clean(ax)
    ax.set_ylim(-2.2, 1.4)
    fig.tight_layout()
    save(fig, "fig2_minimal.png")


# Figure 3: why floating point cannot prove it
def fig3():
    tri = sum(cmath.exp(2j * math.pi * k / 3) for k in range(3))
    leftover = abs(tri)
    fig, ax = plt.subplots(figsize=(8, 5.2))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 11)

    def box(x, y, w, h, fc, ec):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.25",
                                    fc=fc, ec=ec, lw=2))

    box(0.2, 5.9, 9.6, 5.0, LIGHT_RED, RED)
    ax.text(0.6, 10.5, "Floating point (rounded numbers)", fontsize=15, weight="bold", color=RED, va="top")
    ax.text(0.6, 9.4, "Adding the three triangle arrows, a computer gets", fontsize=13, va="top")
    ax.text(0.6, 8.6, f"{leftover:.1e}", fontsize=26, family="DejaVu Sans Mono", color=RED, va="top")
    ax.text(4.2, 8.0, "not exactly 0", fontsize=13, va="top")
    ax.text(0.6, 7.0, "So it must decide that a tiny leftover \"counts as zero\".\n"
            "It cannot tell a true zero from a tiny nonzero number.", fontsize=12.5, va="top")
    box(0.2, 0.3, 9.6, 5.0, LIGHT_BLUE, BLUE)
    ax.text(0.6, 4.9, "Exact arithmetic (a proof assistant)", fontsize=15, weight="bold", color=BLUE, va="top")
    ax.text(0.6, 3.9, "0", fontsize=30, family="DejaVu Sans Mono", color=BLUE, va="top")
    ax.text(1.5, 3.3, "exactly", fontsize=13, va="top")
    ax.text(0.6, 2.2, "The total is zero or it is not. There is no rounding\n"
            "and no tolerance to choose.", fontsize=12.5, va="top")
    fig.tight_layout()
    save(fig, "fig3_float_vs_exact.png")


# Figure 4: counts per weight (class counts from the paper)
COUNTS = {2: 1, 3: 1, 4: 0, 5: 1, 6: 1, 7: 3, 8: 3, 9: 4, 10: 6, 11: 18, 12: 69,
          13: 220, 14: 518, 15: 1126, 16: 2886, 17: 8260}


def fig4():
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ws = list(COUNTS)
    cols = [BLUE if w < 17 else RED for w in ws]
    ax.bar(ws, [COUNTS[w] for w in ws], color=cols, width=0.7)
    for w in ws:
        ax.text(w, COUNTS[w] + 120, f"{COUNTS[w]:,}".replace(",", " "), ha="center", fontsize=9.5)
    ax.set_xticks(ws)
    ax.set_xlabel("weight (number of arrows)")
    ax.set_ylabel("minimal sums, up to rotation")
    ax.set_ylim(0, 9400)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.text(2.2, 8300, "Each new weight is a bigger job.\nWeight 17 is the one proved here.",
            fontsize=12, va="top")
    fig.tight_layout()
    save(fig, "fig4_counts.png")


# Figure 5: 8258 against 8260
def fig5():
    fig, ax = plt.subplots(figsize=(8, 2.9))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 6)
    ax.axis("off")
    ax.barh(3.4, 98.5, left=0, height=1.3, color=BLUE)
    ax.barh(3.4, 1.5, left=98.5, height=1.3, color=RED)
    ax.text(49, 3.4, "8258 sums from the 51 types of Christie, Dykema and Klep", ha="center", va="center",
            color="white", fontsize=12.5)
    ax.annotate("2 more,\nfound by the\nexact search", xy=(99.2, 4.1), xytext=(89, 5.7),
                ha="center", va="top", fontsize=11.5, color=RED,
                arrowprops=dict(arrowstyle="-", color=RED, lw=1.5))
    ax.text(0, 1.9, "8260 minimal sums of weight 17 in all (the proved count)", fontsize=13, weight="bold")
    ax.text(0, 0.8, "The red sliver is drawn larger than its true share.", fontsize=11, color=GREY)
    fig.tight_layout()
    save(fig, "fig5_8258_8260.png")


# Figure 6: the proof pipeline
def fig6():
    fig, ax = plt.subplots(figsize=(7, 8))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14.4)
    steps = [
        ("1  Reductions", "Six known facts, proved again in Lean.\nThey say which clock faces can matter\nand how a sum splits into smaller ones.", LIGHT_BLUE, BLUE),
        ("2  A verified search program", "The search, written in Lean, with a proof that\nit finds only minimal sums and finds all of them,\nweight by weight, from 2 up to 17.", LIGHT_BLUE, BLUE),
        ("3  The kernel checks the run", "The search is run on the real data in small pieces.\nThe kernel checks the list it gives:\n458 Lean files.", LIGHT_BLUE, BLUE),
    ]
    y = 14.0
    for i, (t, d, fc, ec) in enumerate(steps):
        ax.add_patch(FancyBboxPatch((0.4, y - 3.0), 9.2, 3.0, boxstyle="round,pad=0.02,rounding_size=0.3",
                                    fc=fc, ec=ec, lw=2))
        ax.text(0.9, y - 0.35, t, fontsize=15, weight="bold", color=ec, va="top")
        ax.text(0.9, y - 1.3, d, fontsize=12.5, va="top", linespacing=1.4)
        if i < 2:
            arrow(ax, (5, y - 3.0), (5, y - 4.2), color=GREY, lw=3)
        y -= 4.2
    ax.add_patch(FancyBboxPatch((0.4, 0.0), 9.2, 1.6, boxstyle="round,pad=0.02,rounding_size=0.3",
                                fc=GREEN, ec=GREEN, lw=2))
    ax.text(5, 0.8, "Exactly 8260 minimal sums of weight 17,\nand none missing", color="white",
            fontsize=14, weight="bold", ha="center", va="center", linespacing=1.4)
    arrow(ax, (5, 2.6), (5, 1.6), color=GREY, lw=3)
    fig.tight_layout()
    save(fig, "fig6_pipeline.png")


# Figure 7: checked, trusted, not covered
def fig7():
    fig, ax = plt.subplots(figsize=(7.4, 8.2))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.5, 16)
    bands = [
        ("The kernel checks", GREEN, "#E3F1E4",
         ["the six reductions", "that the search is correct",
          "that the lists are sound and complete,\nweights 2 to 17",
          "that the 8260 sums are all different"]),
        ("You trust", BLUE, LIGHT_BLUE,
         ["the Lean kernel", "the versions of Lean and Mathlib",
          "the short definitions and the statement"]),
        ("Not covered", RED, LIGHT_RED,
         ["weights 18 and above", "the number of types (53),\ncomputed outside Lean",
          "sums related by a deeper symmetry are counted apart"]),
    ]
    heights = [6.0, 4.4, 5.0]
    y = 15.8
    for (title, ec, fc, items), h in zip(bands, heights):
        ax.add_patch(FancyBboxPatch((0.2, y - h), 9.6, h, boxstyle="round,pad=0.02,rounding_size=0.3",
                                    fc=fc, ec=ec, lw=2))
        ax.text(0.7, y - 0.35, title, fontsize=15, weight="bold", color=ec, va="top")
        yy = y - 1.5
        for it in items:
            ax.text(0.9, yy, "•  " + it.replace("\n", "\n    "), fontsize=12.5, va="top", linespacing=1.35)
            yy -= 0.95 * (1 + it.count("\n")) if "\n" not in it else 1.55
        y -= h + 0.3
    fig.tight_layout()
    save(fig, "fig7_checked_trusted.png")


if __name__ == "__main__":
    for f in (fig1, fig2, fig3, fig4, fig5, fig6, fig7):
        f()

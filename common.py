# -*- coding: utf-8 -*-
"""Shared drawing vocabulary for Figs. 1, 4 and 6.
All coordinates are in millimetres, origin at the top-left corner (y grows downward).
Everything is drawn with matplotlib patches/paths -> true vector output."""
import os
import itertools
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import (Circle, FancyBboxPatch, Rectangle, RegularPolygon,
                                FancyArrowPatch, Polygon, PathPatch)
from matplotlib.path import Path
from PIL import Image

plt.rcParams.update({
    "font.family": ["Arial", "DejaVu Sans"],   # DejaVu only as glyph fallback (sub/superscripts)
    "pdf.fonttype": 42, "ps.fonttype": 42, "svg.fonttype": "none",
    "font.size": 7, "hatch.linewidth": 0.5, "svg.hashsalt": "pfas-fig",
    "lines.solid_capstyle": "round", "lines.solid_joinstyle": "round",
})

MM = 1 / 25.4
WIDTH = 127.0          # 5 in

# ---- Okabe-Ito palette -----------------------------------------------------
BLUE, ORANGE, SKY, VERM = "#0072B2", "#E69F00", "#56B4E9", "#D55E00"
PURPLE, YELLOW, GREEN = "#CC79A7", "#F0E442", "#009E73"
GREY, LGREY, DARK, TXT = "#8C8C8C", "#E3E3E3", "#3A3A3A", "#1A1A1A"
PANEL = "#F4F4F4"
LW_THIN, LW, LW_THICK = 0.6, 0.8, 1.0      # pt


def new_fig(h):
    fig = plt.figure(figsize=(WIDTH * MM, h * MM))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, WIDTH)
    ax.set_ylim(h, 0)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def T(ax, x, y, s, size=7, weight="normal", ha="center", va="center", color=TXT,
      style="normal", z=20, **kw):
    return ax.text(x, y, s, fontsize=size, fontweight=weight, ha=ha, va=va, color=color,
                   fontstyle=style, zorder=z, **kw)


def text_width_mm(ax, s, size=7, weight="normal", style="normal", family=None):
    fig = ax.figure
    kw = {"fontfamily": family} if family else {}
    t = ax.text(0, 0, s, fontsize=size, fontweight=weight, fontstyle=style, **kw)
    w = t.get_window_extent(fig.canvas.get_renderer()).width / fig.dpi * 25.4
    t.remove()
    return w


def inline(ax, x, y, parts, ha="center", va="center"):
    """parts: list of (string, dict(size=, weight=, color=, style=)). Draws them on one line."""
    widths = [text_width_mm(ax, s, kw.get("size", 7), kw.get("weight", "normal"),
                            kw.get("style", "normal"), kw.get("family")) for s, kw in parts]
    tot = sum(widths)
    x0 = x - tot / 2 if ha == "center" else (x - tot if ha == "right" else x)
    for (s, kw), w in zip(parts, widths):
        kw = dict(kw)
        if "family" in kw:
            kw["fontfamily"] = kw.pop("family")
        T(ax, x0, y, s, ha="left", va=va, **kw)
        x0 += w
    return tot


def line(ax, xs, ys, color=DARK, lw=LW, ls="-", z=5, **kw):
    return ax.plot(xs, ys, color=color, lw=lw, ls=ls, zorder=z, **kw)[0]


def arrow(ax, p0, p1, color=DARK, lw=LW, ms=5.0, ls="-", z=8, style="-|>", rad=0.0):
    a = FancyArrowPatch(p0, p1, arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
                        linestyle=ls, shrinkA=0, shrinkB=0, zorder=z,
                        connectionstyle=f"arc3,rad={rad}", joinstyle="miter",
                        capstyle="butt")
    ax.add_patch(a)
    return a


def wavy_arrow(ax, p0, p1, color=DARK, lw=LW, waves=3.5, amp=0.7, z=8):
    p0, p1 = np.array(p0, float), np.array(p1, float)
    d = p1 - p0
    L = np.hypot(*d)
    u = d / L
    n = np.array([-u[1], u[0]])
    head = 1.6
    t = np.linspace(0, L - head, 200)
    wav = amp * np.sin(2 * np.pi * waves * t / (L - head))
    pts = p0 + np.outer(t, u) + np.outer(wav, n)
    line(ax, pts[:, 0], pts[:, 1], color=color, lw=lw, z=z)
    arrow(ax, tuple(pts[-1]), tuple(p1), color=color, lw=lw, z=z)


def rbox(ax, x, y, w, h, fc="white", ec=GREY, lw=LW_THIN, r=1.0, ls="-", z=2, **kw):
    b = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}", fc=fc,
                       ec=ec, lw=lw, ls=ls, zorder=z, **kw)
    ax.add_patch(b)
    return b


# ---- icon vocabulary ---------------------------------------------------------
def _dir(ang):
    a = np.deg2rad(ang)          # angle measured counter-clockwise on screen
    d = np.array([np.cos(a), -np.sin(a)])
    return d, np.array([-d[1], d[0]])


def pfas(ax, x, y, ang=0, n=6, L=1.1, r=0.9, z=6, tail=BLUE, head=ORANGE):
    """PFAS anion: filled anionic headgroup (with minus bar) + zig-zag fluorocarbon tail.
    (x, y) = head centre, ang = direction of the tail."""
    d, p = _dir(ang)
    ax.add_patch(Circle((x, y), r, fc=head, ec="#8A5A00", lw=0.5, zorder=z + 1))
    ax.plot([x - 0.45 * r, x + 0.45 * r], [y, y], color="white", lw=0.75, zorder=z + 2,
            solid_capstyle="butt")
    base = np.array([x, y]) + d * r
    adv, h = 0.86 * L, 0.36 * L
    pts = [base]
    for k in range(1, n + 1):
        pts.append(base + d * adv * k + p * h * (1 if k % 2 else -1))
    pts = np.array(pts)
    ax.plot(pts[:, 0], pts[:, 1], color=tail, lw=0.9, zorder=z)
    return pts[-1]


def eaq(ax, x, y, r=1.35, label=True, z=9, size=6):
    ax.add_patch(Circle((x, y), r, fc=PURPLE, ec="#7A3D63", lw=0.5, zorder=z))
    if label:
        T(ax, x, y + 0.05, "e⁻", size=size, z=z + 1)


def fluoride(ax, x, y, r=1.35, z=9, size=6):
    ax.add_patch(Circle((x, y), r, fc=SKY, ec="#1F6F99", lw=0.5, zorder=z))
    T(ax, x, y + 0.05, "F⁻", size=size, z=z + 1)


def sink(ax, x, y, r=1.5, z=9):
    ax.add_patch(RegularPolygon((x, y), 6, radius=r, orientation=0, fc="#BDBDBD", ec=VERM,
                                lw=0.8, zorder=z))


def plus(ax, x, y, s=0.55, color=DARK, lw=0.6, z=12):
    ax.plot([x - s, x + s], [y, y], color=color, lw=lw, zorder=z, solid_capstyle="butt")
    ax.plot([x, x], [y - s, y + s], color=color, lw=lw, zorder=z, solid_capstyle="butt")


def surfactant_head(ax, x, y, r=1.2, z=7):
    ax.add_patch(Circle((x, y), r, fc="#DADADA", ec="#5A5A5A", lw=0.5, zorder=z))
    plus(ax, x, y, s=0.5 * r, z=z + 1)


def surfactant(ax, x, y, ang, L=5.0, r=1.2, z=6):
    d, _ = _dir(ang)
    a = np.array([x, y]) + d * r
    b = np.array([x, y]) + d * (r + L)
    ax.plot([a[0], b[0]], [a[1], b[1]], color=GREY, lw=0.6, zorder=z)
    surfactant_head(ax, x, y, r=r, z=z + 1)


def polyindole(ax, x, y, ang=0, n=3, s=0.95, r=0.42, z=7):
    d, p = _dir(ang)
    pts = np.array([np.array([x, y]) + d * s * (k - (n - 1) / 2) + p * 0.25 * (1 if k % 2 else -1)
                    for k in range(n)])
    ax.plot(pts[:, 0], pts[:, 1], color="#222222", lw=0.9, zorder=z)
    for q in pts:
        ax.add_patch(Circle(q, r, fc="#222222", ec="none", zorder=z + 1))


def cross(ax, x, y, s=1.2, color=VERM, lw=1.0, z=15):
    ax.plot([x - s, x + s], [y - s, y + s], color=color, lw=lw, zorder=z, solid_capstyle="butt")
    ax.plot([x - s, x + s], [y + s, y - s], color=color, lw=lw, zorder=z, solid_capstyle="butt")


def icon_key(ax, y, x0, x1, items_rows, title="Key", size=6.5):
    """items_rows: list of rows; each row is a list of (drawfunc(ax,x,y)->width_mm, label)."""
    rbox(ax, x0, y, x1 - x0, 4.6 * len(items_rows) + 1.4, fc="white", ec=GREY, lw=LW_THIN, r=0.8)
    for i, row in enumerate(items_rows):
        yy = y + 3.0 + 4.6 * i
        xx = x0 + 2.0
        if i == 0:
            T(ax, xx, yy, title, size=7, weight="bold", ha="left")
        xx += 8.0
        for draw, lab in row:
            w = draw(ax, xx, yy)
            T(ax, xx + w + 1.0, yy, lab, size=size, ha="left")
            xx += w + 1.0 + text_width_mm(ax, lab, size) + 3.6


# ---- export / QA -------------------------------------------------------------
def check_text(fig, ax, tol=0.15):
    r = fig.canvas.get_renderer()
    items = []
    W, H = fig.bbox.width, fig.bbox.height
    px = fig.dpi / 25.4
    bad = 0
    for t in ax.texts:
        if not t.get_text().strip():
            continue
        bb = t.get_window_extent(r)
        if bb.x0 < 0 or bb.y0 < 0 or bb.x1 > W or bb.y1 > H:
            print("  OUT OF FIGURE:", repr(t.get_text())); bad += 1
        items.append((t.get_text(), bb.expanded(1, 1).padded(-tol * px)))
    for (s1, b1), (s2, b2) in itertools.combinations(items, 2):
        if b1.overlaps(b2):
            print("  TEXT OVERLAP:", repr(s1), "<->", repr(s2)); bad += 1
    sizes = sorted({t.get_fontsize() for t in ax.texts})
    print("  font sizes used (pt):", sizes, "| problems:", bad)
    return min(sizes)


def save(fig, outdir, base):
    os.makedirs(outdir, exist_ok=True)
    fig.savefig(os.path.join(outdir, base + ".pdf"), facecolor="white",
                metadata={"Creator": "matplotlib (programmatic vector drawing)"})
    fig.savefig(os.path.join(outdir, base + ".svg"), facecolor="white")
    png = os.path.join(outdir, base + ".png")
    fig.savefig(png, dpi=600, facecolor="white")
    im = Image.open(png).convert("RGB")
    im.save(png, dpi=(600, 600))
    im.save(os.path.join(outdir, base + ".tif"), dpi=(600, 600), compression="tiff_lzw")
    print("  saved", base, im.size, "px")

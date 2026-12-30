# -*- coding: utf-8 -*-
"""Figure 6. Measurements of confinement and fluorine fate. Coordinates in mm, y downward."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
H = 157.0
fig, ax = new_fig(H)
M = 2.0
SUB = 6.5


def band(y0, y1, letter, title):
    rbox(ax, M, y0, WIDTH - 2 * M, y1 - y0, fc=PANEL, ec="none", r=1.5, z=0)
    T(ax, M + 2.6, y0 + 4.0, letter, size=9, weight="bold", ha="left")
    T(ax, M + 7.6, y0 + 4.0, title, size=8, weight="bold", ha="left")


def host(ax, x, y, w, h=1.8):
    rbox(ax, x, y, w, h, fc="#D9D9D9", ec="#6E6E6E", lw=LW_THIN, r=0.3, z=3)

# =========================================================== A
band(1.5, 52.0, "a", "Localization vs supply")
cx0, cy0, cw, ch = 23.0, 17.0, 25.0, 15.0
T(ax, cx0 + cw, 10.6, "e\u207b(aq) generation", size=7, weight="bold")
T(ax, cx0 + cw / 2, 14.4, "low", size=SUB)
T(ax, cx0 + 1.5 * cw, 14.4, "high", size=SUB)
T(ax, 10.2, cy0 + ch, "Adsorption", size=7, weight="bold", rotation=90)
T(ax, 18.0, cy0 + ch / 2, "low", size=SUB)
T(ax, 18.0, cy0 + 1.5 * ch, "high", size=SUB)
for r_ in range(2):          # r_=0 low adsorption, 1 high adsorption
    for c_ in range(2):      # c_=0 low generation, 1 high generation
        x, y = cx0 + c_ * cw, cy0 + r_ * ch
        ax.add_patch(Rectangle((x, y), cw, ch, fc="white", ec=GREY, lw=LW_THIN, zorder=2))
        host(ax, x + 1.6, y + ch - 3.0, cw - 3.2)
        surf = y + ch - 3.0 - 0.85
        if r_ == 1:
            for xx in (x + 5.5, x + 12.5, x + 19.5):
                pfas(ax, xx, surf, 90, n=4, L=1.0, r=0.85)
        else:
            pfas(ax, x + 19.5, surf, 90, n=4, L=1.0, r=0.85)
            pfas(ax, x + 3.0, y + 3.6, 0, n=5, L=1.0, r=0.85)
            pfas(ax, x + 4.5, y + 8.0, 0, n=5, L=1.0, r=0.85)
        if c_ == 0:
            eaq(ax, x + 14.5, y + 3.4, r=1.3)
        else:
            for ex, ey in ((x + 12.4, y + 3.0), (x + 16.8, y + 5.0), (x + 21.8, y + 2.8)):
                eaq(ax, ex, ey, r=1.3)
# notes
nx = 78.0
nw = WIDTH - M - 2.0 - nx
rbox(ax, nx, 11.0, nw, 16.2, fc="white", ec=GREY, lw=LW_THIN, r=1.0)
T(ax, nx + 2.0, 14.2, "Matched solution control", size=7, weight="bold", ha="left")
T(ax, nx + 2.0, 17.8, "same precursor, irradiation and", size=SUB, ha="left")
T(ax, nx + 2.0, 20.6, "PFAS dose, without the host", size=SUB, ha="left")
T(ax, nx + 2.0, 24.0, "\u2192 compare F\u207b release", size=SUB, ha="left", color="#555555")
rbox(ax, nx, 30.0, nw, 18.0, fc="white", ec=GREY, lw=LW_THIN, r=1.0)
T(ax, nx + 2.0, 33.2, "Measure dissolved + retained", size=7, weight="bold", ha="left")
T(ax, nx + 2.0, 36.2, "parent", size=7, weight="bold", ha="left")
T(ax, nx + 2.0, 39.8, "liquid phase + solid extract:", size=SUB, ha="left")
T(ax, nx + 2.0, 42.6, "recruitment vs redistribution", size=SUB, ha="left")
T(ax, nx + 2.0, 46.0, "→ avoids inflated transformation", size=SUB, ha="left", color="#555555")

# =========================================================== B
band(54.0, 101.5, "b", "Initial electron reaction vs subsequent cleavage")
YA = 86.0                       # axis
s1x0, s1x1, s1l0, s1l1 = 10.0, 40.0, -9.0, -5.0
s2x0, s2x1, s2l0, s2l1 = 46.0, 119.0, 1.0, 5.0
def X1(lt): return s1x0 + (lt - s1l0) / (s1l1 - s1l0) * (s1x1 - s1x0)
def X2(lt): return s2x0 + (lt - s2l0) / (s2l1 - s2l0) * (s2x1 - s2x0)
line(ax, [s1x0, s1x1 + 1.2], [YA, YA], color=DARK, lw=LW)
arrow(ax, (s2x0 - 1.2, YA), (s2x1 + 1.5, YA), color=DARK, lw=LW, ms=4.5)
for xb in (s1x1 + 1.8, s2x0 - 1.8):
    line(ax, [xb - 0.7, xb + 0.7], [YA + 1.3, YA - 1.3], color=DARK, lw=LW)
for lt in range(-9, -4):
    line(ax, [X1(lt)] * 2, [YA, YA + 1.0], color=DARK, lw=LW_THIN)
for lt in range(1, 6):
    line(ax, [X2(lt)] * 2, [YA, YA + 1.0], color=DARK, lw=LW_THIN)
T(ax, s2x1 + 1.5, YA + 4.6, "log t", size=SUB, ha="right", style="italic")
# region labels  ns-us | min | h
T(ax, (s1x0 + s1x1) / 2, YA + 3.6, "ns\u2013\u00b5s", size=7, weight="bold")
for a, b, lab in ((np.log10(60), np.log10(3600), "min"), (np.log10(3600), np.log10(86400), "h")):
    xa, xb = X2(a) + 0.4, X2(b) - 0.4
    line(ax, [xa, xa, xb, xb], [YA + 1.9, YA + 2.6, YA + 2.6, YA + 1.9], color=GREY, lw=LW_THIN)
    T(ax, (xa + xb) / 2, YA + 4.6, lab, size=7, weight="bold")
# curves
yb_, yt_ = YA - 3.0, 66.5
def Y(v): return yb_ - v * (yb_ - yt_)
lt1 = np.linspace(s1l0, s1l1, 200)
line(ax, X1(lt1), Y(0.95 / (1 + np.exp((lt1 + 7.0) / 0.32))), color=PURPLE, lw=LW_THICK + 0.2)
eaq(ax, X1(-8.6), Y(0.95) - 3.2, r=1.3)
T(ax, X1(-8.6) + 2.2, Y(0.95) - 3.2, "transient e\u207b(aq) decay", size=SUB, ha="left")
lt2 = np.linspace(s2l0, s2l1, 300)
par = 0.95 / (1 + np.exp((lt2 - 2.5) / 0.28))
inter = 0.5 * np.exp(-((lt2 - 3.35) / 0.5) ** 2)
flu = 0.72 / (1 + np.exp(-(lt2 - 3.95) / 0.3))
line(ax, X2(lt2), Y(par), color=ORANGE, lw=LW_THICK + 0.2)
line(ax, X2(lt2), Y(inter), color=BLUE, lw=LW_THICK + 0.2, ls=(0, (3, 1.4)))
line(ax, X2(lt2), Y(flu), color=SKY, lw=LW_THICK + 0.2)
T(ax, X2(1.05), Y(0.95) - 2.6, "parent decay", size=SUB, ha="left")
T(ax, X2(3.35), Y(0.5) - 2.4, "intermediates", size=SUB)
fluoride(ax, X2(4.2) - 1.2, Y(0.72) - 3.4, r=1.5)
T(ax, X2(4.2) + 1.0, Y(0.72) - 3.4, "F\u207b release", size=SUB, ha="left")
# same-conditions note
yn = 96.6
arrow(ax, (40.0, yn), (s1x0, yn), color=GREY, lw=LW_THIN, ms=4)
arrow(ax, (88.0, yn), (s2x1, yn), color=GREY, lw=LW_THIN, ms=4)
T(ax, 64.0, yn, "same formulation, same conditions", size=7, weight="bold")

# =========================================================== C
band(103.5, 147.0, "c", "Fluorine fate")
inline(ax, WIDTH / 2, 112.4, [("F\u2080", dict(size=7.5, weight="bold")),
                              (" = F\u207b + OF(liquid) + F(solid) + F(volatile) + unassigned", dict(size=7.5))])
bx0, by0, bh = 8.0, 116.6, 7.6
segs = [(27, SKY, None, ["F\u207b (liquid)"]),
        (31, ORANGE, None, ["organic F (liquid):", "targets, suspects,", "TOF/TROF"]),
        (19, "#B5B5B5", None, ["retained solid", "(extract)"]),
        (14, YELLOW, None, ["volatile", "(gas phase)"]),
        (20, "white", "////", ["unassigned", "(F\u2080 \u2212 measured)"])]
x = bx0
for w, col, hatch, labs in segs:
    ax.add_patch(Rectangle((x, by0), w, bh, fc=col, ec=DARK, lw=LW_THIN, zorder=3,
                           hatch=hatch))
    cxm = x + w / 2
    line(ax, [cxm, cxm], [by0 + bh, by0 + bh + 1.4], color=DARK, lw=LW_THIN)
    for k, lab in enumerate(labs):
        T(ax, cxm, by0 + bh + 3.6 + 2.8 * k, lab, size=SUB,
          weight="bold" if k == 0 else "normal")
    x += w
T(ax, bx0 - 1.0, by0 + bh / 2, "F\u2080", size=7, weight="bold", ha="right")
T(ax, WIDTH / 2, 140.4, "Segment widths are illustrative only and do not represent measured values.",
  size=SUB, style="italic", color="#555555")
T(ax, WIDTH / 2, 143.4, "F\u2080, initial fluorine inventory; OF, organic fluorine; TOF, total organic fluorine; "
  "TROF, total reducible organofluorine.", size=6, color="#555555")

# =========================================================== key
def k_pfas(ax, x, y): pfas(ax, x + 0.9, y, 0, n=5, L=1.0, r=0.85); return 6.6
def k_eaq(ax, x, y): eaq(ax, x + 1.3, y, r=1.3); return 2.6
def k_f(ax, x, y): fluoride(ax, x + 1.5, y, r=1.5); return 3.0
def k_host(ax, x, y): host(ax, x, y - 0.8, 5.0, h=1.6); return 5.0
icon_key(ax, 149.0, M, WIDTH - M, [
    [(k_pfas, "PFAS anion"), (k_eaq, "e\u207b(aq)"), (k_f, "fluoride"),
     (k_host, "host / sorbent")],
])

print("Figure 6:")
check_text(fig, ax)
save(fig, OUT, "Figure_6")

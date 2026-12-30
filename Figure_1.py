# -*- coding: utf-8 -*-
"""Figure 1. Chemical functions of productive confinement. Coordinates in mm, y downward."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
H = 163.0
fig, ax = new_fig(H)

M, G = 2.0, 2.0
CW = (WIDTH - 2 * M - 2 * G) / 3
X0 = [M + i * (CW + G) for i in range(3)]
C = [x + CW / 2 for x in X0]
SUB = 6.5     # small-label size

# ---------------------------------------------------------------- top banner
rbox(ax, M, 1.5, WIDTH - 2 * M, 6.6, fc=DARK, ec="none", r=1.2)
inline(ax, WIDTH / 2, 4.85, [("Capture alone \u2260 defluorination", dict(size=8, weight="bold", color="white")),
                             ("   (uptake \u2260 cleavage)", dict(size=8, color="white"))])

# ---------------------------------------------------------------- column frames + headers
PT, PB = 10.0, 118.0
heads = [("Accessible", "localization"), ("Productive", "exposure"), ("Sustained", "C\u2013F cleavage")]
contrast = ["Retention \u2260 access", "Signal \u2260 exposure", "Attachment \u2260 completion"]
for i in range(3):
    rbox(ax, X0[i], PT, CW, PB - PT, fc=PANEL, ec="none", r=1.5, z=0)
    ax.add_patch(Circle((X0[i] + 4.6, 15.9), 2.6, fc=DARK, ec="none", zorder=3))
    T(ax, X0[i] + 4.6, 16.0, str(i + 1), size=9, weight="bold", color="white")
    T(ax, X0[i] + 9.0, 14.1, heads[i][0], size=9, weight="bold", ha="left")
    T(ax, X0[i] + 9.0, 17.9, heads[i][1], size=9, weight="bold", ha="left")
    line(ax, [X0[i] + 2, X0[i] + CW - 2], [21.6, 21.6], color=GREY, lw=LW_THIN)
    line(ax, [X0[i] + 2, X0[i] + CW - 2], [110.4, 110.4], color=GREY, lw=LW_THIN)
    T(ax, C[i], 114.2, contrast[i], size=8, weight="bold")

# ================================================================ column 1
c = C[0]
# --- cationic micelle: + heads outside, tails into hydrophobic core, PFAS co-assembled
mc = np.array([c, 35.6])
Rh, rh = 10.6, 1.2
ax.add_patch(Circle(mc, Rh - 0.2, fc="#FBF3DC", ec="none", zorder=1))
ang_all = np.arange(0, 360, 18.0)
pf_ang = [36, 144, 234, 324]
for a in ang_all:
    d = np.array([np.cos(np.deg2rad(a)), -np.sin(np.deg2rad(a))])
    if any(abs(a - p) < 1 for p in pf_ang):
        continue
    hp = mc + Rh * d
    surfactant(ax, hp[0], hp[1], a + 180, L=Rh - rh - 2.6, r=rh)
for a in pf_ang:
    d = np.array([np.cos(np.deg2rad(a)), -np.sin(np.deg2rad(a))])
    hp = mc + Rh * d
    pfas(ax, hp[0], hp[1], a + 180, n=7, L=1.12, r=0.95)
# e-(aq) reaching a co-assembled PFAS
eaq(ax, c + 15.6, 24.4, r=1.25)
arrow(ax, (c + 14.3, 25.3), (c + 9.6, 28.6), color=PURPLE, lw=LW)
T(ax, c, 49.4, "Cationic micelle:", size=SUB, weight="bold")
T(ax, c, 52.0, "PFAS head at + surface, tail in core", size=SUB)

# --- layered host with interlayer polyindole
sx0, sx1 = X0[0] + 3.0, X0[0] + CW - 3.0
rbox(ax, sx0, 56.2, sx1 - sx0, 2.4, fc="#D9D9D9", ec="#6E6E6E", r=0.4, z=3)
rbox(ax, sx0, 68.2, sx1 - sx0, 2.4, fc="#D9D9D9", ec="#6E6E6E", r=0.4, z=3)
for k, xx in enumerate(np.linspace(sx0 + 3.2, sx1 - 3.2, 5)):
    if k % 2 == 0:
        pfas(ax, xx, 59.6, -90, n=4, L=1.0, r=0.85)
    else:
        pfas(ax, xx, 67.2, 90, n=4, L=1.0, r=0.85)
_pp = np.linspace(sx0 + 3.2, sx1 - 3.2, 5)
for xx in (_pp[:-1] + _pp[1:]) / 2:
    polyindole(ax, xx, 63.4, 0, n=3)
T(ax, c, 73.6, "Polyindole\u2013clay/LDH interlayer", size=SUB, weight="bold")

# --- contrast: carbon pore, tightly sorbed, no access
line(ax, [X0[0] + 2, X0[0] + CW - 2], [77.2, 77.2], color=GREY, lw=LW_THIN, ls=(0, (2, 1.5)))
bx0, bx1, by0, by1 = X0[0] + 7.0, X0[0] + CW - 7.0, 86.0, 101.5
px0, px1 = c - 1.9, c + 1.9
ax.add_patch(Polygon([(bx0, by0), (px0, by0), (px0, 99.0), (px1, 99.0), (px1, by0), (bx1, by0),
                      (bx1, by1), (bx0, by1)], closed=True, fc="#5C5C5C", ec="#3A3A3A",
                     lw=LW_THIN, zorder=3))
pfas(ax, c, 97.6, 90, n=6, L=1.05, r=0.9)
eaq(ax, c - 13.0, 80.0, r=1.25)
arrow(ax, (c - 11.7, 80.8), (c - 3.6, 84.6), color=PURPLE, lw=LW)
cross(ax, c - 2.4, 85.0, s=1.0)
T(ax, (bx0 + px0) / 2, 91.6, "tightly", size=SUB, color="white")
T(ax, (bx0 + px0) / 2, 94.2, "sorbed", size=SUB, color="white")
T(ax, c, 104.6, "Carbon pore: retained,", size=SUB, weight="bold")
T(ax, c, 107.2, "not reached by e\u207b(aq)", size=SUB)

# ================================================================ column 2
c = C[1]
rbox(ax, c - 7.5, 29.0, 22.0, 5.6, fc="white", ec=DARK, lw=LW_THIN, r=1.0, z=4)
T(ax, c + 3.5, 31.8, "sulfite / indole", size=7)
T(ax, c + 3.5, 26.6, "precursor", size=SUB, color="#555555")
wavy_arrow(ax, (c - 17.5, 25.0), (c - 8.0, 30.4), color=BLUE, lw=LW, waves=3, amp=0.6)
inline(ax, c - 15.4, 31.6, [("h\u03bd", dict(size=8, color=BLUE, style="italic", family="Times New Roman")),
                           (" (UV)", dict(size=7, color=BLUE))])
arrow(ax, (c + 3.5, 34.8), (c + 3.5, 39.6), color=DARK)
eaq(ax, c + 3.5, 41.6, r=1.7, size=6.5)
T(ax, c + 6.0, 41.7, "e\u207b(aq)", size=7, ha="left")
# branches
arrow(ax, (c + 2.0, 43.3), (c - 7.6, 52.0), color=PURPLE, lw=LW)
arrow(ax, (c + 5.0, 43.3), (c + 11.6, 52.0), color=PURPLE, lw=LW)
pfas(ax, c - 9.0, 54.2, -90, n=6, L=1.05, r=0.95)
T(ax, c - 9.0, 64.0, "PFAS", size=SUB)
T(ax, c - 9.0, 67.4, "productive", size=7, weight="bold", color=BLUE)
sink(ax, c + 12.4, 55.2, r=2.3)
T(ax, c + 12.4, 60.4, "NO\u2083\u207b, O\u2082, DOM", size=SUB)
T(ax, c + 12.4, 67.4, "scavenged", size=7, weight="bold", color=VERM)
# transient signal sketch: decay reflects both routes
rbox(ax, X0[1] + 2.5, 73.0, CW - 5.0, 34.6, fc="white", ec=GREY, lw=LW_THIN, r=1.0, z=2)
T(ax, c, 76.6, "Transient e\u207b(aq) signal", size=7, weight="bold")
gx0, gx1, gy0, gy1 = X0[1] + 6.0, X0[1] + CW - 6.0, 80.0, 96.0
line(ax, [gx0, gx0, gx1], [gy0, gy1, gy1], color=GREY, lw=LW_THIN)
tt = np.linspace(0, 1, 120)
line(ax, gx0 + 0.4 + tt * (gx1 - gx0 - 0.4), gy1 - (gy1 - gy0 - 1.5) * np.exp(-4.2 * tt) - 0.2,
     color=PURPLE, lw=LW_THICK)
T(ax, c, 100.4, "decay = reaction with PFAS", size=SUB)
T(ax, c, 103.2, "+ scavenging by sinks", size=SUB)

# ================================================================ column 3
c = C[2]
xl = X0[2] + 4.5          # icon head x
ylev = [28.0, 49.0, 74.0]
pfas(ax, xl, ylev[0], 0, n=7, L=1.12, r=0.95)
T(ax, xl + 9.4, ylev[0] - 1.6, "C\u2087F\u2081\u2085COO\u207b (PFOA)", size=7, ha="left")
T(ax, xl + 9.4, ylev[0] + 1.6, "parent", size=SUB, ha="left", color="#555555")
pfas(ax, xl, ylev[1], 0, n=5, L=1.12, r=0.95)
T(ax, xl + 7.6, ylev[1] - 1.6, "shorter / partially", size=SUB, ha="left")
T(ax, xl + 7.6, ylev[1] + 1.2, "defluorinated products", size=SUB, ha="left")
# generic short-tail residual products (identity not specified)
pfas(ax, c - 7.6, ylev[2] - 0.8, 0, n=3, L=1.12, r=0.95)
pfas(ax, c + 2.4, ylev[2] - 0.8, 0, n=2, L=1.12, r=0.95)
rbox(ax, X0[2] + 1.8, ylev[2] - 4.6, CW - 3.6, 12.4, fc="none", ec=DARK, lw=LW, r=1.0,
     ls=(0, (3, 1.6)), z=4)
T(ax, c, ylev[2] + 4.6, "persistent fluorinated products", size=SUB, weight="bold")

def step(y0, y1, mid_text=None, ls="-"):
    ax_ = xl
    arrow(ax, (ax_, y0), (ax_, y1), color=DARK, ls=ls)
    ym = (y0 + y1) / 2
    eaq(ax, ax_ - 0.0 + 3.6, ym - 2.4, r=1.05, label=False)
    T(ax, ax_ + 5.6, ym - 2.4, "e\u207b(aq)", size=SUB, ha="left")
    # fluoride released at this step
    arrow(ax, (ax_ + 0.4, ym + 1.6), (ax_ + 15.9, ym + 1.6), color="#1F6F99", lw=LW_THIN, ms=4)
    fluoride(ax, ax_ + 17.8, ym + 1.6, r=1.65)
    if mid_text:
        T(ax, ax_ + 21.0, ym + 1.6, mid_text, size=SUB, ha="left")

step(31.0, 45.6)
step(52.0, 69.0, ls=(0, (2.5, 1.5)))
T(ax, xl + 1.6, 66.0, "(several steps)", size=SUB, ha="left", color="#555555")
# residual products may need another route
arrow(ax, (c, ylev[2] + 8.0), (c, 88.6), color=GREY, lw=LW, ls=(0, (2.5, 1.5)))
T(ax, c, 92.6, "further cleavage needs", size=SUB)
T(ax, c, 95.4, "another route", size=SUB)
T(ax, c, 98.2, "(e.g., subsequent oxidation)", size=SUB, color="#555555")
T(ax, c, 105.8, "Identity is system-dependent", size=SUB, style="italic", color="#555555")

# ================================================================ bracket + readouts
yb = 120.0
line(ax, [C[0], C[2]], [yb, yb], color=DARK, lw=LW_THIN)
for cc in C:
    line(ax, [cc, cc], [PB + 0.3, yb], color=DARK, lw=LW_THIN)
line(ax, [WIDTH / 2, WIDTH / 2], [yb, 122.6], color=DARK, lw=LW_THIN)

RT = 122.6
rbox(ax, M, RT, WIDTH - 2 * M, 24.6, fc=PANEL, ec="none", r=1.5, z=0)
T(ax, M + 2.5, RT + 3.3, "Readouts", size=9, weight="bold", ha="left")
T(ax, M + 19.5, RT + 3.4, "(followed together over time)", size=SUB, ha="left", color="#555555")
bw, bh = CW - 3.0, 17.2
for i, lab in enumerate(["Parent decay", "Fluoride release", "Residual organofluorine"]):
    bx, by = X0[i] + 1.5, RT + 6.2
    rbox(ax, bx, by, bw, bh, fc="white", ec=GREY, lw=LW_THIN, r=0.8, z=2)
    # small icon + label
    if i == 0:
        pfas(ax, bx + 2.4, by + 2.9, 0, n=3, L=0.95, r=0.8); lx = bx + 6.6
    elif i == 1:
        fluoride(ax, bx + 2.8, by + 2.9, r=1.5); lx = bx + 5.6
    else:
        pfas(ax, bx + 2.4, by + 2.9, 0, n=2, L=0.95, r=0.8); lx = bx + 5.6
    T(ax, lx, by + 3.0, lab, size=7, ha="left")
    gx0, gx1, gy0, gy1 = bx + 3.0, bx + bw - 3.0, by + 6.0, by + bh - 1.8
    t = np.linspace(0, 1, 120)
    xs = gx0 + t * (gx1 - gx0)
    hh = gy1 - gy0
    line(ax, [gx0, gx1], [gy1, gy1], color=LGREY, lw=LW_THIN, z=3)
    if i == 0:
        v = 0.92 * np.exp(-4.0 * t) + 0.03
        col = ORANGE
    elif i == 1:
        v = 0.6 * (1 - np.exp(-3.0 * t))
        col = SKY
        line(ax, [gx0, gx1 - 4.5], [gy1 - 0.92 * hh] * 2, color=GREY, lw=LW_THIN, ls=(0, (2, 1.4)))
        T(ax, gx1 - 3.8, gy1 - 0.92 * hh, "F\u2080", size=6, ha="left", color="#555555")
    else:
        v = 0.92 - 0.6 * (1 - np.exp(-3.0 * t))
        col = BLUE
    line(ax, xs, gy1 - v * hh, color=col, lw=LW_THICK + 0.2, z=4)

# ================================================================ icon key
KY = 150.8
def k_pfas(ax, x, y): pfas(ax, x + 0.9, y, 0, n=5, L=1.0, r=0.85); return 6.6
def k_eaq(ax, x, y): eaq(ax, x + 1.3, y, r=1.3); return 2.6
def k_f(ax, x, y): fluoride(ax, x + 1.5, y, r=1.5); return 3.0
def k_sink(ax, x, y): sink(ax, x + 1.4, y, r=1.4); return 2.8
def k_surf(ax, x, y): surfactant(ax, x + 1.1, y, 0, L=4.0, r=1.1); return 6.4
def k_pi(ax, x, y): polyindole(ax, x + 1.4, y, 0, n=3); return 2.9
icon_key(ax, KY, M, WIDTH - M, [
    [(k_pfas, "PFAS anion (\u2013COO\u207b/\u2013SO\u2083\u207b head, fluorocarbon tail)"),
     (k_eaq, "hydrated electron, e\u207b(aq)"), (k_f, "fluoride")],
    [(k_sink, "competing sink (NO\u2083\u207b, O\u2082, DOM)"), (k_surf, "cationic surfactant"),
     (k_pi, "polyindole (e\u207b precursor)")],
])

print("Figure 1:")
smallest = check_text(fig, ax)
save(fig, OUT, "Figure_1")

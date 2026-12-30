# -*- coding: utf-8 -*-
"""Figure 4. Terms that set fluoride release in a host system. Coordinates in mm, y downward.
Panel b curves are analytic illustrations; they are not fitted to any data set."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

plt.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Arial",
                     "mathtext.it": "Arial:italic", "mathtext.bf": "Arial:bold"})

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
H = 124.0
fig, ax = new_fig(H)
M = 2.0
SUB = 6.3


def band(y0, y1, letter, title):
    rbox(ax, M, y0, WIDTH - 2 * M, y1 - y0, fc=PANEL, ec="none", r=1.5, z=0)
    T(ax, M + 2.6, y0 + 4.0, letter, size=9, weight="bold", ha="left")
    T(ax, M + 7.6, y0 + 4.0, title, size=8, weight="bold", ha="left")


# =================================================================== a
band(1.5, 80.0, "a", "Terms that set fluoride release in a host system")
X0, GAP = 4.5, 2.6
CW = (WIDTH - 2 * X0 - 2 * GAP) / 3
xs = [X0 + i * (CW + GAP) for i in range(3)]
cs = [x + CW / 2 for x in xs]
TOP, BOT = 9.5, 60.0
heads = ["Electron formation", "Electron fate", "Product conversion"]
for i in range(3):
    rbox(ax, xs[i], TOP, CW, BOT - TOP, fc="white", ec=GREY, lw=LW_THIN, r=1.0, z=1)
    ax.add_patch(Circle((xs[i] + 3.6, TOP + 3.6), 2.2, fc=DARK, ec="none", zorder=3))
    T(ax, xs[i] + 3.6, TOP + 3.7, str(i + 1), size=7.5, weight="bold", color="white")
    T(ax, xs[i] + 6.8, TOP + 3.6, heads[i], size=7.5, weight="bold", ha="left")

# --- column 1: light absorbed by the precursor versus attenuated
c = cs[0]
T(ax, c, TOP + 9.6, r"$r_\mathrm{f}=\Phi_\mathrm{P}\,I_\mathrm{abs,P}$", size=8)
T(ax, xs[0] + 3.0, TOP + 16.0, "hν", size=7.5, color=BLUE, ha="left", style="italic")
wavy_arrow(ax, (xs[0] + 6.5, TOP + 16.5), (c + 3.0, TOP + 27.2), color=BLUE, lw=LW, waves=3.0)
wavy_arrow(ax, (xs[0] + 6.5, TOP + 20.5), (xs[0] + 10.6, TOP + 31.4), color=BLUE, lw=LW, waves=2.0)
# attenuating material (host, DOM, turbidity)
ax.add_patch(Rectangle((xs[0] + 7.6, TOP + 31.6), 7.2, 6.0, fc="#D9D9D9", ec="#6E6E6E",
                       lw=LW_THIN, hatch="////", zorder=4))
T(ax, xs[0] + 11.2, TOP + 40.2, "attenuated", size=SUB, color="#555555")
# precursor box and electron
rbox(ax, c + 1.0, TOP + 27.4, 15.0, 5.4, fc="white", ec=DARK, lw=LW, r=0.8, z=4)
T(ax, c + 8.5, TOP + 30.1, "precursor", size=SUB)
arrow(ax, (c + 8.5, TOP + 32.8), (c + 8.5, TOP + 36.6), color=DARK, lw=LW_THIN)
eaq(ax, c + 8.5, TOP + 38.4, r=1.4)
T(ax, c, TOP + 44.6, "lower when host, DOM or", size=SUB)
T(ax, c, TOP + 47.4, "turbidity absorbs or scatters", size=SUB)

# --- column 2: competition between accessible PFAS and sinks
c = cs[1]
T(ax, c, TOP + 10.6,
  r"$f_\mathrm{PFAS}=\dfrac{k_\mathrm{PFAS}[\mathrm{PFAS}]_\mathrm{acc}}"
  r"{k_\mathrm{PFAS}[\mathrm{PFAS}]_\mathrm{acc}+\Sigma k_i[\mathrm{S}_i]}$", size=6.8)
eaq(ax, c, TOP + 21.6, r=1.4)
arrow(ax, (c - 1.4, TOP + 23.0), (c - 9.0, TOP + 29.6), color=PURPLE, lw=LW)
arrow(ax, (c + 1.4, TOP + 23.0), (c + 8.6, TOP + 29.8), color=PURPLE, lw=LW)
# accessible PFAS in a host domain (left)
rbox(ax, c - 16.6, TOP + 30.0, 13.2, 9.6, fc="#FFF4D6", ec="#C9A227", lw=LW_THIN, r=1.2, z=2)
pfas(ax, c - 14.4, TOP + 34.8, 0, n=6, L=1.0, r=0.85)
T(ax, c - 10.0, TOP + 42.4, "accessible", size=SUB, weight="bold", color=BLUE)
T(ax, c - 10.0, TOP + 45.2, "PFAS", size=SUB, weight="bold", color=BLUE)
T(ax, c - 10.0, TOP + 48.0, "(same domain)", size=SUB)
# competing sinks (right)
sink(ax, c + 10.0, TOP + 33.6, r=2.2)
T(ax, c + 10.0, TOP + 39.6, "sinks", size=SUB, weight="bold", color=VERM)
T(ax, c + 10.0, TOP + 42.4, "NO\u2083\u207b, O\u2082, H\u207a,", size=SUB)
T(ax, c + 10.0, TOP + 45.2, "DOM, excess", size=SUB)
T(ax, c + 10.0, TOP + 48.0, "host", size=SUB)

# --- column 3: products retained or released from the host
c = cs[2]
inline(ax, c, TOP + 9.6, [(r"$\eta_\mathrm{F}$", dict(size=8)), (" = F⁻ per electron used", dict(size=7))])
rbox(ax, xs[2] + 2.0, TOP + 15.0, CW - 4.0, 13.4, fc="#FFF4D6", ec="#C9A227", lw=LW_THIN, r=1.2, z=2)
T(ax, xs[2] + 3.4, TOP + 17.4, "host domain", size=5.8, ha="left", color="#8A6D00")
pfas(ax, xs[2] + 4.6, TOP + 22.4, 0, n=7, L=1.0, r=0.85)
arrow(ax, (xs[2] + 14.6, TOP + 22.4), (xs[2] + 19.6, TOP + 22.4), color=DARK, lw=LW_THIN)
pfas(ax, xs[2] + 21.2, TOP + 22.4, 0, n=4, L=1.0, r=0.85)
fluoride(ax, xs[2] + 32.0, TOP + 22.4, r=1.4)
arrow(ax, (xs[2] + 26.6, TOP + 22.4), (xs[2] + 30.4, TOP + 22.4), color=DARK, lw=LW_THIN)
# short product escaping to bulk
arrow(ax, (xs[2] + 23.0, TOP + 25.0), (xs[2] + 26.0, TOP + 32.6), color=GREY, lw=LW_THIN, ls="--")
pfas(ax, xs[2] + 27.6, TOP + 34.4, 0, n=2, L=1.0, r=0.85)
T(ax, xs[2] + 8.2, TOP + 33.4, "short product", size=SUB, ha="left")
T(ax, xs[2] + 8.2, TOP + 36.2, "leaves the host", size=SUB, ha="left")
T(ax, c, TOP + 42.8, "lower when products are", size=SUB)
T(ax, c, TOP + 45.6, "released or less reducible", size=SUB)

# --- result line and host morphology
rbox(ax, X0, 62.6, WIDTH - 2 * X0, 15.2, fc="white", ec=DARK, lw=LW, r=1.0, z=1)
inline(ax, WIDTH / 2, 67.0, [("Rate of F⁻ release  ≈  ", dict(size=8, weight="bold")),
                             (r"$r_\mathrm{f}\times f_\mathrm{PFAS}\times \eta_\mathrm{F}$", dict(size=8.5))])
T(ax, WIDTH / 2, 71.4, "Host morphology acts on all three terms: light scattering (1), local PFAS and sink",
  size=SUB)
T(ax, WIDTH / 2, 74.4, "concentrations (2) and retention of products (3)", size=SUB)

# =================================================================== b
y0 = 82.5
band(y0, H - 1.5, "b", "Opposing effects of host or precursor loading (conceptual)")
px0, px1, py0, py1 = 12.0, 70.0, y0 + 9.5, H - 8.0
line(ax, [px0, px0], [py0 - 1.0, py1], color=DARK, lw=LW)
arrow(ax, (px0, py1), (px1 + 2.0, py1), color=DARK, lw=LW)
T(ax, (px0 + px1) / 2, py1 + 3.4, "host or precursor loading", size=SUB)
T(ax, px0 - 3.6, (py0 + py1) / 2, "relative value", size=SUB, rotation=90)
L = np.linspace(0.0, 4.0, 300)
part = L / (L + 0.45)
avail = np.exp(-L / 1.6)
net = part * avail
net = net / net.max() * 0.82
def to_xy(Lv, v):
    return px0 + (px1 - px0) * Lv / 4.0, py1 - (py1 - py0 - 1.5) * v
x_, y_ = to_xy(L, part)
ax.plot(x_, y_, color=BLUE, lw=1.0, zorder=6)
x_, y_ = to_xy(L, avail)
ax.plot(x_, y_, color=VERM, lw=1.0, zorder=6)
x_, y_ = to_xy(L, net)
ax.plot(x_, y_, color=DARK, lw=1.4, zorder=7)
im = int(np.argmax(net))
xm, ym = to_xy(L[im], net[im])
line(ax, [xm, xm], [ym, py1], color=GREY, lw=LW_THIN, ls="--")
T(ax, xm, ym - 2.4, "optimum", size=SUB, weight="bold")
# legend (right)
lx = 77.0
for k, (col, lab1, lab2, lw_) in enumerate([
        (BLUE, "PFAS partitioning into", "the host domain", 1.0),
        (VERM, "electrons reaching PFAS (light,", "scavenging, PFAS per domain)", 1.0),
        (DARK, "net fluoride release", "(product of the two, rescaled)", 1.4)]):
    yy = y0 + 11.0 + 9.4 * k
    line(ax, [lx, lx + 5.0], [yy, yy], color=col, lw=lw_)
    T(ax, lx + 6.4, yy, lab1, size=SUB, ha="left")
    T(ax, lx + 6.4, yy + 2.9, lab2, size=SUB, ha="left")
T(ax, (lx + WIDTH - M) / 2 + 1.0, H - 6.2, "Curves are illustrative, not fitted to data.",
  size=5.8, style="italic", color="#555555")

minsize = check_text(fig, ax)
save(fig, OUT, "Figure_4")

"""Construct both diagrams in physical coordinates and test velocity cones."""

from itertools import combinations
import numpy as np
from scipy.optimize import linprog
import matplotlib.pyplot as plt
from matplotlib.patches import Circle


def build_chain(n):
    slope = 1 - 2 * np.arange(1, n) / n
    ux = 1 / np.hypot(1, slope)
    steps = np.stack((ux, slope * ux), axis=1)
    start = np.array([-1, 1]) * ux.sum() / 2
    return start + np.vstack(([0, 0], steps.cumsum(axis=0)))


def seven():
    # Build upwards from the center: two rows at 15 and 45 degrees.
    t = np.sqrt(3 / 2)
    e = np.array([1.0, 1.0]) / np.sqrt(2.0)
    dx = np.cos(np.pi / 12)
    left = np.array([-dx, dx])
    return np.array(
        [
            left,
            left + e * [-1, 1],
            [-e[0], t + e[1]],
            [0, t],
            [e[0], t + e[1]],
            -left * [1, -1],
            (dx + e[0], dx + e[1]),
        ]
    )


def matrix(p):
    rows = []
    edges = []
    for i, (x, y) in enumerate(p):
        assert y >= abs(x) - 1e-12
        if abs(y - abs(x)) < 1e-10:
            r = np.zeros_like(p)
            r[i] = [-np.sign(x), 1.0]
            rows.append(r.ravel() / np.sqrt(2))
    for i, j in combinations(range(len(p)), 2):
        v = p[i] - p[j]
        d = np.linalg.norm(v)
        assert d > 1 - 1e-11
        if d < 1 + 1e-10:
            r = np.zeros_like(p)
            r[i], r[j] = v, -v
            rows.append(r.ravel())
            edges.append((i, j))
    return np.array(rows), edges


def blocked(A):
    g = np.zeros(A.shape[1])
    g[1::2] = 1
    c = np.vstack([-A, g])
    b = np.zeros(len(c))
    # Maximize each signed coordinate under nonpositive work.
    for a in np.eye(len(g)):
        for sign in [-1, 1]:
            lp = linprog(sign * a, A_ub=c, b_ub=b, bounds=(-1, 1))
            assert lp.success
            if lp.fun < -0.5:
                return False
            assert abs(lp.fun) < 1e-8
    return True


def check(p, strict):
    A, edges = matrix(p)
    for j in range(len(p)):
        assert blocked(A[:, 2 * j : 2 * j + 2])
    assert blocked(A) == strict
    g = np.tile([0, 1], len(p))
    f = np.linalg.lstsq(A.T, g, rcond=None)[0]
    assert np.linalg.norm(A.T @ f - g) < 1e-10 and min(f) > 0
    print(
        "N, width, rank, minimum force, strict:",
        len(p),
        2 * min(p[:, 1]),
        np.linalg.matrix_rank(A),
        min(f),
        strict,
    )
    return edges


def draw(ax, p, edges, title):
    scale = max(abs(p[:, 0])) + 1
    limit = max(p[:, 1]) + 0.68
    cut = min(p[:, 1]) * 0.35
    for side in [-1, 1]:
        q = np.linspace(cut + 1 / np.sqrt(2), scale, 101) * side
        ax.plot(q, abs(q) - 1 / np.sqrt(2), c="#233751", lw=2)
        q = np.linspace(cut, scale, 101) * side
        ax.plot(q, abs(q), c="#769299", lw=0.95, ls="--")
    ax.text(
        0, cut - 0.15, "Open outlet", ha="center", va="top", fontsize=9, color="#607f89"
    )
    foot = set((0, 3, 5)) if len(p) == 7 else set(range(len(p)))
    for i, z in enumerate(p):
        ax.add_patch(
            Circle(
                z,
                0.5,
                facecolor="#d2ece4" if i in foot else "#e1e9f6",
                edgecolor="#607f89",
                lw=0.8,
            )
        )
    for i, j in edges:
        ax.plot(
            *p[[i, j]].T,
            lw=1.6,
            color="#006957" if i in foot and j in foot else "#8291b1",
        )
    for i, z in enumerate(p):
        ax.text(
            *z,
            str(i),
            ha="center",
            va="center",
            fontsize=8,
            color="white",
            bbox=dict(
                boxstyle="circle,pad=0.21",
                fc="#006957" if i in foot else "#30496a",
                ec="none",
            ),
        )
    ax.set(xlim=(-scale, scale), ylim=(cut - 0.62, limit), aspect="equal")
    ax.set_title(title, fontsize=10, color="#233751", weight="bold", pad=6)
    ax.axis("off")


if __name__ == "__main__":
    p, q = seven(), build_chain(9)
    a, b = check(p, True), check(q, False)
    check(build_chain(2), False)
    check(build_chain(25), False)
    fig, ax = plt.subplots(1, 2, figsize=(8.1, 3.7), layout="constrained")
    draw(ax[0], p, a, "Strict collective minimum")
    draw(ax[1], q, b, "Individual stability only")
    fig.savefig("arches.pdf", bbox_inches="tight")
    fig.savefig("arches.png", dpi=180, bbox_inches="tight")

"""Exact algebraic certificate for a right-angle hopper in rotated coordinates."""

from itertools import combinations
import sympy as s

root = s.sqrt(3)
h = s.Rational(1, 2)
t = root / 2
p = [
    (0, t + h),
    (0, t + h + 1),
    (t, t + 1),
    (t, t),
    (t + 1, t),
    (t + h, 0),
    (t + h + 1, 0),
]


def rows(points):
    n = len(points)
    mat = []
    labels = []
    gap = []
    for i, pt in enumerate(points):
        assert min(pt) >= 0
        for j, q in enumerate(pt):
            if q == 0:
                mat.append(s.eye(2 * n)[2 * i + j, :])
                labels.append(("wall", i, j))
    for i, j in combinations(range(n), 2):
        v = s.Matrix(points[i]) - s.Matrix(points[j])
        sq = s.expand(v.dot(v))
        if sq == 1:
            row = s.zeros(1, 2 * n)
            row[0, 2 * i : 2 * i + 2] = v.T
            row[0, 2 * j : 2 * j + 2] = -v.T
            mat.append(row)
            labels.append(("pair", i, j))
        else:
            assert sq > 1, (i, j, sq)
            gap.append(sq - 1)
    return s.Matrix.vstack(*mat), labels, gap


def certify(pts, forces=None):
    A, labels, gap = rows(pts)
    assert A.rank() == A.cols == A.rows
    g = s.ones(A.cols, 1)
    f = (A.T.inv() * g).applyfunc(s.simplify) if forces is None else s.Matrix(forces)
    assert min(f) > 0 and (A.T * f - g).applyfunc(s.expand) == s.zeros(A.cols, 1)
    return A, labels, gap, f


def main():
    A, labels, gap, f = certify(p)
    print("contacts", labels)
    print(
        "determinant",
        s.simplify(A.det()),
        "squared distance slack",
        min(gap),
        "minimum reaction",
        min(f),
    )
    print("reactions", list(f))
    print("width", s.simplify(s.sqrt(2) * min(sum(q) for q in p)))
    assert s.simplify(A.det()) == -s.Rational(9, 16)
    for cut in range(A.rows):
        B = A.copy()
        B.row_del(cut)
        v = B.nullspace()[0]
        assert s.simplify(sum(v)) != 0
    print("single-row deletions fail", A.rows)
    tests = [
        (p[:3] + [(t - h, t)] + p[4:], None),
        (p[:-1], None),
        (p, list(f)[:-1] + [0]),
        (p, list(f)[::-1]),
    ]
    for pts, reactions in tests:
        try:
            certify(pts, reactions)
        except AssertionError:
            continue
        else:
            raise RuntimeError("bad certificate passed")
    print("rejected altered inputs", len(tests))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    main()

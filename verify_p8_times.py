"""Certify positive readout weights for P8 at the half-integer times below.

Only Python standard-library integer and rational arithmetic enters the proof.
Decimal numbers printed at the end are for reading the result.
"""

from fractions import Fraction as F
from math import factorial, floor, ceil


TIMES = [F(i, 2) for i in (1, 2, 3, 4, 6, 8, 9, 11, 13, 14, 16, 17, 19, 22, 24, 27, 32)]
GRID = 10**18


def isolate_root():
    # The cubic is strictly increasing on [9/5, 2] and has opposite endpoint signs.
    left, right = F(9, 5), F(2)
    for _ in range(80):
        middle = (left + right) / 2
        if middle**3 - 3 * middle - 1 < 0:
            left = middle
        else:
            right = middle
    return left, right


def gap_rows():
    odd = {1: (0, 1, 0), 3: (1, 0, 0), 5: (-2, -1, 1), 7: (2, 0, -1)}
    modes = dict(odd)
    modes.update({9 - i: tuple(-c for c in v) for i, v in odd.items()})
    targets = {}
    for i in range(1, 9):
        for j in range(i + 1, 9):
            gap = tuple(a - b for a, b in zip(modes[i], modes[j]))
            target = F(-1, 8) if (i - j) % 2 == 0 else F(0)
            assert targets.setdefault(gap, target) == target
    assert len(targets) == 16
    return targets


def round_out(left, right):
    return F(floor(left * GRID), GRID), F(ceil(right * GRID), GRID)


def enclose_cos(gap, time, root):
    a, b, c = gap
    left, right = root
    middle = (left + right) / 2
    reduced = time * (a + b * middle + c * middle**2) / 128
    # |(a+bx+cx²)'| <= |b|+4|c| on the isolating interval.
    input_error = time * (abs(b) + 4 * abs(c)) * (right - left) / 256
    assert abs(reduced) <= 1
    value = sum((-1)**j * reduced**(2 * j) / factorial(2 * j) for j in range(11))
    error = input_error + F(1, factorial(22))
    lo, hi = round_out(value - error, value + error)
    for _ in range(7):
        low_square = 0 if lo <= 0 <= hi else min(lo**2, hi**2)
        lo, hi = round_out(2 * low_square - 1, 2 * max(lo**2, hi**2) - 1)
    return lo, hi


def invert(matrix):
    size = len(matrix)
    rows = [row + [F(i == j) for j in range(size)] for i, row in enumerate(matrix)]
    for col in range(size):
        pivot_row = next(i for i in range(col, size) if rows[i][col])
        rows[col], rows[pivot_row] = rows[pivot_row], rows[col]
        pivot = rows[col][col]
        rows[col] = [v / pivot for v in rows[col]]
        for i in range(size):
            if i != col and rows[i][col]:
                scale = rows[i][col]
                rows[i] = [v - scale * u for v, u in zip(rows[i], rows[col])]
    return [row[size:] for row in rows]


def main():
    targets = gap_rows()
    root = isolate_root()
    size = len(TIMES)
    center = [[F(1)] * size]
    infinity_error = F(0)
    for gap in targets:
        row = []
        row_error = F(0)
        for time in TIMES:
            lo, hi = enclose_cos(gap, time, root)
            value = F(round((lo + hi) * 10**12 / 2), 10**12)
            row.append(value)
            row_error += max(abs(lo - value), abs(hi - value))
        center.append(row)
        infinity_error = max(infinity_error, row_error)
    inv = invert(center)
    norm = max(sum(abs(v) for v in row) for row in inv)
    rhs = [F(1), *targets.values()]
    weights = [sum(a * b for a, b in zip(row, rhs)) for row in inv]
    relative_error = norm * infinity_error
    assert relative_error < 1
    weight_error = relative_error * max(map(abs, weights)) / (1 - relative_error)
    lower_weight = min(weights) - weight_error
    assert lower_weight > F(16, 1000)
    assert sum(weights) == 1
    print(f"distinct gaps={len(targets)}, largest time={TIMES[-1]}")
    print(f"||center inverse||_inf={float(norm):.8f}")
    print(f"guaranteed minimum weight > 0.016; certified error < {ceil(weight_error * 10**14)}e-14")
    for time, weight in zip(TIMES, weights):
        print(f"{str(time):>4}  {float(weight):.10f}")


if __name__ == "__main__":
    main()

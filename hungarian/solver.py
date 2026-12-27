"""The Kuhn-Munkres assignment algorithm, O(n^3) through dual potentials.

Each row is matched by growing an alternating tree from an unmatched row while the potentials keep every
reduced cost non-negative; when the tree reaches a free column the matching grows by one. Rectangular
matrices are handled by transposing when there are more rows than columns, and the result is a list of
(row, column) pairs, one per matched row or column, whichever is smaller.
"""
from __future__ import annotations

import itertools

INF = float("inf")


def _as_matrix(cost):
    rows = [list(map(float, row)) for row in cost]
    if not rows or not rows[0]:
        raise ValueError("cost matrix must not be empty")
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("all rows must have the same length")
    return rows


def hungarian(cost):
    """Return (total cost, sorted list of (row, column) pairs) for the cheapest assignment."""
    original = _as_matrix(cost)
    n, m = len(original), len(original[0])
    work = original
    transposed = n > m
    if transposed:
        work = [list(column) for column in zip(*original)]
        n, m = m, n
    u = [0.0] * (n + 1)
    v = [0.0] * (m + 1)
    match = [0] * (m + 1)
    way = [0] * (m + 1)
    for row in range(1, n + 1):
        match[0] = row
        column0 = 0
        minimum = [INF] * (m + 1)
        used = [False] * (m + 1)
        while True:
            used[column0] = True
            current_row = match[column0]
            delta = INF
            next_column = 0
            for column in range(1, m + 1):
                if used[column]:
                    continue
                reduced = work[current_row - 1][column - 1] - u[current_row] - v[column]
                if reduced < minimum[column]:
                    minimum[column] = reduced
                    way[column] = column0
                if minimum[column] < delta:
                    delta = minimum[column]
                    next_column = column
            if delta == INF:
                raise ValueError("no feasible assignment")
            for column in range(0, m + 1):
                if used[column]:
                    u[match[column]] += delta
                    v[column] -= delta
                else:
                    minimum[column] -= delta
            column0 = next_column
            if match[column0] == 0:
                break
        while True:
            previous = way[column0]
            match[column0] = match[previous]
            column0 = previous
            if column0 == 0:
                break
    pairs = [(match[column] - 1, column - 1) for column in range(1, m + 1) if match[column] != 0]
    if transposed:
        pairs = [(column, row) for row, column in pairs]
    pairs.sort()
    total = sum(original[row][column] for row, column in pairs)
    return total, pairs


def brute_force(cost):
    """Cheapest assignment by trying every one. Only for small matrices."""
    matrix = _as_matrix(cost)
    n, m = len(matrix), len(matrix[0])
    best = INF
    best_pairs = []
    if n <= m:
        for columns in itertools.permutations(range(m), n):
            total = sum(matrix[row][columns[row]] for row in range(n))
            if total < best:
                best = total
                best_pairs = [(row, columns[row]) for row in range(n)]
    else:
        for rows in itertools.permutations(range(n), m):
            total = sum(matrix[rows[column]][column] for column in range(m))
            if total < best:
                best = total
                best_pairs = [(rows[column], column) for column in range(m)]
    return best, sorted(best_pairs)

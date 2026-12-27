import random

import pytest

from hungarian import brute_force, hungarian


def test_known_small_matrix():
    cost = [[4, 1, 3], [2, 0, 5], [3, 2, 2]]
    total, pairs = hungarian(cost)
    assert total == 5
    assert pairs == [(0, 1), (1, 0), (2, 2)]


def test_matches_brute_force_on_squares():
    rng = random.Random(0)
    for size in (1, 2, 3, 4, 5):
        for _ in range(8):
            cost = [[rng.randrange(0, 20) for _ in range(size)] for _ in range(size)]
            total, pairs = hungarian(cost)
            expected, expected_pairs = brute_force(cost)
            assert total == expected
            assert len(pairs) == size
            assert total == sum(cost[row][column] for row, column in pairs)


def test_rectangular_matrices():
    rng = random.Random(3)
    for rows, columns in ((2, 5), (5, 2), (3, 7), (7, 3)):
        cost = [[rng.randrange(0, 15) for _ in range(columns)] for _ in range(rows)]
        total, pairs = hungarian(cost)
        expected, _ = brute_force(cost)
        assert total == expected
        assert len(pairs) == min(rows, columns)
        assert len({row for row, _ in pairs}) == len(pairs)
        assert len({column for _, column in pairs}) == len(pairs)


def test_negative_costs_are_allowed():
    cost = [[-5, -1], [-2, -4]]
    total, pairs = hungarian(cost)
    assert total == -9
    assert pairs == [(0, 0), (1, 1)]


def test_one_row_and_one_column():
    assert hungarian([[3, 1, 2]]) == (1, [(0, 1)])
    assert hungarian([[3], [1], [2]]) == (1, [(1, 0)])


def test_validation():
    with pytest.raises(ValueError):
        hungarian([])
    with pytest.raises(ValueError):
        hungarian([[]])
    with pytest.raises(ValueError):
        hungarian([[1, 2], [3]])

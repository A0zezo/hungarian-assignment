# hungarian-assignment

The Kuhn-Munkres assignment algorithm in its O(n^3) potential form: grow an alternating tree from each
unmatched row while the dual potentials keep every reduced cost non-negative, and when the tree reaches a
free column the matching grows by one. Rectangular matrices are handled by transposing when there are more
rows than columns, so the result always has `min(rows, columns)` pairs.

## Layout

```
hungarian/solver.py    hungarian (the algorithm), brute_force (every permutation, for small matrices)
tests/test_solver.py   known matrix, brute-force agreement on squares and rectangles, negative costs, errors
demo.py                a 5x5 staffing problem, a 4x6 one, and a 60x60 timing run
```

## Run it

```
python3 -m pytest -q
python3 demo.py
```

## Real output

```
5 workers, 5 tasks, cost in hours
  Amina   -> test      2 h
  Bilal   -> support   2 h
  Carla   -> docs      1 h
  Dario   -> deploy    4 h
  Ehab    -> build     2 h
  total 11 h
  brute force over all 120 assignments: 11 h, same pairs True

6 tasks but only 4 people: every person takes one task, two tasks stay open
  total 4 h over 4 pairs: [(0, 1), (1, 4), (2, 5), (3, 3)]
  brute force agrees: 4 h

60 x 60 random matrix: total 1708 in 0.003 s, 60 pairs
```

Tests:

```
......                                                                   [100%]
6 passed in 0.01s
```

## What the numbers say

- On the 5x5 staffing matrix the solver finds 11 hours, and trying all 120 permutations finds the same
  pairs. On the 4x6 matrix the solver picks 4 pairs and leaves two tasks unassigned, matching brute force.
- The tests cross-check against brute force on 40 random matrices of sizes 1 to 5, plus four rectangular
  shapes, and compare the totals exactly.
- A 60x60 random matrix takes about 3 ms. That is the O(n^3) behaviour showing up where it should.

## Limits

- Dense only: the matrix is a list of lists, so a 10,000 x 10,000 problem would need 100 million floats.
  Sparse assignment needs a different algorithm.
- Costs are floats. Integer costs are exact up to 2**53; anything larger loses precision like any double.
- There is no notion of a forbidden assignment. Give it a large finite cost instead of infinity, and check
  afterwards that no pair carries that sentinel.
- `brute_force` is there for testing and is factorial. It is not a fallback for anything bigger than about
  8 columns.
- Negative costs work, which matters when the matrix is a profit rather than a cost.

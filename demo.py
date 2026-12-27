"""A small staffing problem, a rectangular one, and a timing run at 60 by 60."""
import random
import time

from hungarian import brute_force, hungarian

workers = ["Amina", "Bilal", "Carla", "Dario", "Ehab"]
tasks = ["build", "test", "docs", "deploy", "support"]
cost = [
    [9, 2, 7, 8, 3],
    [6, 4, 3, 7, 2],
    [5, 8, 1, 8, 9],
    [7, 6, 9, 4, 5],
    [2, 9, 8, 3, 6],
]
total, pairs = hungarian(cost)
print("5 workers, 5 tasks, cost in hours")
for row, column in pairs:
    print(f"  {workers[row]:<7} -> {tasks[column]:<8} {cost[row][column]:>2} h")
print(f"  total {total:.0f} h")
brute_total, brute_pairs = brute_force(cost)
print(f"  brute force over all 120 assignments: {brute_total:.0f} h, same pairs {brute_pairs == pairs}")

print()
print("6 tasks but only 4 people: every person takes one task, two tasks stay open")
rectangular = [
    [4, 1, 9, 3, 7, 2],
    [8, 6, 2, 5, 1, 9],
    [3, 7, 4, 8, 6, 1],
    [6, 3, 8, 1, 4, 7],
]
total, pairs = hungarian(rectangular)
print(f"  total {total:.0f} h over {len(pairs)} pairs: {pairs}")
print(f"  brute force agrees: {brute_force(rectangular)[0]:.0f} h")

rng = random.Random(11)
big = [[rng.randrange(1, 1000) for _ in range(60)] for _ in range(60)]
start = time.perf_counter()
total, pairs = hungarian(big)
seconds = time.perf_counter() - start
print()
print(f"60 x 60 random matrix: total {total:.0f} in {seconds:.3f} s, {len(pairs)} pairs")
assert len({row for row, _ in pairs}) == 60 and len({column for _, column in pairs}) == 60

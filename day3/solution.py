import sys
from collections import Counter
import math
from pathlib import Path

if not Path("input.txt").exists():
  print("Provide the puzzle inputs in input.txt!")
  sys.exit(1)

with open("input.txt") as puzzle_input:
  lines = puzzle_input.readlines()

TREE = "#"

# Part 1

# Brute force search...
squares = 0

for y1 in range(len(lines)):
  for x1 in range(len(lines[y1])):
    if lines[y1][x1] != TREE:
      continue
      
    # For all trees to the right of us, do trees exist at the 2 other points needed to make a square?
    for x2 in range(x1 + 1, len(lines[y1])):
        if lines[y1][x2] == TREE:
          y2 = y1 + (x2 - x1)
          if y2 >= len(lines):
            break # All other possible squares on this line will also overrun the bottom edge of the forest

          if lines[y2][x1] == TREE and lines[y2][x2] == TREE:
            squares += 1

print(f"Forest squares: {squares}")

# Part 2

# ok guess the trees are going in my ledger
tree_positions: list[tuple[int, int]] = []
for y1 in range(len(lines)):
  for x1 in range(len(lines[y1])):
    if lines[y1][x1] == TREE:
      tree_positions.append((y1, x1))

tree_positions.sort()
tree_positions = [(x, y) for y, x in tree_positions]
tree_positions_set = set(tree_positions)

squares = 0
squares_set = set()

# cpu goes brrr
for i, (x, y) in enumerate(tree_positions):
  for j in range(i + 1, len(tree_positions)):
    pos_diff = (
      abs(tree_positions[i][0] - tree_positions[j][0]),
      abs(tree_positions[i][1] - tree_positions[j][1])
    )
    checks = [
      (tree_positions[i][0] - pos_diff[0], tree_positions[i][1] + pos_diff[1]),
      (tree_positions[i][0] + pos_diff[1], tree_positions[i][1] + pos_diff[0]),
      (tree_positions[i][0] - pos_diff[0] + pos_diff[1], tree_positions[i][1] + pos_diff[0] + pos_diff[1]),
    ]
    if all(tree in tree_positions_set for tree in checks):
      coords = [tree_positions[i]]
      coords.extend(checks)
      coords.sort()
      coords = (coords[0], coords[1], coords[2], coords[3])
      if coords not in squares_set:
        squares_set.add(coords)

        squares += 1

print(f"Forest squares (incl. rotated): {squares}")

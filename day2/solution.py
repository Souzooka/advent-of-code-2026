import sys
from collections import Counter
from pathlib import Path

if not Path("input.txt").exists():
  print("Provide the puzzle inputs in input.txt!")
  sys.exit(1)

RULE = "roygbv"
pos = 0

with open("input.txt") as in_file:
  inputs = in_file.read().strip()

def next_dist(pos, c):
  cur_index = pos % len(RULE)
  next_index = RULE.index(c)
  if (next_index == cur_index):
    return pos + len(RULE)
  elif (cur_index > next_index):
    return pos + len(RULE) - (cur_index - next_index)
  return pos + next_index - cur_index

# Part 1
for c in inputs:
  pos = next_dist(pos, c)

print(f"Initial robot distance: {pos}")

# Part 2
# If the robot gets an input for the space it's on, it moves the maximum distance (6)
# So, in theory, the optimal way to arrange inputs is just to bunch up each distinct input
# into a long run, and order the long runs based on the distance from the input in one run to the next
input_counts = Counter(inputs)
pos = 0
seen = set()
for i in range(len(input_counts)):
  cur_index = pos % len(RULE)
  for j in range(cur_index, 0 - len(RULE) + cur_index, -1):
    color = RULE[j]
    if color in input_counts and color not in seen:
      optimal = color
      seen.add(color)
      break
  # optimal should be set here, otherwise I'll eat my hat
  pos = next_dist(pos, optimal)
  pos += len(RULE) * (input_counts[optimal] - 1)

print(f"Optimal robot distance: {pos}")

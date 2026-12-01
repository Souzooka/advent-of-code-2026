import sys
from collections import Counter
import functools
import heapq
from operator import itemgetter as _itemgetter
from pathlib import Path

if not Path("input.txt").exists():
  print("Provide the puzzle inputs in input.txt!")
  sys.exit(1)

nums: list[int] = []
with open("input.txt") as in_file:
  nums = [int(x) for x in in_file.readlines()]

counts = Counter(nums)
common = counts.most_common(3)
product = functools.reduce(lambda a,b: a * b, [c[0] for c in common], 1)
print(f"The product of the three most common IDs: {product}")

def least_common(collection, n):
  # Basically just stealing Counter.most_common's implementation,
  # but for the least common items
  return heapq.nsmallest(n, collection.items(), key=_itemgetter(1))

common = least_common(counts, 3)
product = functools.reduce(lambda a,b: a * b, [c[0] for c in common], 1)
print(f"The product of the three least common IDs: {product}")
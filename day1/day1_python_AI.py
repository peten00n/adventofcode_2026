from collections import Counter
from math import prod

counts = Counter(map(int, open("day1/puzzle_input.txt")))

top = counts.most_common(3)
bottom = sorted(counts.items(), key=lambda item: (item[1], item[0]))[:3]

print("top:", prod(value for value, _ in top))
print("bottom:", prod(value for value, _ in bottom))
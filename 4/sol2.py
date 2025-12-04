import collections
import sys

fname = 'input.txt' if len(sys.argv) < 2 else sys.argv[1]

out = 0
grid = []

for line in open(fname):
  line = line.strip()
  grid += [[x for x in line]]


def get(grid, i, j):
  if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
    return '.'
  return grid[i][j]

last_out = 0

while True:
  last_out = out
  for i in range(len(grid)):
    for j in range(len(grid[0])):
      v = get(grid, i, j)
      if v != '@':
        continue
      ct = -1
      for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
          ct += 1 if get(grid, i + di, j + dj) == '@' else 0
      if ct < 4:
        grid[i][j] = '.'
        out += 1
  print(out)
  if last_out == out:
    break
  last_out = out


print(out)

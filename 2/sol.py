import collections
import sys
import math

fname = 'input.txt' if len(sys.argv) < 2 else sys.argv[1]

out = 0

def double(x):
  return int(str(x) + str(x))

for line in open(fname):
  line = line.strip()
  for ids in line.split(','):
    start, end = ids.split('-')
    if len(start) == 1:
      x = 1
    else:
      x = int(start[:len(start) // 2])
    while True:
      d = double(x)
      if d >= int(start) and d <= int(end):
        out += d
        print(d)
      elif d > int(end):
        break
      x += 1


print(out)

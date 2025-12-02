import collections
import sys
import math

fname = 'input.txt' if len(sys.argv) < 2 else sys.argv[1]

out = 0

def double(x, l):
  return int(str(x) * l)

for line in open(fname):
  line = line.strip()
  for ids in line.split(','):
    start, end = ids.split('-')
    print(start, end)
    invalid = set()
    for l in range(len(start) + 2):
      if l < 2:
        continue
      if l > len(start) or len(start) == 1:
        x = 1
      else:
        x = int(start[:len(start) // l])
      while True:
        d = double(x, l)
        if d >= int(start) and d <= int(end):
          if d not in invalid:
            print(d)
            out += d
            invalid.add(d)
        elif d > int(end):
          break
        x += 1



print(out)

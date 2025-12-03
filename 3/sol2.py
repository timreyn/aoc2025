import collections
import sys

fname = 'input.txt' if len(sys.argv) < 2 else sys.argv[1]
LENGTH = 2 if len(sys.argv) < 3 else int(sys.argv[2])

out = 0

for line in open(fname):
  line = line.strip()
  remainder = line
  amt = 0
  for i in range(LENGTH):
    nxt = max([int(x) for x in remainder[:len(remainder) + i - LENGTH + 1]])
    remainder = remainder[remainder.index(str(nxt)) + 1:]
    amt = amt * 10 + nxt
  out += amt
  print(amt)


print(out)

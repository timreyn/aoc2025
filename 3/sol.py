import collections
import sys

fname = 'input.txt' if len(sys.argv) < 2 else sys.argv[1]

out = 0

for line in open(fname):
  line = line.strip()
  first = max([int(x) for x in line[:-1]])
  remainder = line[line.index(str(first)) + 1:]
  second = max([int(x) for x in remainder])
  s = first * 10 + second
  out += s
  print(s)


print(out)

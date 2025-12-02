import collections
import sys

fname = 'input.txt' if len(sys.argv) < 2 else sys.argv[1]

out = 0
pos = 50

for line in open(fname):
  line = line.strip()
  direc = 1 if line[0] == 'R' else -1
  amt = int(line[1:])
  while amt > 0:
    pos = pos + direc
    if pos > 99:
      pos -= 100
    if pos < 0:
      pos += 100
    if pos == 0:
      out += 1
    amt -= 1


print(out)

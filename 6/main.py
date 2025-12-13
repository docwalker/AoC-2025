input = []
from operator import mul, add
from itertools import accumulate
import re

"""Part 1 can read the numbers in and split on them regularly.
with open("./6/input", 'r') as f:
    input = [x.strip().split() for x in f.readlines()]
"""

# Part two needs the spaces to remember position
with open("./6/input", 'r') as f:
    input =f.readlines()

for i, x in enumerate(input):
    input[i] = x[:-1]


# Exactly 4 lines, last line is operators and the operator
# starts at the last number 123, 45, 6, +; means + is under the 1
ops = input[4]
group_re = r'([\*\+]\s+)'


group_lens = re.findall(group_re, ops)
adds = []
mults = []

for x in group_lens:
    l = len(x)
    op = x[0]
    nnn = [0] * (l-1)
    for y in range(l-1):
        parts = []
        parts += input[0][y] 
        parts += input[1][y]
        parts += input[2][y]
        parts += input[3][y]
        nnn[y] = int(''.join(parts))
    if op == "*":
        mults.append(nnn)
    if op == "+":
        adds.append(nnn)

    input[0] = input[0][l:]
    input[1] = input[1][l:]
    input[2] = input[2][l:]
    input[3] = input[3][l:]
    input[4] = input[4][l:]
    


#new_input = [[] for x in range(len(input[0])) ]

"""
for i in range(len(input[0])):
# length of input is number of lines
    nums = []
    for x in range(len(input)):
        l = input[x][i] 
        if l == '+':
            adds.append(nums)
        elif l == '*':
            mults.append(nums)
        else:
            nums.append(l)
"""

summ = 0

for x in adds:
    summ += sum(x)
for x in mults:
    *_, last = accumulate(x, mul)
    summ += last

print(summ)


"""
1 2 3 3 2 1
4 5 6 6 5 4
7 8 9 9 8 7
- - - - - -
"""
input = []

with open("./3/input", 'r') as f:
    input = f.readlines()

sum = 0
"""Part 1, Get the highest number then get the next highest number in a list
for bank in input:
    bank = bank.strip()
    # inputs are strings so we can do string comparison before casting.
    highest = '0'
    ones = '0'
    bank_len = len(bank)
    
    for i, joltage in enumerate(bank, start=1):
        
        if i == bank_len:
            if joltage > ones:
                ones = joltage
            elif ones == '0':
                ones = joltage
            continue

        if joltage > highest:
            highest = joltage
            ones = '0'
            continue
        else:
            if joltage > ones:
                ones = joltage
                continue
    
    #print(f"{highest}_{ones}")
    j = int(f"{highest}{ones}")
    #print(j)
    sum += j
"""

# Part 2, get the biggest 12, ordered numbers.
for bank in input:
    bank = bank.strip()
    bank_len = len(bank)
    window_len = 12
    num = []
    # Not the most efficient
    pos = 0 # last highest - Window slides down each bank.
    while window_len != 0:
        highest = '0'
        i = pos
        while i + window_len <= bank_len:
            if bank[i] > highest:
                highest = bank[i]
                pos = i
            i+=1
        pos+=1
        num.append(highest)
        window_len -= 1
    sum += int(''.join(num))

print(sum)
    
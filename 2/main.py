input = None
import re
import math

def simple_factors(x):
    ret = []
    for ii in range(1,x+1):
        if math.remainder(x,ii) == 0.0:
            ret.append(ii)
    return ret


with open("./2/input", 'r') as f:
    input = f.read()

ranges = input.split(',')

sum = 0
for r in ranges:
    min, max = r.split('-')

    i_min = int(min)
    i_max = int(max)
    
    """
    Part one fine repeated sub strings exactly 1111 123123 but not 111
    for ii in map(str, range(i_min, i_max+1)):
        num = int(ii)
        num_len = len(ii)
        # skip numbers whose length is odd. Still have to do modulo math if using logs.
        if num_len % 2 == 1:
            continue
        
        split_len = num_len // 2
        double_re = rf'(\d{{{split_len}}})\1' 
        s = re.search(double_re, ii)
        if s:
            sum += num
    """
    for ii in map(str, range(i_min, i_max+1)):
        num = int(ii)
        num_len = len(ii)
        if num_len < 2:
            continue

        factors = simple_factors(num_len)
        i = 0
        seen = []
        while factors[i] <= num_len // 2:
            fac = factors[i]
            rep = factors[-(i+1)]
            double_re = rf'(^\d{{{fac}}})\1{{{rep-1}}}' 
            s = re.search(double_re, ii)
            if s:
                if ii not in seen:
                    print(num)
                    sum += num
                    seen.append(ii)
            i += 1

print(sum)
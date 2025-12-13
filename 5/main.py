input = []

with open("./5/input", 'r') as f:
    input = [x.strip() for x in f.readlines()]

"""
Two solutions come to mind

   1) Store all ranges and check each range
        Might have speed ups if you sort ranges by min or max or keep two sorted lists?
   2) create ranges dynamically for overlap tracking, guessing relevant for part 2. It was it wanted all relevant ID's
"""

ranges = []
ingredients = []
fresh = 0

for i, line in enumerate(input):
    if line == "":
        ranges = input[:i]
        ingredients = input[i+1:]
"""Part 1 - Find numbers is a list of ranges
for i, r in enumerate(ranges):
    min, max = r.split('-')
    ranges[i] = (int(min),int(max))

for i in ingredients:
    i = int(i)
    for min, max in ranges:
        if min <= i <= max:
            fresh += 1
            break
"""

combined_ranges = []

def extend_range(min,max,l):
    """
    5 Cases to look out for:
        min,max < Min not in range
        min,max > Max not in range
        
        min < Min and Min < max < Max
        max > Max and Min < min < Max
        
        min-max is a subset of Min-Max
         

    """ 
    
    for i, minmaxx in enumerate(l):
        m = minmaxx[0]
        mm = minmaxx[1]

        # Determine if min and max fall into this range.
        if min < m and max < m:
            # range is lower, no updates
            continue
        elif min > mm and max > mm:
            # range is higher, no updates
            continue
        elif (m <= min and max <= mm):
            # range falls into an existing range, no updates
            continue
        elif min < m and (m <= max <= mm):
            # range has a new lower bound
            l[i] = (min, mm)
            return True
        elif max > mm and (m <= min <= mm):
            # range has a new upper bound
            l[i] = (m, max)
            return True

    # this range isn't in our list
    return False


def is_overlap(min,max, l):
    """
    5 Cases to look out for:
        min,max < Min not in range
        min,max > Max not in range
        
        min < Min and Min < max < Max
        max > Max and Min < min < Max
        
        min-max is a subset of Min-Max
         

    """ 
    overlap = False
    for i, minmaxx in enumerate(l):
        m = minmaxx[0]
        mm = minmaxx[1]
        if min == m and max == mm:
            # ignore potential self
            continue

        # Determine if min and max fall into this range.
        if min < m and max < m:
            # range is lower, no overlap
            continue
        elif min > mm and max > mm:
            # range is higher, no overlap
            continue
        else:
            # This overlaps in some way with some other range
            overlap = True
    # this range doesn't overlap with a range in this list.
    return overlap

# Part 2 Find all unique numbers in a range.

sum = 0
"""Some partial solution that relied on extending a range but didn't handle edge cases

for i, r in enumerate(ranges):
    min, max = r.split('-')
    
    if extend_range(int(min),int(max)):
        continue
    else:
        combined_ranges.append( (int(min),int(max)) )
for min, maxx in combined_ranges:
    min = int(min)
    maxx = int(maxx)
    print(range(min,maxx))
    sum += len(range(min,maxx+1))
"""
overlap = [tuple(z.split('-')) for z in ranges.copy()]
no_overlap = []

while overlap:
    # Have to copy becuase if get fucky if we remove elements while iterating over them
    for i, minmaxx in enumerate(overlap.copy()):
        min = minmaxx[0]
        max = minmaxx[1]
        if is_overlap(min,max,overlap):
            pass
        else:
            no_overlap.append(minmaxx)
            overlap.remove(minmaxx)
    
    for i, minmaxx in enumerate(overlap.copy()):
        min = minmaxx[0]
        max = minmaxx[1]
        if extend_range(min,max,overlap):
            overlap.remove(minmaxx)

for min, maxx in no_overlap:
    min = int(min)
    maxx = int(maxx)
    #print(range(min,maxx))
    sum += len(range(min,maxx+1))

print(sum)
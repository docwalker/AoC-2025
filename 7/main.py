with open("./7/input", 'r') as f:
    input = [list(x.strip()) for x in f.readlines()]

beams = [input[0].index('S')]
total_lines = len(input)

summ = 0
for i, line in enumerate(input):
    # skip every other line
    if i == len(input)-1:
        continue
    remove_beams = []
    add_beams = []
    for b in beams:
        check_beam = input[i+1][b]
        if check_beam == '^':
            remove_beams.append(b)
            check_left = input[i+1][b-1]
            check_right = input[i+1][b+1]
            summ +=1
            if check_left == '.':
                add_beams += [b-1]
                #summ +=1
                input[i+1][b-1] = '|'
            if check_right == '.':
                add_beams += [b+1]
                input[i+1][b+1] = '|'
                #summ +=1
        else:
            input[i+1][b] = '|'
    
    for rb in remove_beams:
        beams.remove(rb)
    for ab in add_beams:
        if ab not in beams:
            beams.append(ab) 
    beams= list(sorted(beams))
for x in input:
    print(''.join(x))
print(summ)
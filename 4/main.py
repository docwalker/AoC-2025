input_o = []
input = []

sample_line = 10
input_line = 136
size = input_line


with open("./4/input", 'r') as f:
    input_o = f.readlines()

for x in input_o:
    input.append(list(x.strip()))

grid = []
for x in range(size):
    grid.append([0] * size)

def add_n(x,y):
    # 8 cardinal direction checks
    
    # NW Top Left
    if x > 0 and y > 0:
        grid[x-1][y-1] += 1
    
    # W Left
    if x > 0:
        grid[x-1][y] += 1

    # SW Bot Left
    if x > 0 and y < size-1:
        grid[x-1][y+1] += 1
    
    # S Bot
    if y < size-1:
        grid[x][y+1] += 1
    
    # N Top
    if y > 0:
        grid[x][y-1] += 1
    
    # NE Top Right
    if x < size-1 and y > 0:
        grid[x+1][y-1] += 1
    
    # E Right
    if x < size-1:
        grid[x+1][y] +=1
    
    # SE Bot Right
    if x < size-1 and y < size-1: 
        grid[x+1][y+1] +=1

def sub_n(x,y):
    # 8 cardinal direction checks
    
    # NW Top Left
    if x > 0 and y > 0:
        grid[x-1][y-1] -= 1
    
    # W Left
    if x > 0:
        grid[x-1][y] -= 1

    # SW Bot Left
    if x > 0 and y < size-1:
        grid[x-1][y+1] -= 1
    
    # S Bot
    if y < size-1:
        grid[x][y+1] -= 1
    
    # N Top
    if y > 0:
        grid[x][y-1] -= 1
    
    # NE Top Right
    if x < size-1 and y > 0:
        grid[x+1][y-1] -= 1
    
    # E Right
    if x < size-1:
        grid[x+1][y] -=1
    
    # SE Bot Right
    if x < size-1 and y < size-1: 
        grid[x+1][y+1] -=1

def clean_grid():
    # Clean the grid of no papers.
    for y, row in enumerate(input, start=0):
        for x, col in enumerate(row, start=0):
            if col != '@':
                grid[y][x] = 0

def count_grid():
    # Input is an X x Y 2D array.
    for y, row in enumerate(input, start=0):
        for x, col in enumerate(row, start=0):
            if col == '@':
                add_n(y,x)

def remove_pass():
    removed = 0
    for y, row in enumerate(input, start=0):
        for x, col in enumerate(row, start=0):
            if grid[y][x] < 4 and grid[y][x] > 0:
                input[y][x] = '.'
                removed += 1
                    
    return removed

count = 0

"""
Part 1
for y, row in enumerate(input, start=0):
    for x, col in enumerate(row, start=0):
        if col == '@' and grid[y][x] < 4:
            count += 1

"""


while True:
    grid = []
    for x in range(size):
        grid.append([0] * size)
    count_grid()
    clean_grid()
    r = remove_pass()
    count += r
    if r == 0:
        break

print(count)


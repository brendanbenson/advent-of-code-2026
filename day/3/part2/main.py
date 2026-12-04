with open("input.txt", "r", encoding="utf-8") as file:
    main_grid = [line.strip() for line in file.readlines()]


def num_squares(grid):
    height = len(grid)
    width = len(grid[0])
    square_count = 0
    for i in range(height):
        for j in range(width):
            cell = grid[i][j]
            if cell == "#":
                # explore for squares
                # for each step, explore a rotation
                step = 1
                while step < width and step < height:
                    for rotation in range(step):
                        right = (i + rotation, j + step - rotation)
                        diag = (i + rotation + step - rotation, j + step - rotation - rotation)
                        down = (i + rotation + step - rotation - rotation,
                                j + step - rotation - rotation - (step - rotation))
                        skip_rotation = False
                        for coord in [right, diag, down]:
                            if coord[0] < 0 or coord[0] >= height or coord[1] < 0 or coord[1] >= width:
                                skip_rotation = True
                                break
                        if skip_rotation:
                            continue
                        if grid[right[0]][right[1]] == "#" and grid[diag[0]][diag[1]] == "#" and grid[down[0]][
                            down[1]] == "#":
                            square_count += 1
                    step += 1
    return square_count


grid30 = [
    "#####",
    "#####",
    "#####",
    "#####",
    "#####",
]
print(num_squares(grid30), 30)

grid2 = [
    ".##..",
    ".##.#",
    ".....",
    "#.##.",
    "..##.",
]
print(num_squares(grid2), 2)

grid1 = [
    "#.###",
    ".##.#",
    "##.##",
    ".#.#.",
    ".##.#",
]
print(num_squares(grid1), 1)

grid196 = [
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
    "#######",
]
print(num_squares(grid196), 196)

grid6 = [
    "..#....",
    "....#..",
    ".#....#",
    "...#...",
    "#....#.",
    "..#....",
    "....#..",
]
print(num_squares(grid6), 6)

print(num_squares(main_grid))

'''
side: 4

rotation: 1
. # . . .
. . . . #
. . . . .
# . . . . 
. . . # .

rotation: 2
. . # . .
. . . . . 
# . . . #
. . . . . 
. . # . .

rotation: 3
. . . # .
# . . . . 
. . . . .
. . . . # 
. # . . .

. . . . #
. . . . . 
# . . . .
. . . # . 
. . . . .


. . . . # . .
. . . . . . .
. # . . . . .
. . . . . . #
. . . . . . .
. . . # . . .
. . . . . . .

3: 0, 1, 2
4: 0, 1, 2, 3

'''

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
                step = 1
                while i + step < height and j + step < width:
                    if grid[i + step][j] == "#" and grid[i + step][j + step] == "#" and grid[i][j + step] == "#":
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

print(num_squares(main_grid))

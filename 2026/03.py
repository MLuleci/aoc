def search(grid, diagonals=False):
  squares = 0
  for y, row in enumerate(grid):
    for x, cell in enumerate(row):
      if cell == '.':
        continue
      for i in range(y, len(grid) if diagonals else y + 1):
        for j in range(x + 1, len(row)):
          if grid[i][j] == '.':
            continue
          dx = j - x
          dy = i - y
          # top left: grid[y][x]
          # top right: grid[i][j]
          # bottom left: grid[y + dx][x - dy]
          # bottom right: grid[y + dy + dx][x + dx - dy]
          if y + dx >= len(grid) or x - dy < 0 or y + dy + dx >= len(grid) or x + dx - dy < 0 or x + dx - dy >= len(row):
            continue
          if grid[y + dx][x - dy] == '#' and grid[y + dy + dx][x + dx - dy] == '#':
            squares += 1
  return squares

if __name__ == '__main__':
  text = ''
  with open('input.txt') as f:
    text = f.read()
  grid = text.splitlines()
  print('silver:', search(grid, diagonals=False))
  print('gold:', search(grid, diagonals=True))
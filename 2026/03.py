"""
2026 - Day 3

Consider every tree on the grid as a potential top-left corner. For the first 
part, look for the top-right corner further along the row and test if the grid
squares along the same distance are also trees, making up a square.

For the second part, consider all trees in the 4th quadrant for the 
top-right-ish cornert (excl. those directly under the top-left corner) and look
for trees based on the dx and dy differences.
"""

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

          # Corners:
          # - Top left:     grid[y][x]
          # - Top right:    grid[i][j]
          # - Bottom left:  grid[y + dx][x - dy]
          # - Bottom right: grid[y + dy + dx][x + dx - dy]

          dx = j - x
          dy = i - y

          bly = y + dx
          blx = x - dy
          if bly >= len(grid) or blx < 0 or grid[bly][blx] != '#':
            continue

          bry = y + dy + dx
          brx = x + dx - dy
          if bry >= len(grid) or brx < 0 or brx >= len(row) or grid[bry][brx] != '#':
            continue

          squares += 1
  return squares

def main():
  text = ''
  with open('input.txt', encoding='utf-8') as f:
    text = f.read()
  grid = text.splitlines()
  print('silver:', search(grid, diagonals=False))
  print('gold:', search(grid, diagonals=True))

if __name__ == '__main__':
  main()

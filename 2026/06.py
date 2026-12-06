"""
2026 - Day 6

For the first part, start by finding the four corners, which are the only nodes 
with 2 edges. Use BFS to measure the hop distance to all nodes in the graph
starting from the corners. The center node is the one that is the same distance
to all four corners.

For the second part, we need to make a grid out of the graph. Start by finding
the corners again and pick two of them that are on the same row. This is only 
possible if both corners are *not* the same distance away to a third corner.
Then, notice the sum of distances from our two selected corners to any node on 
row 'y' is equal to 'width - 1 * 2 * y'. Use this fact to place all nodes on a
square grid. Then, using the given know coordinates determine how a difference
in grid indices maps onto a difference in coordinates. Finally, use this mapping
to find the coordinates of all nodes on the grid.

Of course, if you construct the grid for part two, then part one is trivial.

The first part came to me naturally, but I needed a hint for the second part!
"""

class Point:
  x: int
  y: int

  def __init__(self, x: int = 0, y: int = 0):
    self.x = x
    self.y = y

  def __str__(self):
    return f'{self.x},{self.y}'

def sign(i: int) -> int:
  if i > 0:
    return 1
  elif i < 0:
    return -1
  else:
    return 0

KNOWN_COORDS = { 
  '1': Point(47, 30),
  '2': Point(29, 59),
  '3': Point(56, 35),
}

class Node:
  name: str
  edges: list[Node]
  coords:  Point
  indices: Point

  def __init__(self, name: str):
    self.name = name
    self.edges = []
    self.coords = KNOWN_COORDS.get(name, Point())
    self.indices = Point(-1, -1)

class Graph:
  nodes: dict[str, Node]
  size: int
  grid: list[list[Node]]

  def __init__(self, input: list[str]):
    self.nodes = {} # name -> Node
    for line in input:
      parent, rest = line.split('-')
      children = rest.split(',')
      parent_node = self.nodes.setdefault(parent, Node(parent))
      for child in children:
        child_node = self.nodes.setdefault(child, Node(child))
        child_node.edges.append(parent_node)
        parent_node.edges.append(child_node)

    a, b, c, _ = self.find_corners()
    a_hops = self.count_hops(a)
    b_hops = self.count_hops(b)
    if a_hops[c] == b_hops[c]:
      # ensure 'a' and 'b' are not diagonally opposite
      b = c
      b_hops = self.count_hops(c)

    # construct a grid
    self.size = a_hops[b] + 1
    self.grid = []
    for y in range(self.size):
      d = self.size - 1 + 2 * y
      row = [ n for n in self.nodes.values() if a_hops[n] + b_hops[n] == d]
      row = sorted(row, key=lambda n: a_hops[n])
      for x, node in enumerate(row):
        node.indices = Point(x, y)
      self.grid.append(row)

    a = self.nodes['1']
    b = self.nodes['2']
    c = self.nodes['3']

    # compute how index deltas map to coordinate deltas
    xs = sorted([a, b, c], key=lambda i: i.indices.x)
    ys = sorted([a, b, c], key=lambda i: i.indices.y)
    dx = sign(xs[1].coords.x - xs[0].coords.x)
    dy = sign(ys[1].coords.y - ys[0].coords.y)

    # assign coordinates to all nodes using mapping
    ox = a.coords.x - (a.indices.x * dx)
    oy = a.coords.y - (a.indices.y * dy)
    for y, row in enumerate(self.grid):
      for x, node in enumerate(row):
        node.coords = Point(ox + x * dx, oy + y * dy)

  def find_corners(self) -> list[Node]:
    corners = []
    for node in self.nodes.values():
      if len(node.edges) == 2:
        corners.append(node)
    return corners

  def count_hops(self, start: Node) -> dict[Node, int]:
    seen = set([start])
    queue = [(start, 0)]
    result = {}
    while queue:
      node, hops = queue.pop(0)
      result[node] = hops
      for child in node.edges:
        if child in seen:
          continue
        seen.add(child)
        queue.append((child, hops + 1))
    return result

  def get_center(self) -> Node:
    m = self.size // 2
    return self.grid[m][m]

  def get_node(self, name: str) -> Node:
    return self.nodes[name]

def main():
  with open('input.txt', encoding='utf-8') as f:
    g = Graph([ i.strip() for i in f.readlines() ])
  print('silver:', g.get_center().name)
  print('gold:', g.get_node('2026').coords)

if __name__ == '__main__':
  main()
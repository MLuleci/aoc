from dataclasses import dataclass
from collections import deque
from typing import Self, TypeAlias

@dataclass
class Point:
  x: int
  y: int

  def __init__(self, x: int = 0, y: int = 0):
    self.x = x
    self.y = y

  def __str__(self):
    return f'{self.x},{self.y}'

  def add(self, other: Self) -> Self:
    return Point(self.x + other.x, self.y + other.y)

  @classmethod
  def between(cls, a: Self, b: Self) -> Self:
    return Point((a.x + b.x) // 2, (a.y + b.y) // 2)

@dataclass
class LinkBetween:
  a: str
  b: str

@dataclass
class LinkOffset:
  node: str
  offset: Point

Link: TypeAlias = LinkBetween | LinkOffset

@dataclass
class Node:
  name: str
  children: dict[str, Link]

class AcyclicGraph:
  nodes: dict[str, Node]
  locations: dict[str, Point]

  def __init__(self, lines: list[str]):
    self.nodes = {}
    self.locations = {}

    for line in lines:
      child, text = line.split(' is ')
      if text.startswith('between'):
        parts = text.split(' ')
        a, b = parts[1], parts[3]
        link = LinkBetween(a, b)
        self.add_link(a, child, link)
        self.add_link(b, child, link)
      elif text.startswith('at'):
        x, y = [ int(i) for i in text[3:].split(',') ]
        self.locations[child] = Point(x, y)
        self.nodes.setdefault(child, Node(child, {}))
      else:
        coords, parent = text.split(' from ')
        x, y = [ int(i) for i in coords.split(',') ]
        link = LinkOffset(parent, Point(x, y))
        self.add_link(parent, child, link)

    # Kahn's algorithm...

    in_degrees: dict[str, int] = {}
    for parent, node in self.nodes.items():
      in_degrees.setdefault(parent, 0)
      for child in node.children:
        in_degrees[child] = in_degrees.get(child, 0) + 1

    queue = deque([ n for n, d in in_degrees.items() if d == 0 and n in self.locations ])
    ordered: list[str] = []
    while queue:
      parent = queue.popleft()
      node = self.nodes[parent]
      ordered.append(parent)
      for child in node.children:
        in_degrees[child] -= 1
        if in_degrees[child] <= 0:
          queue.append(child)

    for parent in ordered:
      node = self.nodes[parent]
      for child, link in node.children.items():
        if isinstance(link, LinkOffset):
          point = self.locations[parent]
          self.locations[child] = point.add(link.offset)
        if isinstance(link, LinkBetween):
          a, b = self.locations.get(link.a), self.locations.get(link.b)
          if a is None or b is None:
            continue
          self.locations[child] = Point.between(a, b)

  def get_location(self, name: str) -> Point | None:
    return self.locations.get(name)

  def add_link(self, parent: str, child: str, link: Link):
    self.nodes.setdefault(child, Node(child, {}))
    parent_node = self.nodes.setdefault(parent, Node(parent, {}))
    parent_node.children[child] = link

def main():
  with open('./2026/input.txt', encoding='utf-8') as f:
    lines = [ i.strip() for i in f.readlines() ]
  dag = AcyclicGraph(lines)
  print('silver:', dag.get_location('SHOVEL'))

if __name__ == '__main__':
  main()

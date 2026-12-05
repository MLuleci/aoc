"""
2026 - Day 5

Starting with a fun little parsing challenge solved using some simple regex
and lambda functions (considered using ABCs). Both parts can be solved using
either DFS or BFS and a memo to cache numbers already seen. The only difference
are the base cases, at most 3 button presses or at most 4 digits displayed
for the two parts respectively.
"""

from typing import TypeAlias, Callable
import re

Button: TypeAlias = Callable[[str], str]

def make_delete(_: re.Match) -> Button:
  return lambda s: s[:-1] if len(s) > 1 else '0'

def make_octal(_: re.Match) -> Button:
  return lambda s: str(oct(int(s))[2:])

def make_replace(m: re.Match) -> Button:
  a, b = m.group(1, 2)
  return lambda s: s.replace(a, b)

def make_divide(m: re.Match) -> Button:
  a = int(m.group(1))
  return lambda s: str(int(s) // a)

def make_multiply(m: re.Match) -> Button:
  a = int(m.group(1))
  return lambda s: str(int(s) * a)

def make_append(m: re.Match) -> Button:
  a = m.group(1)
  return lambda s: s + a if s != '0' else a

def parse(input: str) -> dict[str, Button]:
  buttons = {}
  matchers = {
    r'\[bksp\]': make_delete,
    r'\[oct\]': make_octal,
    r'\[(\d)->(\d)\]': make_replace,
    r'\[/(\d)\]': make_divide,
    r'\[\*(\d)\]': make_multiply,
    r'\[(\d)\]': make_append,
  }
  for label in input.split(' '):
    fn = None
    for pattern, constr in matchers.items():
      if (m := re.fullmatch(pattern, label)):
        fn = constr(m)
        break
    if fn is None:
      print('unrecognized label', label)
      continue
    buttons[label] = fn
  return buttons

# It's more efficient to use a memo or BFS, but I wanted to try DFS for fun!
def silver(state: str, presses: int, buttons: list[Button]) -> set[int]:
  result = set([int(state)])
  if presses >= 3:
    return result

  for fn in buttons:
    result = result.union(silver(fn(state), presses + 1, buttons))
  return result

def gold(buttons: list[Button]) -> int:
  seen = set()
  q = ['0']
  while q:
    state = q.pop(0)
    if state in seen:
      continue
    seen.add(state)
    for fn in buttons:
      new_state = fn(state)
      if len(new_state) > 4:
        continue
      q.append(new_state)
  return sum([ int(i) for i in seen ])

def main():
  with open('input.txt', encoding='utf-8') as f:
    input = f.read().strip()
  buttons = list(parse(input).values())
  print('silver:', sum(silver('0', 0, buttons)))
  print('gold:', gold(buttons))

if __name__ == '__main__':
  main()

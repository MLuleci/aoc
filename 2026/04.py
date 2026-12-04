"""
2026 - Day 4

Consider increasingly larger ring sizes until one is found that creates a set
of instructions covering all known/required colours without overlap.
"""

def pattern_indices(ring_size: int, pattern: str) -> list[str] | None:
  indices = ['?'] * ring_size
  for i, c in enumerate(pattern):
    if c == '?':
      continue
    k = i % ring_size
    if indices[k] != '?' and indices[k] != c:
      return None
    indices[k] = c
  return indices

def patterns_instructions(patterns: list[str]) -> list[str]:
  result = []
  for p in patterns:
    i = 1
    while i <= len(p):
      indices = pattern_indices(i, p)
      if indices:
        result.append(indices)
        break
      i += 1
    if i > len(p):
      print('!', p)
  return result

def silver(patterns: list[str]) -> int:
  instr = patterns_instructions(patterns)
  return sum([ len(i) for i in instr ])

def gold(patterns: list[str]) -> int:
  pattern = ''.join(patterns)
  return silver([ pattern ])

def main():
  patterns = []
  with open('input.txt', encoding='utf-8') as f:
    patterns = [ i.strip() for i in f.readlines() ]
    patterns = list(filter(lambda i: len(i) > 0, patterns))
  print('silver:', silver(patterns))
  print('gold:', gold(patterns))

if __name__ == '__main__':
  main()

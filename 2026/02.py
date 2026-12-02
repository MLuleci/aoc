def distance(a, b):
  d = b - a
  return 6 if d == 0 else d % 6

def silver(program):
  p = [0] + program
  return sum([ distance(p[i-1], p[i]) for i in range(1, len(p)) ])

def gold(program):
  p = sorted(program, key=lambda i: 0 if i == 0 else 6 - i)
  return silver(p)

if __name__ == '__main__':
  waypoints = { w: i for i, w in enumerate('roygbv') }
  text = ''
  with open('input.txt') as f:
    text = f.read()[:-1]
  program = [ waypoints[i] for i in text ]
  print('silver:', silver(program))
  print('gold:', gold(program))


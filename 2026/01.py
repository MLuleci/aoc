"""
2026 - Day 1

Count frequencies using a hash-map and then use a min or max heap to collect 
the k top and bottom frequent ids respectively.
"""

import heapq

def frequencies():
  ids = []
  with open('input.txt', encoding='utf-8') as f:
    for line in f:
      ids.append(int(line.strip()))
  freq = {}
  for i in ids:
    freq[i] = freq.get(i, 0) + 1
  return freq

def topk(freq, k = 3):
  heap = []
  for i, n in freq.items():
    heapq.heappush(heap, (n, i))
    if len(heap) > k:
      heapq.heappop(heap)
  return heap

def botk(freq, k = 3):
  heap = []
  for i, n in freq.items():
    heapq.heappush_max(heap, (n, i))
    if len(heap) > k:
      heapq.heappop_max(heap)
  return heap

def mul(ids):
  acc = 1
  for _, i in ids:
    acc = acc * i
  return acc

def silver(freq):
  ids = topk(freq, 3)
  return mul(ids)

def gold(freq):
  ids = botk(freq, 3)
  return mul(ids)

def main():
  freq = frequencies()
  print('silver:', silver(freq))
  print('gold:', gold(freq))

if __name__ == '__main__':
  main()

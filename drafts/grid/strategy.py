"""Explore short winning strategies on the 14-vertex ladder."""
from functools import lru_cache
from itertools import combinations

names = [f'{r}{c}' for r in 'AB' for c in range(1,8)]
pts = [(i,j) for i in range(2) for j in range(7)]
N = tuple(sum(1<<k for k,(x,y) in enumerate(pts) if abs(x-i)+abs(y-j)<=1)
          for i,j in pts)
ALL = (1<<14)-1

def bits(s):
    return (v for v in range(14) if s>>v&1)

@lru_cache(None)
def terminal(s):
    return all(s & nb for nb in N)

@lru_cache(None)
def remoteness(s):
    if terminal(s):
        return 0
    opts=[remoteness(s|1<<v) for v in bits(ALL^s)]
    losing=[d for d in opts if d%2==0]
    return 1+(min(losing) if losing else max(opts))

def best(s):
    h=remoteness(s)
    return [v for v in bits(ALL^s) if remoteness(s|1<<v)+1==h]

def coords(lst):
    return ' '.join(names[v] for v in lst)

if __name__=='__main__':
    print('opening',remoteness(0),[(names[v],remoteness(1<<v)) for v in range(14)])
    a=next(v for v in range(14) if remoteness(1<<v)%2==0)
    for b in bits(ALL^1<<a):
        s=1<<a|1<<b
        print(names[b],remoteness(s),coords(best(s)))

from strategy import *
from collections import Counter

def children(s):
    return [s|1<<v for v in bits(ALL^s)]

@lru_cache(None)
def forced(s):
    return any(terminal(t) for t in children(s))

@lru_cache(None)
def tree(s):
    options = []
    for t in children(s):
        if terminal(t):
            return None
        if forced(t):
            continue
        a = [u for u in children(t) if tree(u) is not None]
        if not a:
            return None
        options.append(a)
    cover = set([s])
    while options:
        costs = {}
        for a in options:
            for v in a:
                x=tree(v)
                costs[v]=sum(v in b for b in options), len(x-cover)
        v=max(costs,key=lambda v:(Fraction(costs[v][0],max(1,costs[v][1])),-len(tree(v)),-v))
        cover.update(tree(v))
        options=[a for a in options if not any(u in cover for u in a)]
    return frozenset(cover)

from fractions import Fraction
if __name__=='__main__':
    for s in sorted(tree(2),key=lambda t:(t.bit_count(),t)):
        print(s.bit_count(),s,coords(bits(s)))
    print(len(tree(2)),Counter(s.bit_count() for s in tree(2)))

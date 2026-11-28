from strategy import *

@lru_cache(None)
def safe(s):
    return not terminal(s) and all(not terminal(s|1<<v) for v in bits(ALL^s))

facets=[s for s in range(1<<14) if safe(s) and not any(safe(s|1<<v) for v in bits(ALL^s))]

def containing(s):
    return [f for f in facets if f&s==s]

if __name__=='__main__':
    from collections import Counter
    print('All facets',Counter(f.bit_count() for f in facets),'A2 facets',Counter(f.bit_count() for f in containing(2)))
    for f in containing(2):
        print(coords(bits(f)),f.bit_count())
    from certificate import tree
    for s in sorted(tree(2),key=lambda s:(s.bit_count(),s)):
        f=containing(s)
        if all(t.bit_count()%2 for t in f):
            continue
        print('mixed',coords(bits(s)),[t.bit_count() for t in f])

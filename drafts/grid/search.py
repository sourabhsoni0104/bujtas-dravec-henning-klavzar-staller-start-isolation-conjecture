"""Exact exploration of the Fiscus–Hurlbert–Myzelev–Pence game."""
from functools import lru_cache
from sys import argv


def grid(rows, cols):
    points = [(i,j) for i in range(rows) for j in range(cols)]
    return [sum(1 << a for a,(x,y) in enumerate(points) if abs(x-i)+abs(y-j)<=1)
            for i,j in points]


def cycle(n):
    return [sum(1 << k for k in {(i-1)%n,i,(i+1)%n}) for i in range(n)]


def solve(masks):
    full = (1 << len(masks))-1

    @lru_cache(None)
    def won(white, remaining):
        if not white:
            return False
        active = 0
        children = set()
        for mask in masks:
            if mask & white:
                active += 1
                children.add(white & ~mask)
        if active < remaining:
            children.add(white)
        return any(not won(child, remaining-1) for child in sorted(children))
    result = won(full, len(masks))
    won.cache_clear()
    return result


def examples():
    for n in range(2,17):
        assert solve(grid(1,n)) == (n%2==1 or n in {2,6,8,10,12}), n
    for n in range(3,16):
        assert solve(cycle(n)) == (n%2==1 and n!=5), n
    print("Reproduced Theorems 8 and 9 on the stated sample.", flush=True)


if __name__ == '__main__':
    examples()
    for label in argv[1:]:
        rows,cols = map(int,label.split('x'))
        print(label, "first" if solve(grid(rows, cols)) else "second", flush=True)

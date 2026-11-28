from functools import lru_cache
from itertools import combinations_with_replacement

# Intern the finite option sets of components. Each move costs one, so identical
# rooted game forms can be substituted even when play is interleaved.
options = [()]
codes = {():0}

def graph(n, edges):
    nb=[1<<v for v in range(n)]
    for u,v in edges:
        nb[u]|=1<<v
        nb[v]|=1<<u
    @lru_cache(None)
    def code(remaining):
        active=sum(1<<v for v in range(n) if remaining>>v&1 and nb[v]&remaining&~(1<<v))
        children=tuple(sorted({code(active & ~mask) for mask in nb if mask&active}))
        if children not in codes:
            codes[children]=len(options)
            options.append(children)
        return codes[children]
    root=code((1<<n)-1)
    code.cache_clear()
    return root

def path(n):
    return [(i,i+1) for i in range(n-1)]
def cycle(n):
    return path(n)+[(0,n-1)]

@lru_cache(None)
def value(components):
    if not components:
        return 0,0
    kids=set()
    for i,g in enumerate(components):
        if i and components[i-1]==g:
            continue
        rest=components[:i]+components[i+1:]
        for o in options[g]:
            k=tuple(sorted(rest+(o,))) if o else rest
            kids.add(k)
    vals=[value(s) for s in kids]
    return 1+min(b for a,b in vals),1+max(a for a,b in vals)

def values(*codes):
    return value(tuple(sorted(codes)))

def examples():
    assert values(graph(6,cycle(6)))==(3,2)
    assert values(graph(4,path(4)))==(1,2)
    for n in (7,14):
        e=path(n)
        if n==14:
            e.remove((6,7))
            e.append((3,10))
        assert values(graph(n,e))==(3*n//7,3*n//7)
    print('Source examples passed.',flush=True)

def check(family):
    for n,work in family:
        v=values(*work)
        if 7*(max(v)-1)>=3*n:
            print('COUNTEREXAMPLE',n,work,v,flush=True)
            return True

if __name__=='__main__':
    examples()
    fam={}
    for n in range(3,17):
        for name,edges in [('P'+str(n),path(n)),('C'+str(n),cycle(n))]:
            c=graph(n,edges)
            fam.setdefault((n,c),name)
    for n in range(5,13):
        for tail in range(1,n-2):
            k=n-tail
            c=graph(n,cycle(k)+[(i,i+1) for i in range(k-1,n-1)])
            fam.setdefault((n,c),f'C{k} with tail {tail}')
    print('Testing sums of',len(fam),'components',flush=True)
    for size in range(1,6):
        N=0
        for items in combinations_with_replacement(fam,size):
            n=sum(i for i,c in items)
            if n>38 or sum(1 for i,c in items if i>10)>2:
                continue
            cs=tuple(c for i,c in items)
            a,b=values(*cs)
            N+=1
            if 7*(max(a,b)-1)>=3*n:
                print(n,[fam[o] for o in items],a,b,flush=True)
                raise SystemExit
        print(size,N,flush=True)

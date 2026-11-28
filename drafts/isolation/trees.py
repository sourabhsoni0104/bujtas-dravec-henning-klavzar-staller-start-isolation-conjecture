from search import *

def key(n,e):
    adj=[[] for i in range(n)]
    for a,b in e:
        adj[a].append(b)
        adj[b].append(a)
    current=set(range(n))
    while len(current)>2:
        current={x for x in current if sum(v in current for v in adj[x])>1}
    def rooted(p,q):
        return '('+''.join(sorted(rooted(c,p) for c in adj[p] if c!=q))+')'
    return min(rooted(c,None) for c in current)

if __name__=='__main__':
    examples()
    layer=[[]]
    for n in range(2,13):
        out={}
        for t in layer:
            for v in range(n-1):
                e=t+[(v,n-1)]
                out[key(n,e)]=e
        layer=list(out.values())
        print(n,len(layer),flush=True)
        for t in layer:
            if n>=3 and 5*n//11>3*n//7:
                a,b=values(graph(n,t))
                if 7*a>3*n:
                    print('TREE',n,t,a,b,flush=True)
                    raise SystemExit

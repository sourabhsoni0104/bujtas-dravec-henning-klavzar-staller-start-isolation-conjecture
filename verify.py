"""Recompute the finite examples in PROOF.md using only Python's standard library."""

from functools import lru_cache


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def cycle(vertices):
    return list(zip(vertices, vertices[1:] + vertices[:1]))


def triangle_block(hub):
    """Two private triangles joined to a hub, as in Proposition 5.2."""
    edges = []
    for first in (hub + 1, hub + 4):
        edges.extend(cycle([first, first + 1, first + 2]))
        edges.append((hub, first))
    return edges


def family(k):
    # 0..5 form the six-cycle. 6=a, 7=b, 8=z form the opening triangle.
    edges = cycle(list(range(6))) + cycle([6, 7, 8]) + [(0, 6)]
    previous = 7
    for i in range(k):
        hub = 9 + 7 * i
        edges.append((previous, hub))
        edges.extend(triangle_block(hub))
        previous = hub
    return 9 + 7 * k, edges


def neighborhoods(n, edges):
    closed = [{v} for v in range(n)]
    for u, v in edges:
        require(0 <= u < n and 0 <= v < n and u != v, 'invalid edge')
        require(v not in closed[u], 'duplicate edge')
        closed[u].add(v)
        closed[v].add(u)
    return closed


def edge_solver(n, edges):
    """Minimax on surviving edges. Return optimal (D-start, S-start) lengths."""
    closed = neighborhoods(n, edges)
    # Selecting v removes every residual edge with an endpoint in N[v].
    hits = {sum(1 << i for i, (a, b) in enumerate(edges)
                if a in hood or b in hood) for hood in closed}

    @lru_cache(maxsize=None)
    def values(remaining):
        if not remaining:
            return 0, 0
        children = {remaining & ~hit for hit in hits if remaining & hit}
        require(children, 'a surviving edge must admit a legal move')
        next_values = [values(child) for child in children]
        return (1 + min(staller for _, staller in next_values),
                1 + max(dominator for dominator, _ in next_values))

    result = values((1 << len(edges)) - 1)
    values.cache_clear()
    return result


def literal_nine_vertex_game():
    """Independently apply the rules to played vertex sets on the small graph."""
    vertices = frozenset('abcdefxyz')
    # The six-cycle is abcdef; triangle xyz meets it only by the edge ax.
    edges = [frozenset(pair) for pair in ('ab', 'bc', 'cd', 'de', 'ef', 'fa',
                                         'xy', 'yz', 'zx', 'ax')]

    @lru_cache(maxsize=None)
    def lengths(played):
        dominated = set(played)
        for edge in edges:
            if edge & played:
                dominated.update(edge)
        residual = [edge for edge in edges if edge.isdisjoint(dominated)]
        if not residual:
            return 0, 0
        endpoints = set().union(*residual)
        children = []
        for v in vertices - played:
            neighbors = {v}.union(*(edge for edge in edges if v in edge))
            if neighbors & endpoints:
                children.append(lengths(played | {v}))
        return (1 + min(s for _, s in children),
                1 + max(d for d, _ in children))

    require(lengths(frozenset()) == (3, 4), 'literal game differs at the root')
    require(lengths(frozenset('z'))[0] == 3, 'prescribed opening failed')


def verify():
    # Reproduce source examples before testing the construction.
    for n, expected in [(6, (3, 2)), (7, (3, 2)), (10, (4, 4)), (11, (5, 4))]:
        require(edge_solver(n, cycle(list(range(n)))) == expected, f'cycle {n}')
    for n, expected in [(4, (1, 2)), (7, (3, 3)), (8, (3, 3))]:
        require(edge_solver(n, [(i, i + 1) for i in range(n - 1)]) == expected,
                f'path {n}')
    for k in (1, 2, 3):
        edges = [(7*i, 7*(i+1)) for i in range(k-1)]
        for i in range(k):
            edges.extend(triangle_block(7*i))
        require(edge_solver(7*k, edges) == (3*k, 3*k), 'Proposition 5.2')
    print('Source examples passed for cycles, paths and Proposition 5.2.')

    literal_nine_vertex_game()
    print('Direct vertex-set minimax confirmed the nine-vertex game and opening.')
    for k, expected in [(0, (3, 4)), (1, (6, 6)), (2, (9, 10)), (4, (15, 16))]:
        n, edges = family(k)
        closed = neighborhoods(n, edges)
        seen = {0}
        for _ in range(n):
            seen.update(set().union(*(closed[v] for v in seen)))
        require(len(seen) == n, 'family graph is disconnected')
        require(min(map(len, closed)) == 3, 'minimum degree differs from two')
        require(max(map(len, closed)) <= 5, 'maximum degree exceeds four')
        result = edge_solver(n, edges)
        require(result == expected, f'G_{k} expected {expected}, found {result}')
        if k % 2 == 0:
            require(result[1] >= 3*k + 4 and 7*result[1] > 3*n, 'lower bound')
        print(f'G_{k}: order {n}, D-start {result[0]}, S-start {result[1]}')
    print('All exact checks passed.')


if __name__ == '__main__':
    verify()

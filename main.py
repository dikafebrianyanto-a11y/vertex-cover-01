"""Exact minimum vertex cover size for a batch of small graphs.

Strategy, per graph:
  * split into connected components (covers add up over components);
  * a bipartite component is settled by Koenig's theorem: the size of a
    maximum matching, found with plain augmenting paths;
  * any other component goes through its complement: a minimum vertex
    cover is the complement of a maximum independent set, and a maximum
    independent set of G is a maximum clique of the complement of G.
    That clique is found with a Tomita-style branch and bound over
    integer bitsets, pruned by a greedy colouring bound.

Input : the only file in /input, named <id>.in
Output: /output/<id>.out, one integer per graph.
"""

import os
import sys

sys.setrecursionlimit(10000)


def components(adj, n):
    """Yield (vertex list, is_bipartite, colour dict) per component."""
    seen = [False] * n
    for start in range(n):
        if seen[start] or adj[start] == 0:
            seen[start] = True
            continue
        comp = []
        colour = {start: 0}
        stack = [start]
        seen[start] = True
        bipartite = True
        while stack:
            v = stack.pop()
            comp.append(v)
            nbrs = adj[v]
            while nbrs:
                low = nbrs & -nbrs
                u = low.bit_length() - 1
                nbrs ^= low
                if u not in colour:
                    colour[u] = colour[v] ^ 1
                    seen[u] = True
                    stack.append(u)
                elif colour[u] == colour[v]:
                    bipartite = False
        yield comp, bipartite, colour


def matching_size(adj, comp, colour):
    """Maximum bipartite matching (Kuhn's algorithm); N <= 40."""
    match_to = {}

    def augment(v, visited):
        nbrs = adj[v]
        while nbrs:
            low = nbrs & -nbrs
            u = low.bit_length() - 1
            nbrs ^= low
            if u in visited:
                continue
            visited.add(u)
            if u not in match_to or augment(match_to[u], visited):
                match_to[u] = v
                return True
        return False

    size = 0
    # Low-degree left vertices first: fewer failed augmentations.
    left = sorted((v for v in comp if colour[v] == 0),
                  key=lambda v: adj[v].bit_count())
    for v in left:
        if augment(v, set()):
            size += 1
    return size


def greedy_clique(cadj, k):
    """A quick lower bound on the clique number, from a few starts."""
    best = 0
    order = sorted(range(k), key=lambda v: -cadj[v].bit_count())
    for start in order[:4]:
        cand = cadj[start]
        size = 1
        while cand:
            # Take the candidate keeping the most candidates alive.
            pick, pick_score = -1, -1
            rest = cand
            while rest:
                low = rest & -rest
                v = low.bit_length() - 1
                rest ^= low
                score = (cand & cadj[v]).bit_count()
                if score > pick_score:
                    pick, pick_score = v, score
            size += 1
            cand &= cadj[pick]
        if size > best:
            best = size
    return best


def max_clique(cadj, k):
    """Exact clique number; cadj is a list of bitsets over range(k)."""
    best = greedy_clique(cadj, k)

    def expand(depth, cand):
        nonlocal best
        # Greedy colouring of cand, colours non-decreasing in `order`,
        # so scanning from the end prunes on the colour bound.
        order = []
        colours = []
        add_v = order.append
        add_c = colours.append
        colour = 0
        rest = cand
        while rest:
            colour += 1
            avail = rest
            while avail:
                low = avail & -avail
                v = low.bit_length() - 1
                add_v(v)
                add_c(colour)
                rest ^= low
                avail &= ~low
                avail &= ~cadj[v]
        for i in range(len(order) - 1, -1, -1):
            if depth + colours[i] <= best:
                return
            v = order[i]
            new_cand = cand & cadj[v]
            if new_cand:
                expand(depth + 1, new_cand)
            elif depth + 1 > best:
                best = depth + 1
            cand &= ~(1 << v)

    expand(0, (1 << k) - 1)
    return best


def cover_size(adj, n):
    total = 0
    for comp, bipartite, colour in components(adj, n):
        if len(comp) == 2:
            total += 1
        elif bipartite:
            total += matching_size(adj, comp, colour)
        else:
            # Remap to 0..k-1, highest degree last so the colouring
            # scan meets the most constrained vertices first.
            comp.sort(key=lambda v: adj[v].bit_count())
            index = {v: i for i, v in enumerate(comp)}
            k = len(comp)
            full = (1 << k) - 1
            cadj = [0] * k
            for v in comp:
                nbrs = adj[v]
                mapped = 0
                while nbrs:
                    low = nbrs & -nbrs
                    u = low.bit_length() - 1
                    nbrs ^= low
                    if u in index:
                        mapped |= 1 << index[u]
                cadj[index[v]] = full & ~mapped & ~(1 << index[v])
            total += k - max_clique(cadj, k)
    return total


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    answers = []
    for _ in range(nums[0]):
        n, m = nums[pos], nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u, v = nums[pos], nums[pos + 1]
            pos += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        answers.append(str(cover_size(adj, n)))
    return "\n".join(answers) + "\n"


def main():
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_name), "w") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()

"""Minimum spanning tree solver: Kruskal + union-find.

Reads the single graph in /input/<id>.in and writes the exact MST total
weight (or -1 when the graph is disconnected) to /output/<id>.out.

Python 3.13, standard library only. Exact integer arithmetic throughout:
weights go up to 2**62 - 1 and the answer can pass 2**63, so no floats.

Speed notes: the input is parsed with one C-level split + map(int, ...);
edges are never materialised as tuples -- only their indices are sorted by
weight (key = ws.__getitem__, all in C) and the union-find loop works off
the three flat lists. Union-find uses iterative path halving and union by
rank, so a long chain never recurses.
"""

import os


def main():
    name = None
    for f in os.listdir("/input"):
        if f.endswith(".in"):
            name = f
            break
    if name is None:
        raise SystemExit("no .in file in /input")

    with open("/input/" + name, "rb") as fh:
        data = fh.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]

    # Edge indices lightest first. The sort is stable, so equal weights
    # keep file order; any tie order gives the same MST total anyway.
    order = sorted(range(len(ws)), key=ws.__getitem__)

    parent = list(range(n))
    rank = bytearray(n)
    total = 0
    taken = 0
    need = n - 1

    for i in order:
        u = us[i]
        v = vs[i]
        if u == v:
            continue  # a loop can never join the tree
        a = u
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        b = v
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        if a != b:
            if rank[a] < rank[b]:
                a, b = b, a
            parent[b] = a
            if rank[a] == rank[b]:
                rank[a] += 1
            total += ws[i]
            taken += 1
            if taken == need:
                break

    ans = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write(str(ans) + "\n")


main()

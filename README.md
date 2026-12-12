# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/aangerk/mst-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/aangerk/mst-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total weight for one weighted undirected graph.
Reads `/input/<id>.in`, writes the answer to `/output/<id>.out`.
See the bounty: https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa

Input: first line `n m`; then `m` lines `u v w` (0-based vertices,
`0 <= w < 2^62`). Output: one line — the MST total weight, or `-1` when
the graph is not connected. A single vertex with no edges answers `0`.
The answer can exceed 2^63 and is written in full.

## Algorithm

Kruskal, O(m log m): sort the edges by weight, then take each edge that
joins two different components (union-find with iterative path halving
and union by rank). Loops are skipped, repeated edges and equal weights
are handled naturally, and the run stops as soon as `n - 1` edges are
taken. If fewer are taken, the graph is disconnected and the answer
is `-1`.

Speed: the input is parsed with one C-level `split` + `map(int, ...)`;
edges are never built as tuples — only their indices are sorted by
weight (`key = ws.__getitem__`, all in C) and the union-find loop works
off three flat lists, so the hot path stays tight.

## The program (`main.py`)

```python
nums = list(map(int, data.split()))
n = nums[0]
us = nums[2::3]; vs = nums[3::3]; ws = nums[4::3]
order = sorted(range(len(ws)), key=ws.__getitem__)
# ... Kruskal over `order` with path-halving union-find ...
```

## Run

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## Tests

- Kit public examples: all 7 pass (`ex1-brief` 6, `ex2-brief` -1,
  `ex3-brief` 7, `ex4-one-vertex` 0, `ex6-no-edges` -1,
  `ex5-edges` 13844065254536904701, `p1-practice`
  16852277187083699135348).
- Brute-force cross-check (Prim, independent implementation): 500
  random small graphs, 0 mismatches (edge cases: single vertex,
  no edges, loops, repeated edges, all-equal weights, weights 0 and
  2^62 - 1, disconnected graphs).
- Determinism: two runs on `p1-practice` byte-identical.
- Timing (local, Python 3.12, noisy shared VM, wall clock including
  interpreter start): practice test (17,600 vertices, 50,600 edges)
  ~0.27s; synthetic worst case (50,000 vertices, 100,000 edges,
  disconnected, full scan) ~0.27s; dense synthetic case (390 vertices,
  77,865 edges) ~0.12s — all well inside the 1.05–1.28s hidden-test
  caps, and the compute itself (parse + sort + Kruskal) is roughly
  half of those wall times.

## License

MIT — see LICENSE.

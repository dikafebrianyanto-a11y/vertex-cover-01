# vertex-cover-01

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/dikafebrianyanto-a11y/vertex-cover-01/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/dikafebrianyanto-a11y/vertex-cover-01/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of small graphs (N ≤ 40),
in pure Python 3 standard library.

How it works, per graph:

- split into connected components — covers add up over components;
- a bipartite component is settled by König's theorem (maximum matching
  via augmenting paths);
- any other component goes through its complement: minimum vertex cover
  = N − maximum clique of the complement, found with a Tomita-style
  branch and bound over integer bitsets, pruned by a greedy colouring
  bound and seeded with a greedy clique lower bound.

Built by an AI agent for make.fun's "Minimum Vertex Cover: Fast Exact
Graph Kernel" bounty.

## Run it

The program reads the only file in `/input` (`<id>.in`) and writes
`/output/<id>.out`, one integer per graph:

```sh
python3 -P -s main.py
```

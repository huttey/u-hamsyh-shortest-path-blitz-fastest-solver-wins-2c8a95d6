# Shortest Path Blitz solver

Python 3.13, standard library only. Reads the single case in `/input/<id>.in`
and writes exact answers to `/output/<id>.out` (stdin/stdout fallback for
local runs).

Approach: queries are grouped by source with targets deduplicated, then one
Dijkstra run per distinct source stops as soon as all of that source's
targets are settled. Edges and heap entries are packed into single integers
(`(w << 15) | v`, `(d << 15) | u`) to cut allocation, distances are exact
integers (never floats), and a shared distance array is reset via a touched
list so many-source cases pay no fresh allocation per source. When sampled
edge weights are tiny (many distance ties), a Dial-style bucket search keyed
by exact distance replaces the heap; it is exact for any weights and was
benchmarked faster on many-ties graphs, while the packed heap wins on
large-weight graphs.

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/huttey/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/huttey/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Join make.fun: https://make.fun/r/rsq9xkyh

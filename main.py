from heapq import heappop, heappush
from os import listdir


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    ans = ["-1"] * q
    base = 3 + 3 * m
    # Group queries by source, deduplicating targets; remember every index
    # a (source, target) pair must fill.
    groups = {}
    nontrivial = False
    for i, (s, t) in enumerate(zip(nums[base::2], nums[base + 1::2])):
        if s == t:
            ans[i] = "0"
        else:
            nontrivial = True
            g = groups.get(s)
            if g is None:
                groups[s] = {t: [i]}
            else:
                lst = g.get(t)
                if lst is None:
                    g[t] = [i]
                else:
                    lst.append(i)
    if not nontrivial or m == 0:
        return "\n".join(ans) + "\n"
    # Packed edges: one int (w << 15) | v per edge (n <= 25000 < 2**15).
    # Building and scanning packed ints beat (v, w) tuples in benchmarks.
    weights = nums[5:base:3]
    adj = [[] for _ in range(n)]
    for u, v, w in zip(nums[3:base:3], nums[4:base:3], weights):
        if u != v:  # a self-loop can never shorten a path (w >= 0)
            adj[u].append((w << 15) | v)
    # Bucket search (below) is exact for any weights; it is only faster
    # when weights are tiny and many nodes share a distance, so a strided
    # sample of the weights picks the path. A missed large weight costs
    # speed at most, never correctness.
    bucket_mode = max(weights[::32]) <= 64
    inf = 1 << 62
    dist = [inf] * n
    is_target = bytearray(n)
    push = heappush
    pop = heappop
    for s, targets in groups.items():
        for t in targets:
            is_target[t] = 1
        remaining = len(targets)
        touched = [s]
        dist[s] = 0
        if bucket_mode:
            # Dial-style buckets keyed by exact distance, with a heap over
            # the distinct distances present. Zero-weight relaxations join
            # the bucket being scanned; stale entries are skipped by the
            # dist check. Stops once every target is settled.
            buckets = {0: [s]}
            heap = [0]
            done = False
            while heap and not done:
                d = pop(heap)
                bucket = buckets.pop(d, None)
                if bucket is None:
                    continue
                i = 0
                while i < len(bucket):
                    u = bucket[i]
                    i += 1
                    if dist[u] != d:
                        continue
                    if is_target[u]:
                        remaining -= 1
                        if remaining == 0:
                            done = True
                            break
                    for e in adj[u]:
                        v = e & 32767
                        nd = d + (e >> 15)
                        if nd < dist[v]:
                            if dist[v] == inf:
                                touched.append(v)
                            dist[v] = nd
                            if nd == d:
                                bucket.append(v)
                            else:
                                b = buckets.get(nd)
                                if b is None:
                                    buckets[nd] = [v]
                                    push(heap, nd)
                                else:
                                    b.append(v)
        else:
            # Packed heap keys (d << 15) | u: one int per entry instead of
            # a (d, u) tuple. Stops once every target is settled.
            heap = [s]
            while heap:
                key = pop(heap)
                u = key & 32767
                d = key >> 15
                if d != dist[u]:
                    continue
                if is_target[u]:
                    remaining -= 1
                    if remaining == 0:
                        break
                for e in adj[u]:
                    v = e & 32767
                    nd = d + (e >> 15)
                    if nd < dist[v]:
                        if dist[v] == inf:
                            touched.append(v)
                        dist[v] = nd
                        push(heap, (nd << 15) | v)
        for t, idxs in targets.items():
            is_target[t] = 0
            dv = dist[t]
            if dv != inf:
                text = str(dv)
                for i in idxs:
                    ans[i] = text
        for v in touched:
            dist[v] = inf
    return "\n".join(ans) + "\n"


def main():
    try:
        names = [name for name in listdir("/input") if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out = solve(data)
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(out)
    else:
        from sys import stdin, stdout

        stdout.write(solve(stdin.buffer.read()))


main()

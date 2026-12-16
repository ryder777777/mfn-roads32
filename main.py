#!/usr/bin/env python3
"""Fast multi-source Dijkstra: reachable count + distance sum per map."""

import os
import heapq


def solve():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        in_files = sorted(f for f in os.listdir(input_dir) if f.endswith(".in"))
    except FileNotFoundError:
        return
    os.makedirs(output_dir, exist_ok=True)

    for in_fn in in_files:
        with open(os.path.join(input_dir, in_fn), "rb") as f:
            data = f.read()
        nums = list(map(int, data.split()))
        pos = 0
        T = nums[pos]; pos += 1
        out = []
        for _ in range(T):
            N = nums[pos]; M = nums[pos + 1]; S = nums[pos + 2]; pos += 3
            hubs = nums[pos:pos + S]; pos += S
            # edges: three parallel slices
            edges = nums[pos:pos + 3 * M]; pos += 3 * M
            # Build CSR adjacency by counting outgoing edges, then placing
            # each edge into its source vertex's contiguous destination slice.
            out_deg = [0] * N
            for i in range(M):
                out_deg[edges[3 * i]] += 1
            offsets = [0] * (N + 1)
            for i in range(N):
                offsets[i + 1] = offsets[i] + out_deg[i]
            cursor = offsets[:]  # copy for placement
            dst = [0] * M
            weight = [0] * M
            for i in range(M):
                u = edges[3 * i]
                p = cursor[u]
                dst[p] = edges[3 * i + 1]
                weight[p] = edges[3 * i + 2]
                cursor[u] = p + 1

            INF = 1 << 62
            dist = [INF] * N
            visited = [False] * N
            heap = [(0, h) for h in hubs]
            for h in hubs:
                dist[h] = 0
            heapq.heapify(heap)
            off = offsets
            dstd = dst
            wgts = weight
            heappush = heapq.heappush
            heappop = heapq.heappop
            app = out.append
            cnt = 0
            total = 0
            while heap:
                d, u = heappop(heap)
                if visited[u]:
                    continue
                visited[u] = True
                cnt += 1
                total += d
                p = off[u]
                pe = off[u + 1]
                while p < pe:
                    v = dstd[p]
                    if not visited[v]:
                        nd = d + wgts[p]
                        if nd < dist[v]:
                            dist[v] = nd
                            heappush(heap, (nd, v))
                    p += 1
            app(str(cnt) + " " + str(total))
        with open(os.path.join(output_dir, in_fn[:-3] + ".out"), "w") as f:
            f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    solve()


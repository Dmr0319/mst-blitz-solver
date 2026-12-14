"""MST Blitz: Kruskal with union-find, -1 when the graph is disconnected."""
import sys, os, glob


def solve(data):
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return ""
    n, m = nums[0], nums[1]
    edges = []
    it = iter(nums[2:2 + 3 * m])
    for u, v, w in zip(it, it, it):
        edges.append((w, u, v))
    edges.sort()
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total = 0
    used = 0
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            if rank[ru] < rank[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            if rank[ru] == rank[rv]:
                rank[ru] += 1
            total += w
            used += 1
            if used == n - 1:
                break
    return str(total if used == max(0, n - 1) else -1) + "\n"


def main():
    ins = sorted(glob.glob("/input/*.in"))
    if ins:
        os.makedirs("/output", exist_ok=True)
        for p in ins:
            o = "/output/" + os.path.basename(p)[:-3] + ".out"
            with open(p) as f:
                result = solve(f.read())
            with open(o, "w") as f:
                f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read().decode()))


if __name__ == "__main__":
    main()

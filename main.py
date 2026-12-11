import os

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = os.listdir(in_dir)[0]
    with open(in_dir + '/' + name, 'rb') as f:
        data = f.read().split()
    it = iter(map(int, data))
    n = next(it)
    m = next(it)
    need = n - 1
    if m < need:
        ans = '-1'
    else:
        edges = [(w, u, v) for u, v, w in zip(it, it, it)]
        if need == 0:
            ans = '0'
        else:
            edges.sort()
            parent = list(range(n))
            size = [1] * n
            total = 0
            taken = 0
            for w, u, v in edges:
                while parent[u] != u:
                    parent[u] = parent[parent[u]]
                    u = parent[u]
                ru = u
                while parent[v] != v:
                    parent[v] = parent[parent[v]]
                    v = parent[v]
                if ru == v:
                    continue
                if size[ru] < size[v]:
                    ru, v = v, ru
                parent[v] = ru
                size[ru] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break
            ans = str(total) if taken == need else '-1'
    with open(out_dir + '/' + name[:-3] + '.out', 'w') as f:
        f.write(ans)

main()

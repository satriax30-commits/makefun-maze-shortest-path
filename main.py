import os
import sys


def solve_maze(rows):
    R = len(rows)
    C = len(rows[0])
    W = C + 2
    n = (R + 2) * W
    grid = bytearray(b"#") * n
    s = -1
    e = -1
    for r in range(R):
        row = rows[r]
        base = (r + 1) * W + 1
        grid[base:base + C] = row
        i = row.find(b"S")
        if i >= 0:
            s = base + i
        i = row.find(b"E")
        if i >= 0:
            e = base + i
    ds = [-1] * n
    de = [-1] * n
    ds[s] = 0
    de[e] = 0
    fs = [s]
    fe = [e]
    d_s = 0
    d_e = 0
    while fs and fe:
        if len(fs) <= len(fe):
            nxt = []
            nd = d_s + 1
            for u in fs:
                for v in (u - 1, u + 1, u - W, u + W):
                    if de[v] >= 0:
                        return nd + de[v]
                    if grid[v] != 35 and ds[v] < 0:
                        ds[v] = nd
                        nxt.append(v)
            fs = nxt
            d_s = nd
        else:
            nxt = []
            nd = d_e + 1
            for u in fe:
                for v in (u - 1, u + 1, u - W, u + W):
                    if ds[v] >= 0:
                        return nd + ds[v]
                    if grid[v] != 35 and de[v] < 0:
                        de[v] = nd
                        nxt.append(v)
            fe = nxt
            d_e = nd
    return -1


def main(argv):
    if len(argv) >= 3:
        in_path, out_path = argv[1], argv[2]
    else:
        in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        names = [f for f in os.listdir(in_dir)
                 if os.path.isfile(os.path.join(in_dir, f))]
        names.sort()
        name = names[0]
        in_path = os.path.join(in_dir, name)
        out_path = os.path.join(out_dir, name)
    with open(in_path, "rb") as f:
        data = f.read()
    out_lines = []
    # Mazes separated by exactly one empty line.
    for chunk in data.split(b"\n\n"):
        if not chunk.strip():
            continue
        rows = chunk.split(b"\n")
        if rows and rows[-1] == b"":
            rows.pop()
        out_lines.append(str(solve_maze(rows)).encode())
    with open(out_path, "wb") as f:
        f.write(b"\n".join(out_lines))
        if out_lines:
            f.write(b"\n")


if __name__ == "__main__":
    main(sys.argv)

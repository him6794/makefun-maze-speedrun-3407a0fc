#!/usr/bin/env python3
"""Maze shortest path (batch): bidirectional BFS, positions as ints.

Each run reads one file (T, then per maze R C and R grid lines) and
writes one distance line per maze (-1 when unreachable). Expands the
smaller frontier each round. Stdlib only.
"""
import os
import sys


def shortest(grid, R, C, start, goal):
    if start == goal:
        return 0
    W = C + 2
    flat = bytearray(b'#' * (W * (R + 2)))
    for r, row in enumerate(grid):
        flat[(r + 1) * W + 1:(r + 1) * W + 1 + C] = row[:C]
    start = (start // C + 1) * W + 1 + (start % C)
    goal = (goal // C + 1) * W + 1 + (goal % C)
    seen_a = bytearray(W * (R + 2))
    seen_b = bytearray(W * (R + 2))
    seen_a[start] = 1
    seen_b[goal] = 1
    front_a = [start]
    front_b = [goal]
    da = db = 0
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            da += 1
            nxt = []
            ap = nxt.append
            for p in front_a:
                q = p - W
                if not seen_a[q] and flat[q] != 35:
                    if seen_b[q]: return da + db
                    seen_a[q] = 1; ap(q)
                q = p + W
                if not seen_a[q] and flat[q] != 35:
                    if seen_b[q]: return da + db
                    seen_a[q] = 1; ap(q)
                q = p - 1
                if not seen_a[q] and flat[q] != 35:
                    if seen_b[q]: return da + db
                    seen_a[q] = 1; ap(q)
                q = p + 1
                if not seen_a[q] and flat[q] != 35:
                    if seen_b[q]: return da + db
                    seen_a[q] = 1; ap(q)
            front_a = nxt
        else:
            db += 1
            nxt = []
            ap = nxt.append
            for p in front_b:
                q = p - W
                if not seen_b[q] and flat[q] != 35:
                    if seen_a[q]: return da + db
                    seen_b[q] = 1; ap(q)
                q = p + W
                if not seen_b[q] and flat[q] != 35:
                    if seen_a[q]: return da + db
                    seen_b[q] = 1; ap(q)
                q = p - 1
                if not seen_b[q] and flat[q] != 35:
                    if seen_a[q]: return da + db
                    seen_b[q] = 1; ap(q)
                q = p + 1
                if not seen_b[q] and flat[q] != 35:
                    if seen_a[q]: return da + db
                    seen_b[q] = 1; ap(q)
            front_b = nxt
    return -1


def solve_bytes(data):
    lines = data.split(b'\n')
    pos = 0
    while pos < len(lines) and not lines[pos].strip():
        pos += 1
    t = int(lines[pos])
    pos += 1
    out = []
    for _ in range(t):
        while pos < len(lines) and not lines[pos].strip():
            pos += 1
        R, C = map(int, lines[pos].split())
        pos += 1
        grid = lines[pos:pos + R]
        pos += R
        start = goal = None
        for r, row in enumerate(grid):
            s = row.find(b'S')
            if s >= 0:
                start = r * C + s
            g = row.find(b'G')
            if g >= 0:
                goal = r * C + g
        out.append(str(shortest(grid, R, C, start, goal)))
    return '\n'.join(out) + ('\n' if out else '')


def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    if os.path.isdir(in_dir):
        for name in sorted(x for x in os.listdir(in_dir) if x.endswith('.in')):
            with open(os.path.join(in_dir, name), 'rb') as fh:
                data = fh.read()
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as fh:
                fh.write(solve_bytes(data))
        return
    sys.stdout.write(solve_bytes(sys.stdin.buffer.read()))


if __name__ == '__main__':
    main()

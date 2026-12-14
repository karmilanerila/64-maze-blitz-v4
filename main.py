import os
import sys

# Translation table: wall '#' becomes the bit character '0', every other
# cell character ('.', 'S', 'E') becomes '1'.  Feeding the translated
# bytes to int(..., 2) builds a whole-grid bitmask in C speed, with the
# first cell as the most significant bit.
_TABLE = bytes(48 if i == 35 else 49 for i in range(256))
_MASKS = {}


def _edge_masks(rows, cols):
    key = (rows, cols)
    got = _MASKS.get(key)
    if got is None:
        left = int((b"1" + b"0" * (cols - 1)) * rows, 2)
        right = int((b"0" * (cols - 1) + b"1") * rows, 2)
        full = (1 << (rows * cols)) - 1
        got = (full ^ left, full ^ right)
        _MASKS[key] = got
    return got


def _bit_bfs(grid, rows, cols):
    """Layer-by-layer BFS where one Python big-int holds the frontier.

    Bit position of cell index i (row-major) is rows*cols-1-i, so moving
    right is a right shift, moving left a left shift, moving down a right
    shift by cols and moving up a left shift by cols.  Edge masks stop a
    sideways step from wrapping into the neighbouring row.
    """
    total = rows * cols
    open_mask = int(grid.translate(_TABLE), 2)
    not_left, not_right = _edge_masks(rows, cols)
    front = 1 << (total - 1 - grid.find(83))   # 'S'
    target = 1 << (total - 1 - grid.find(69))  # 'E'
    seen = front
    dist = 0
    while front:
        if front & target:
            return dist
        front = (((front & not_right) >> 1) | ((front & not_left) << 1)
                 | (front >> cols) | (front << cols)) & open_mask & ~seen
        seen |= front
        dist += 1
    return -1


def _plain_bfs(rows_list, rows, cols):
    """Bidirectional BFS on a wall-padded flat grid.

    Used for corridor mazes (perfect / braided / serpentine), where the
    frontier stays tiny and visiting cells one by one beats expanding a
    whole-grid bitmask for thousands of layers.  The smaller frontier is
    expanded each round; a meeting candidate is only accepted once the
    two frontier depths prove no shorter meeting exists.
    """
    width = cols + 2
    wall_row = b"#" * width
    padded = bytearray(wall_row)
    for line in rows_list:
        padded += b"#"
        padded += line
        padded += b"#"
    padded += wall_row
    start = padded.find(83)
    goal = padded.find(69)
    # One signed distance array: the S side stores depth+1, the E side
    # stores -(depth+1), and 0 means unvisited.  A neighbour carrying the
    # opposite sign is a meeting point of the two searches.
    dist = [0] * len(padded)
    dist[start] = 1
    dist[goal] = -1
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    best = -1
    while front_a and front_b:
        if best >= 0 and depth_a + depth_b >= best:
            break
        if len(front_a) <= len(front_b):
            nxt = []
            nd = depth_a + 1
            mark = nd + 1
            for cell in front_a:
                for nb in (cell + 1, cell - 1, cell + width, cell - width):
                    seen = dist[nb]
                    if seen <= 0 and padded[nb] != 35:
                        if seen < 0:
                            cand = nd - seen - 1
                            if best < 0 or cand < best:
                                best = cand
                        dist[nb] = mark
                        nxt.append(nb)
            front_a = nxt
            depth_a = nd
        else:
            nxt = []
            nd = depth_b + 1
            mark = -nd - 1
            for cell in front_b:
                for nb in (cell + 1, cell - 1, cell + width, cell - width):
                    seen = dist[nb]
                    if seen >= 0 and padded[nb] != 35:
                        if seen > 0:
                            cand = nd + seen - 1
                            if best < 0 or cand < best:
                                best = cand
                        dist[nb] = mark
                        nxt.append(nb)
            front_b = nxt
            depth_b = nd
    return best


def solve(data):
    tokens = data.split()
    if not tokens:
        return b""
    count = int(tokens[0])
    pos = 1
    answers = []
    for _ in range(count):
        rows = int(tokens[pos])
        cols = int(tokens[pos + 1])
        pos += 2
        lines = tokens[pos:pos + rows]
        pos += rows
        grid = b"".join(lines)
        cells = rows * cols
        walls = grid.count(35)
        # Open grids have a short diameter, so whole-grid bit layers win.
        # Corridor grids are about half wall with a very long diameter,
        # so cell-by-cell bidirectional search wins there.
        if cells >= 400 and walls * 100 <= cells * 44:
            answers.append(str(_bit_bfs(grid, rows, cols)))
        else:
            answers.append(str(_plain_bfs(lines, rows, cols)))
    return ("\n".join(answers) + "\n").encode()


def main():
    try:
        names = [n for n in os.listdir("/input") if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open("/input/" + name, "rb") as fh:
                result = solve(fh.read())
            with open("/output/" + name[:-3] + ".out", "wb") as fh:
                fh.write(result)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()

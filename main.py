import os
import glob
from collections import deque

IN = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
OUT = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
path = glob.glob(IN + '/*')[0]
w = open(path).read().split()
i = 1
answers = []
for _ in range(int(w[0])):
    r = int(w[i])
    c = int(w[i + 1])
    g = [list(row) for row in w[i + 2:i + 2 + r]]
    i += 2 + r
    start = [(x, y.index('S')) for x, y in enumerate(g) if 'S' in y][0]
    q = deque([(start, 0)])
    best = -1
    while q and best < 0:
        (x, y), n = q.popleft()
        for X, Y in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= X < r and 0 <= Y < c and g[X][Y] in '.E':
                if g[X][Y] == 'E':
                    best = n + 1
                    break
                else:
                    g[X][Y] = '#'
                    q.append(((X, Y), n + 1))
    answers.append(best)
name = os.path.basename(path)
open(os.path.join(OUT, name[:-3] + '.out'), 'w').write('\n'.join(map(str, answers)) + '\n')

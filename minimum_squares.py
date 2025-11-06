import math
import numpy as np
import numpy.typing as npt

def get_rects_from_splits(splits: npt.ArrayLike) -> list:
    n, m = splits.shape
    rects = [(0, 0, m, n)]

    def get_rects(rects: list) -> list:
        new_rects = []
        done = True
        for rect in rects:
            x, y = rect[0], rect[1]
            i, j = int(rect[3]), int(rect[2])

            if i == j:
                new_rects.append(rect)
            else:
                splt = splits[i-1, j-1]
                if splt == 0:
                    if i < j:
                        for _ in range(int(j//i)):
                            new_rects.append((x, y, i, i))
                            x += i
                    else:
                        for k in range(int(i//j)):
                            new_rects.append((x, y, j, j))
                            y += j
                elif splt > 0:
                    new_rects.append((x, y, splt, i))
                    new_rects.append((x+splt, y, j-splt, i))
                else:
                    new_rects.append((x, y, j, -splt))
                    new_rects.append((x, y-splt, j, i+splt))
                done = False
        
        if done:
            return rects
        
        return get_rects(new_rects)
    return get_rects(rects)

# n*m の長方形を受け取り、(正方形の数の最小値, 正方形の座標・大きさのリスト)
def get_min(n: int, m: int) -> tuple[int, list]:
    if n > m:
        n, m = m, n
    
    G = math.gcd(n, m)
    n, m = n // G, m // G

    minimums = np.eye(n, m)  # i*j の長方形を埋める正方形の数の最小値
    splits = np.zeros((n, m))  # minimums を実現する分割位置 (自明な場合: 0, 縦分割: 正, 横分割: 負)

    minimums[:, 0] = np.arange(1, n+1)  # 自明な場合
    minimums[0, 1:] = np.arange(2, m+1)

    processing = 0
    total_iter = (n-1)*(m-1) - ((n-1)**2 - (n-1)) // 2 - (n-1)
    for i in range(2, n+1): # n-1
        for j in range(i+1, m+1): # m-i
            processing += 1
            print(f"\rProcessing: {processing/total_iter*100:.2f}%", end="", flush=True)
            g = math.gcd(i, j)
            if g > 1:  # 自明な場合
                minimums[i-1, j-1] = minimums[i//g-1, j//g-1]
                splits[i-1, j-1] = splits[i//g-1, j//g-1] * g
            elif i == 2:  # 自明な場合(一辺の長さが 2)
                minimums[i-1, j-1] = j // i + 2
                splits[i-1, j-1] = j - 1
            else:
                row = minimums[i-1, :j-1]
                col = minimums[:i-1, j-1]
                cand_v = row + row[::-1]
                cand_h = col + col[::-1]
                min_v, min_h =  cand_v.min(), cand_h.min()
                if min_v < min_h:
                    minimums[i-1, j-1] = min_v
                    splits[i-1, j-1] = cand_v.argmin() + 1
                else:
                    minimums[i-1, j-1] = min_h
                    splits[i-1, j-1] = - (cand_h.argmin() + 1)

            if j <= n:
                minimums[j-1, i-1] = minimums[i-1, j-1]
                splits[j-1, i-1] = - splits[i-1, j-1]
    print('')

    minimum = int(minimums[n-1, m-1])
    squares = [(x*G, y*G, l*G) for x, y, l, _ in get_rects_from_splits(splits)]
    
    return minimum, squares


if __name__ == '__main__':
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches
    import matplotlib.cm as cm

    X = 3140
    Y = 100

    if Y > X:
        X, Y = Y, X

    num, squares = get_min(X, Y)
    print(f'number: {num}')

    fig, ax = plt.subplots()
    ax.set_aspect('equal')

    unique_sizes = [s for _, _, s in squares]
    cmap = cm.get_cmap('tab20', len(unique_sizes))
    color_map = {size: cmap(i) for i, size in enumerate(unique_sizes)}

    for square in squares:
        x, y, size = square
        rect = patches.Rectangle(
            (x, y), size, size,
            facecolor=color_map[size],
            edgecolor='black'
        )
        ax.add_patch(rect)

    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)

    ax.set_xlim(0, X)
    ax.set_ylim(0, Y)
    plt.show()
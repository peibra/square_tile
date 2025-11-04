import math

def get_min(n: int, m: int) -> list[tuple]:
    if n > m:
        n, m = m, n
    
    G = math.gcd(n, m)
    n, m = n // G, m // G

    square_list = [
        [[(1, i*j)] for j in range(1, m+1)] for i in range(1, n+1)
    ]  # (一辺の長さ, 正方形の数)

    # 自明な場合
    for i in range(2, n+1):
        for j in range(i, m+1):
            if j % i == 0:
                square_list[i-1][j-1] = [(i, j // i)]
            elif i == 2 and j % 2 == 1:
                square_list[i-1][j-1] = [(i, j // i), (1, 2)]

            if j <= n:
                square_list[j-1][i-1] = square_list[i-1][j-1]
    
    for i in range(3, n+1):
        for j in range(i, m+1):
            g = math.gcd(i, j)
            if g > 1:  # 自明な場合
                square_list[i-1][j-1] = [
                    (x*g, y) for x, y in square_list[i//g-1][j//g-1]
                ]
            elif j % i != 0:
                min_squares = square_list[i-1][j-1]
                tot = sum(y for _, y in min_squares)
                for k in range(1, i):
                    update_squares = square_list[k-1][j-1] + square_list[i-k-1][j-1]
                    update_tot = sum(y for _, y in update_squares)
                    if update_tot < tot:
                        min_squares = update_squares
                        tot = update_tot
                for k in range(1, j):
                    update_squares = square_list[i-1][k-1] + square_list[i-1][j-k-1]
                    update_tot = sum(y for _, y in update_squares)
                    if update_tot < tot:
                        min_squares = update_squares
                        tot = update_tot
                
                square_list[i-1][j-1] = min_squares
            
            if j <= n:
                square_list[j-1][i-1] = square_list[i-1][j-1]

    return [(x*G, y) for x, y in square_list[n-1][m-1]]


if __name__ == '__main__':
    import matplotlib.pyplot as plt
    import matplotlib.patches as patches
    import matplotlib.cm as cm

    X_init = 1039#93
    Y_init = 331#02
    X_init = 10
    Y_init = 9

    X = X_init
    Y = Y_init

    squares = get_min(X, Y)

    fig, ax = plt.subplots()
    ax.set_aspect('equal')

    x, y = 0, 0

    unique_sizes = [s for s, _ in squares]
    cmap = cm.get_cmap('tab20', len(unique_sizes))
    color_map = {size: cmap(i) for i, size in enumerate(unique_sizes)}

    while len(squares) > 0:
        first_area = squares[0][0]**2 * squares[0][1]
        last_area = squares[-1][0]**2 * squares[-1][1]

        if first_area > last_area:
            largest = squares.pop(0)
        else:
            largest = squares.pop(-1)
        
        size, count = largest

        if size == X:
            for _ in range(count):
                rect = patches.Rectangle(
                    (x, y), size, size,
                    facecolor=color_map[size],
                    edgecolor='black'
                )
                ax.add_patch(rect)
                y += size
            Y = Y - size * count
        elif size * count == X:
            for _ in range(count):
                rect = patches.Rectangle(
                    (x, y), size, size,
                    facecolor=color_map[size],
                    edgecolor='black'
                )
                ax.add_patch(rect)
                x += size
            x = X_init - X
            y += size
            Y = Y - size
        elif size == Y:
            for _ in range(count):
                rect = patches.Rectangle(
                    (x, y), size, size,
                    facecolor=color_map[size],
                    edgecolor='black'
                )
                ax.add_patch(rect)
                x += size
            X = X - size * count
        elif size * count == Y:
            for _ in range(count):
                rect = patches.Rectangle(
                    (x, y), size, size,
                    facecolor=color_map[size],
                    edgecolor='black'
                )
                ax.add_patch(rect)
                y += size
            x += size
            y = Y_init - Y
            X = X - size
        else:
            print('失敗')
            break
    
    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)

    ax.set_xlim(0, X_init)
    ax.set_ylim(0, Y_init)
    plt.show()

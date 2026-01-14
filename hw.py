def count(maze, i, j, m, n):
    
    if i == m - 1 and j == n - 1:
        return 1
    
    if i >= m or j >= n or maze[i][j] == 0:
        return 0
    
    right = count(maze, i, j + 1, m, n)
    down = count(maze, i + 1, j, m, n)
    
    return right + down

maze = [[1, 1, 1, 1],
        [1, 1, 0, 1],
        [0, 1, 0, 1],
        [1, 1, 1, 1]]

m = len(maze)
n = len(maze[0])

print("Number of ways: ", count(maze, 0, 0, m, n))
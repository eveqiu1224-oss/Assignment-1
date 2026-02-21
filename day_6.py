with open('input/day_6.txt', 'r') as file_object:
    lines = file_object.read().strip().split('\n')

#part1
grid = [[0 for _ in range(1000)] for _ in range(1000)]

for line in lines:

    parts = line.replace("turn ", "").split()
    action = parts[0] # on, off, toggle
    start_x, start_y = map(int, parts[1].split(','))
    end_x, end_y = map(int, parts[3].split(','))

    for r in range(start_x, end_x + 1):
        for c in range(start_y, end_y + 1):
            if action == 'on':
                grid[r][c] = 1
            elif action == 'off':
                grid[r][c] = 0
            elif action == 'toggle':
                grid[r][c] = 1 - grid[r][c]

total_on = sum(sum(row) for row in grid)
print(f"点亮的灯数: {total_on}")

#part2
grid_brightness = [[0 for _ in range(1000)] for _ in range(1000)]

for line in lines:
    parts = line.replace("turn ", "").split()
    action = parts[0]
    start_x, start_y = map(int, parts[1].split(','))
    end_x, end_y = map(int, parts[3].split(','))

    for x in range(start_x, end_x + 1):
        for y in range(start_y, end_y + 1):
            if action == 'on':
                grid_brightness[x][y] += 1
            elif action == 'off':
                grid_brightness[x][y] = max(0, grid_brightness[x][y] - 1)
            elif action == 'toggle':
                grid_brightness[x][y] += 2

total_brightness = sum(sum(row) for row in grid_brightness)
print(f"总亮度: {total_brightness}")
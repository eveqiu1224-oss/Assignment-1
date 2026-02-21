with open('input/day_3.txt', 'r') as file_object:
 input_text = file_object.read().strip()

#part1
x = 0
y = 0
visited_houses = {(0,0)}

for move in input_text:
    if move == '^':
        y += 1
    elif move == 'v':
        y -= 1
    elif move == '>':
        x += 1
    elif move == '<':
        x -= 1
    visited_houses.add((x, y))

print(f"至少收到一份礼物的房子数: {len(visited_houses)}")

#part2
def visited(z):
    a, b = 0, 0
    houses = {(0, 0)}
    for m in z:
        if m == '^':
            b += 1
        elif m == 'v':
            b -= 1
        elif m == '>':
            a += 1
        elif m == '<':
            a -= 1
        houses.add((a, b))
    return houses

santa = input_text[0::2]
robot = input_text[1::2]

santa_visited = visited(santa)
robot_visited = visited(robot)
both_visited = santa_visited | robot_visited

print(f"两人合作后，收到礼物的房子数: {len(both_visited)}")
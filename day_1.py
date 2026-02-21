with open('input/day_1.txt', 'r') as file_object:
 input_text = file_object.read()

#part1
floor = 0
for parenthesis in input_text.strip():
    if parenthesis == "(":
        floor = floor + 1
    elif parenthesis == ")":
        floor = floor - 1

print(f"最终楼层是: {floor}")

#part2
floor = 0
for position, parenthesis in enumerate(input_text, 1):
    if parenthesis == "(":
        floor = floor + 1
    elif parenthesis == ")":
        floor = floor - 1
    if floor == -1:
        break

print(f"首次进入地下室的字符位置是: {position}")
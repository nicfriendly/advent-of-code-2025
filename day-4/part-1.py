def main():
    input_data = parse_input()
    accessible_rolls = calculate_removable_rolls(input_data)
    print("Number of accessible rolls: " + str(accessible_rolls))
    

def parse_input():
    file = open("input.txt", "r")
    file_stream = file.read()
    rows = file_stream.splitlines()
    return_list = []
    for row in rows:
        row.strip()
        element = [str(x) for x in row]
        return_list.append(element)
    return return_list


def calculate_adjacent_positions(x, y):
    return [
        (x - 1, y - 1), (x, y - 1), (x + 1, y - 1),
        (x - 1, y),                 (x + 1, y),
        (x - 1, y + 1), (x, y + 1), (x + 1, y + 1)
    ]


def calculate_removable_rolls(input_data: list[list[str]]):
    accessible_rolls = 0
    for y in range(len(input_data)):
        for x in range(len(input_data[y])):
            element = input_data[y][x]
            if element == '@':
                adjacent_positions = calculate_adjacent_positions(x, y)
                adjacent_rolls = 0
                for pos in adjacent_positions:
                    adj_x, adj_y = pos
                    if 0 <= adj_x < len(input_data[0]) and 0 <= adj_y < len(input_data):
                        adjacent_element = input_data[adj_y][adj_x]
                        if adjacent_element == '@':
                            adjacent_rolls += 1

                if adjacent_rolls < 4:
                    accessible_rolls += 1
    return accessible_rolls







if __name__ == "__main__":
    main()
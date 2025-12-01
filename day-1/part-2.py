NUMBERS = list(range(100))
DIRECTION = {
    "L": -1,
    "R": 1
}

STARTING_POSITION = 50


def main():
    input_data = parse_input()
    number_of_zeros = calculate_position(input_data)
    print(f"Number of zeros: {number_of_zeros}")
    

def parse_input():
    file = open("input.txt", "r")
    file_stream = file.read()
    input_data = file_stream.splitlines()
    formatted_input = []
    for direction in input_data:
        direction.strip()
        direction_char = direction[0]
        direction_num = DIRECTION[direction_char]
        direction_value = int(direction[1:])
        formatted_input.append(direction_num * direction_value)
    return formatted_input


def calculate_position(rotations: list[int]):
    number_of_zeros = 0
    current_position = STARTING_POSITION
    for i in range(len(rotations)):
        next_position = calculate_next_position(current_position, rotations[i])
        number_of_zeros += calculate_zeros_in_rotation(current_position, rotations[i])
        current_position = next_position
    return number_of_zeros


def calculate_next_position(current_position: int, rotation: int):
    return NUMBERS[(current_position + rotation) % len(NUMBERS)]


def calculate_zeros_in_rotation(current_position: int, rotation: int):
    if rotation == 0:
        return 0
    new_value = current_position + rotation
    if rotation > 0:
        low = current_position + 1
        high = new_value
    else:
        low = new_value
        high = current_position - 1
    return (high // len(NUMBERS)) - ((low - 1) // len(NUMBERS))


if __name__ == "__main__":
    main()
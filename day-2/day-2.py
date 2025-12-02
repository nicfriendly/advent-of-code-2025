import re

def main():
    input_data = parse_input()
    invalid_data = sum_incorrect_values(input_data)
    print("Sum of invalid data: " + str(invalid_data))
    

def parse_input():
    file = open("input.txt", "r")
    file_stream = file.read()
    comma_separated = file_stream.split(',')
    return_list = []
    for element in comma_separated:
        element.strip()
        split_string = element.split('-')
        return_list.append(split_string)
    return return_list


def sum_incorrect_values(input_data: list[list[str]]):
    invalid_data = []
    for pair in input_data:
        start = int(pair[0])
        end = int(pair[1])
        invalid_numbers = calculate_invalid_data(start, end)
        invalid_data.append(invalid_numbers)
    flattened_data = [int(item) for sublist in invalid_data for item in sublist]
    return sum(flattened_data)


def calculate_invalid_data(start: int, end: int):
    invalid_numbers = []
    for i in range(start, end + 1):
        # Part 1
        # regex_match = re.search(r"\b(\d+)\1\b", str(i))

        # Part 2
        regex_match = re.search(r"\b(\d+)\1+\b", str(i))

        if regex_match:
            invalid_numbers.append(regex_match.group(0))
    return invalid_numbers


if __name__ == "__main__":
    main()
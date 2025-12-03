def main():
    input_data = parse_input()
    total_joltage = calculate_total_joltage(input_data)
    print("Total joltage per bank: " + str(total_joltage))
    

def parse_input():
    file = open("test-input.txt", "r")
    file_stream = file.read()
    banks = file_stream.splitlines()
    return_list = []
    for bank in banks:
        bank.strip()
        split_bank = [int(x) for x in bank]
        return_list.append(split_bank)
    return return_list


def calculate_total_joltage(input_data: list[list[int]]):
    largest_joltages = [calculate_largest_joltage(bank) for bank in input_data]
    return sum(largest_joltages)


def calculate_largest_joltage(bank: list[int]):
    largest_joltage = 0
    for i in range(len(bank)):
        joltage = bank[i]
        for j in range(i + 1, len(bank)):
            next_joltage = bank[j]
            combined_joltage = int(f"{joltage}{next_joltage}")
            if combined_joltage > largest_joltage:
                largest_joltage = combined_joltage
    return largest_joltage


if __name__ == "__main__":
    main()
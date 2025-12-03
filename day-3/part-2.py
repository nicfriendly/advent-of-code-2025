BATTERIES_PER_BANK = 12

def main():
    input_data = parse_input()
    total_joltage = calculate_total_joltage(input_data)
    print("Total joltage per bank: " + str(total_joltage))
    

def parse_input():
    file = open("input.txt", "r")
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
    largest_joltages = []
    previous_largest_joltage_index = 0
    while len(largest_joltages) < BATTERIES_PER_BANK:
        largest_joltage = 0
        valid_final_index = len(bank) - BATTERIES_PER_BANK + len(largest_joltages) + 1
        for i in range(previous_largest_joltage_index, valid_final_index):
            if bank[i] > largest_joltage:
                largest_joltage = bank[i]
                previous_largest_joltage_index = i + 1
        largest_joltages.append(largest_joltage)
        pass

    return int(''.join([str(x) for x in largest_joltages]))


if __name__ == "__main__":
    main()
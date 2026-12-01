from functools import reduce
import time
from collections import Counter

def read_text_file (file_path):

    with open(file_path, "r") as f:
        data = f.readlines()
        data = [line.replace("\n","") for line in data]

    return data


def part_1(data):

    counter = Counter(data)

    result = reduce(lambda x, y: x * y, [int(value) for value, count in counter.most_common(3)])

    return result

def part_2(data):

    counter = Counter(data)

    result = reduce(lambda x, y: x * y, [int(value) for value, count in counter.most_common()[-3:]])

    return result

if __name__ == "__main__":

    DAY = "01"
    data = read_text_file(f"{DAY}.txt")
    part_1_start = time.time()
    print(part_1(data))
    print(f"Part 1 finished in {time.time() - part_1_start} s")

    part_2_start = time.time()
    print(part_2(data))
    print(f"Part 2 finished in {time.time() - part_2_start} s")
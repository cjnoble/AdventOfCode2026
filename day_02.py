import time
from collections import Counter, deque

def read_text_file (file_path):

    with open(file_path, "r") as f:
        data = f.readlines()
        data = [line.replace("\n","") for line in data]

    return data


def get_distance(current, next_letter):

    letters = {
        "r" : 0,
        "o" : 1,
        "y" : 2,
        "g" : 3,
        "b" : 4,
        "v" : 5
    }

    distance = letters[next_letter] - current % 6
    if distance <= 0:
        distance += 6

    return distance


def part_1(data):

    data = deque(data)

    total_distance = 0
    current = 0

    while data:
        next_letter = data.popleft()
        distance = get_distance(current, next_letter)
        current += distance%6
        print(f"current position: {current}, distance traveled {distance}")
        total_distance += distance

    return total_distance

def part_2(data):

    counter = Counter(data)
    print(counter)

    order = "rvbgyo" #oygbvr

    total_distance = 1

    letters = list(counter.keys())
    letters.sort(key=lambda x: order.index(x))

    for letter in order:
        if letter in letters:
            total_distance += counter[letter] * 6 

            if letter == letters[-1]:
                total_distance -= 1
                break

        total_distance -= 1
        print(f"total_distance after processing {letter}: {total_distance}")

            
    return total_distance

if __name__ == "__main__":

    DAY = "02"
    data = read_text_file(f"{DAY}.txt")
    part_1_start = time.time()
    print(part_1(data[0]))
    print(f"Part 1 finished in {time.time() - part_1_start} s")

    part_2_start = time.time()
    print(part_2(data[0]))
    print(f"Part 2 finished in {time.time() - part_2_start} s")
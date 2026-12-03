from collections import Counter

with open("input.txt", "r", encoding="utf-8") as file:
    path = file.read()

print(path)

def path_distance_traveled(path):
    pattern = "roygbv"
    pattern_position = 0
    path_position = 0
    distance_traveled = 0

    while path_position < len(path):
        pattern_position += 1
        pattern_position %= len(pattern)
        distance_traveled += 1
        waypoint = path[path_position]
        while pattern[pattern_position] != waypoint:
            pattern_position += 1
            pattern_position %= len(pattern)
            distance_traveled += 1
        path_position += 1

    return distance_traveled

def rearranged_distance(path):
    unique_letters = set(path)
    new_path = ""

    while unique_letters:
        max_distance = 0
        max_letter = ""
        for letter in unique_letters:
            current_distance = path_distance_traveled(new_path + letter)
            if current_distance > max_distance:
                max_distance = current_distance
                max_letter = letter
        unique_letters.remove(max_letter)
        new_path += max_letter

    full_path = ""
    counts = Counter(path)
    for letter in new_path:
        full_path += letter * counts[letter]
    return path_distance_traveled(full_path)

print(rearranged_distance("vrvbvg"), 33)
print(rearranged_distance("groovyyoyo"), 55)
print(rearranged_distance("roygbvroygbvroygbv"), 103)
print(rearranged_distance(path))
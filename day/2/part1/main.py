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

print(path_distance_traveled("obbvb"), 16)
print(path_distance_traveled("roygbv"), 11)
print(path_distance_traveled("vbgyor"), 30)
print(path_distance_traveled("vvvvvv"), 35)
print(path_distance_traveled(path))
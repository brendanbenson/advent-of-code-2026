from collections import Counter
from math import prod

with open("input.txt", "r", encoding="utf-8") as file:
    print(prod(id for id, _ in Counter(int(id) for id in file.readlines()).most_common()[::-1][:3]))

with open("input.txt", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file.readlines()]


# print(max(len(line) for line in lines))

def min_instructions(barcode):
    for instruction_length in range(1, len(barcode)):
        next_instruction = False
        taken_spots = [""] * instruction_length
        slice_start = 0
        while slice_start < len(barcode):
            slice = barcode[slice_start:slice_start + instruction_length]
            for slice_index, char in enumerate(slice):
                if char != "?":
                    if taken_spots[slice_index] != "" and taken_spots[slice_index] != char:
                        next_instruction = True
                        break
                    taken_spots[slice_index] = char
            if next_instruction:
                break
            slice_start += instruction_length
        if not next_instruction:
            return instruction_length
    return len(barcode)


print(min_instructions("rgbrgbrgbr"), 3)
print(min_instructions("?rv"), 2)
print(min_instructions("o??v???y"), 5)
print(min_instructions("??bg?v??"), 4)
print(min_instructions("??bg?v??"), 4)
print(min_instructions("??b?????"), 1)
print(min_instructions("???"), 1)

big_barcode = "".join(lines)
print(big_barcode)

result = min_instructions(big_barcode)
print("result", result)

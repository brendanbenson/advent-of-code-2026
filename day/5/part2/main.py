with open("input.txt", "r", encoding="utf-8") as file:
    input_buttons = file.read().split(" ")

MAX_PRESSES = 20 # Arbitrarily high


def every_num(buttons: list[str]) -> set[int]:
    result = {0}
    for num_presses in range(1, MAX_PRESSES + 1):
        every_num_helper(buttons, result, set(), 0, [], num_presses)
    return result


def every_num_helper(buttons: list[str], result: set[int], seen, current_number: int, current_buttons: list[str], remaining_presses: int):
    if (current_number, remaining_presses) in seen:
        return
    seen.add((current_number, remaining_presses))
    if remaining_presses == 0:
        if current_number not in result:
            # print(current_number, current_buttons)
            pass
        result.add(current_number)
        return
    for button in buttons:
        next_num = press_button(button, current_number)
        if next_num > 9999:
            next_num = current_number
        every_num_helper(buttons, result, seen, next_num, current_buttons[:] + [button], remaining_presses - 1)


def press_button(button: str, current_number: int) -> int:
    if button == "[bksp]":
        # Backspace
        backspaced_number = str(current_number)[0:-1]
        if backspaced_number == "":
            return 0
        return int(backspaced_number)
    if button == "[oct]":
        # Octal digits to int
        return int(oct(current_number)[2:])
    if "*" in button:
        # Multiply [*9]
        return current_number * int(button[2])
    if "/" in button:
        # Divide [/7]
        return current_number // int(button[2])
    if "->" in button:
        # Replace [0->8]
        old = button[1]
        new = button[4]
        return int(str(current_number).replace(old, new))
    # Append number
    return current_number * 10 + int(button[1])


# example_buttons: list[str] = "[9] [*9] [/2] [1->9] [oct] [bksp]".split(" ")
# example_every_num = every_num(example_buttons)
# print(example_every_num)
# print(sum(example_every_num), 35332647)

print(sum(every_num(input_buttons)))

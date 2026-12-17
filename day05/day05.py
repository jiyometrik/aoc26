import math
FNAME = "day05-in.txt"
with open(FNAME, 'r', encoding='utf-8') as f:
    line = f.readlines()[0].rstrip()
    buttons = [button[1:-1] for button in line.split()]
print(buttons)

test_list = "[9] [*9] [/2] [1->9] [oct] [bksp]".rstrip().split()
test_list = [test[1:-1] for test in test_list]

def is_starting_button(button: str) -> bool:
    return button.isnumeric() or button.startswith("0->")

# starting_buttons = [i for i in buttons if is_starting_button(i)]

def apply_button(num: int, button: str) -> int:
    str_equivalent = str(num)
    if button.isnumeric():
        return int(str_equivalent + button)
    if "*" in button:
        return num * int(button[1:])
    if "/" in button:
        return math.floor(num / int(button[1:]))
    if button == "bksp":
        return 0 if len(str_equivalent) == 1 else int(str_equivalent[:-1])
    if button == "oct":
        return int(oct(num)[2:])
    if "->" in button:
        digits = button.split("->")
        return int(str_equivalent.replace(digits[0], digits[1]))


def apply_combi(buttons: list[str]) -> int:
    num = 0
    for button in buttons:
        num = apply_button(num, button)
    return num

def get_all_possible_nums(buttons: list[str]) -> list[int]:
    starting_buttons = [i for i in buttons if is_starting_button(i)]
    possible_nums = []

    # always start with a starting number
    for starter in starting_buttons:
        button_combi = [starter]
        for b1 in buttons:
            button_combi.append(b1)
            for b2 in buttons:
                button_combi.append(b2)
                possible_nums.append(apply_combi(button_combi))
                # print(button_combi, apply_combi(button_combi))
                button_combi.pop()
            possible_nums.append(apply_combi(button_combi))
            # print(button_combi, apply_combi(button_combi))
            button_combi.pop()
        possible_nums.append(apply_combi(button_combi))
        # print(button_combi, apply_combi(button_combi))
        button_combi.pop()
    return sorted(list(set(possible_nums)))

print(get_all_possible_nums(test_list))
print(sum(get_all_possible_nums(test_list)))
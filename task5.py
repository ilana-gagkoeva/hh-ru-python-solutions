def manhattan_distance(string_one: str, string_two: str) -> str:
    alphabet = 'abcdefghijklmnopqrstuvwxyz'
    char_to_pos = {char: i + 1 for i, char in enumerate(alphabet)}

    max_len = max(len(string_one), len(string_two))
    total_distance = 0

    for i in range(max_len):
        char1 = string_one[i] if i < len(string_one) else None
        char2 = string_two[i] if i < len(string_two) else None

        def get_position(ch):
            if ch is None:
                return None
            lower_ch = ch.lower()
            return char_to_pos.get(lower_ch)

        pos1 = get_position(char1)
        pos2 = get_position(char2)

        if pos1 is not None and pos2 is not None:
            total_distance += abs(pos1 - pos2)
        elif pos1 is not None:
            total_distance += pos1
        elif pos2 is not None:
            total_distance += pos2

    return str(total_distance)


string_one = input()
string_two = input()

distance = manhattan_distance(string_one, string_two)
print(distance)
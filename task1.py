def next_smaller(n):
    digits = list(n)
    length = len(digits)

    i = length - 2
    while i >= 0 and digits[i] <= digits[i + 1]:
        i -= 1

    if i < 0:
        return "-1"

    j = length - 1
    while digits[j] >= digits[i]:
        j -= 1

    digits[i], digits[j] = digits[j], digits[i]
    digits[i + 1:] = sorted(digits[i + 1:], reverse=True)

    if digits[0] == '0':
        return "-1"

    return ''.join(digits)


input_string = input()
result = next_smaller(input_string)
print(result)
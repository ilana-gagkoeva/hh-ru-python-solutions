def number_to_text(number: int) -> str:
    units = ['', 'один', 'два', 'три', 'четыре', 'пять', 'шесть', 'семь', 'восемь', 'девять']
    teens = ['десять', 'одиннадцать', 'двенадцать', 'тринадцать', 'четырнадцать', 'пятнадцать',
             'шестнадцать', 'семнадцать', 'восемнадцать', 'девятнадцать']
    tens = ['', '', 'двадцать', 'тридцать', 'сорок', 'пятьдесят', 'шестьдесят', 'семьдесят', 'восемьдесят', 'девяносто']

    n = int(number)

    if 1 <= n <= 9:
        return units[n]
    elif 10 <= n <= 19:
        return teens[n - 10]
    elif 20 <= n <= 99:
        ten = n // 10
        unit = n % 10
        if unit == 0:
            return tens[ten]
        else:
            return f"{tens[ten]} {units[unit]}"
    else:
        return ""


number = input()
text = number_to_text(number)
print(text)
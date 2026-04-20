class Item:
    def __init__(self, date, product, quantity):
        self.date = date
        self.product = product
        self.quantity = quantity

    @property
    def month(self):
        months_dict = {
            "01": "Январь",
            "02": "Февраль",
            "03": "Март",
            "04": "Апрель",
            "05": "Май",
            "06": "Июнь",
            "07": "Июль",
            "08": "Август",
            "09": "Сентябрь",
            "10": "Октябрь",
            "11": "Ноябрь",
            "12": "Декабрь"
        }
        month = self.date.split('-')[1]
        return months_dict.get(month, "Неизвестный месяц")


def generate_monthly_report(data):
    items = []
    for record in data.split(';'):
        if not record.strip():
            continue
        date_str, product, qty = record.strip().split(':')
        items.append(Item(date_str.strip(), product.strip(), int(qty.strip())))

    from collections import defaultdict
    monthly_data = defaultdict(lambda: defaultdict(int))

    for item in items:
        monthly_data[item.month][item.product] += item.quantity

    month_order = [
        "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
        "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"
    ]

    for month in month_order:
        if month in monthly_data:
            yield f"{month}:"
            for product in sorted(monthly_data[month].keys()):
                yield f"- {product}: {monthly_data[month][product]}"


input_data = input()
monthly_report_generator = generate_monthly_report(input_data)
for report in monthly_report_generator:
    print(report)
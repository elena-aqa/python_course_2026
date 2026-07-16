def sum_numbers(numbers_string):
    try:
        numbers = numbers_string.split(",")
        total = 0

        for number in numbers:
            total += int(number)

        return total

    except ValueError:
        return "Не можу це зробити!"


numbers_list = [
    "1,2,3,4",
    "1,2,3,4,50",
    "qwerty1,2,3"
]

for item in numbers_list:
    print(sum_numbers(item))
number = int(input("Введите номер кармана (0-36): "))

if number < 0 or number > 36:
    print("ошибка ввода")
elif number == 0:
    print("зеленый")
elif 1 <= number <= 10:
    print("красный" if number % 2 != 0 else "черный")
elif 11 <= number <= 18:
    print("черный" if number % 2 != 0 else "красный")
elif 19 <= number <= 28:
    print("красный" if number % 2 != 0 else "черный")
else:
    print("черный" if number % 2 != 0 else "красный")
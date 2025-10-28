# Part1
# #task 1.2

# num=int(input("Enter the number: "))
# if num %7==0:
#     print("Number is multiple 7")
# else:
#     print("Number is not multiple 7")


# # task 1.4
# num1=float (input("Enter the number :"))
# num2=float (input("Enter the number :"))
# if num1<num2:
#     print(num1)
# else:
#     print(num2)

# # task 1.6.1
# USD=float(input("Enter the amount in dollars: "))
# val=input("UER,GBP or JPY:")
# rate=float(input(input("Enter the exchange rate: ")))
# print(f"{USD}USD * {rate} = {USD*rate:.2f}{val}")

# # task 1.6.2

# USD=float(input("Enter the amount in dollars: "))
# val=input("UER,GBP or JPY:")
# if val=="EUR":
#     rate=float(input("Enter USD->EUR"))
#     print(f"{USD}USD * {rate} = {USD * rate:.2f}{val}")
# elif val=="GBP":
#     rate = float(input("Enter USD->GBP"))
#     print(f"{USD}USD * {rate} = {USD * rate:.2f}{val}")
# elif val=="JPY":
#     rate = float(input("Enter USD->JPY"))
#     print(f"{USD}USD * {rate} = {USD * rate:.2f}{val}")
# else:
#     print("ERROR valuta!!!")

# Part 2
# Task 1

# sec = int(input("Введіть кількість секунд: "))
# choice = input("Виберіть одиницю виміру (sec, min або hours): ")
#
# total = 24 * 60 * 60  # загальна кількість секунд у добі
# rem_sec = total - sec
# rem_min = rem_sec // 60
# rem_hours = rem_sec // 3600
#
# if choice == "sec":
#     print("Залишилось секунд:", rem_sec)
# elif choice == "min":
#     print("Залишилось хвилин:", rem_min)
# elif choice == "hours":
#     print("Залишилось годин:", rem_hours)
# else:
#     print("Nine!!! Error Input!.")


# # Task 2
# import math
# diameter=int(input("Enter diametr of the ring: "))
# choice = input("Введіть 'area' для площі або 'perimeter' для периметра: ")
#
#
# radius = diameter / 2
#
# if choice == "area":
#     area = math.pi * (radius ** 2)
#     print("Площа кола:", round(area, 2))
#
# elif choice == "perimeter":
#     perimeter = 2 * math.pi * radius
#     print("Периметр кола: ", round (perimeter, 2))
# else:
#     print("Помилка! Виберіть 'area' або 'perimeter'.")

#
# #Task 3
# price=float(input("Enter cost of game console:" ))
# quantity=float(input("Enter amount of game console:" ))
# discount=float(input("Enter percent of discount for game console:" ))
#
# # Розрахунок ціни однієї приставки зі знижкою
# price_with_discount = price * (100 - discount) / 100
#
# # Розрахунок загальної суми замовлення
# total_sum = price_with_discount * quantity
#
# # Вибір користувача, що обчислити
# choice = input("Що обчислити? Введіть 'one' для ціни однієї приставки або 'total' для загальної суми: ")
#
# if choice == 'one':
#     print(f"Ціна однієї приставки зі знижкою: {price_with_discount:.2f}")
# elif choice == 'total':
#     print(f"Загальна сума замовлення: {total_sum:.2f}")
# else:
#     print("Помилка! Введіть 'one' або 'total'.")

# Task 4: Час завантаження файлу залежно від швидкості інтернету
#
# # Вхідні дані
# size = float(input("Введіть розмір файлу в гігабайтах: "))  # розмір файлу в ГБ
# speed = float(input("Введіть швидкість інтернет-з'єднання в бітах за секунду: "))  # швидкість у біт/с
#
# # Конвертуємо гігабайти у біти (1 байт = 8 біт, 1 ГБ = 10^9 байт)
# file_size_bits = size * 8 * 10**9
#
# # Обчислюємо час завантаження в секундах
# time_seconds = file_size_bits / speed
#
# # Вибір одиниці виміру часу
# choice = input("Введіть одиниці виміру часу (sec, min, hour): ").strip().lower()
#
# if choice == "sec":
#     print(f"Час завантаження: {time_seconds:.2f} секунд")
# elif choice == "min":
#     time_minutes = time_seconds / 60
#     print(f"Час завантаження: {time_minutes:.2f} хвилин")
# elif choice == "hour":
#     time_hours = time_seconds / 3600
#     print(f"Час завантаження: {time_hours:.2f} годин")
# else:
#     print("Помилка! Введіть 'sec', 'min' або 'hour'.")







import random

print("\n ЗАДАЧА 4 ")

n = int(input("Введите количество элементов массива: "))

array = []
for i in range(n):

    number = random.randint(0, 100)
    array.append(number)

print(f"\nСгенерированный массив: {array}")

count_divisible_by_3 = 0
sum_even = 0
count_even = 0

for number in array:
    if number % 3 == 0:
        count_divisible_by_3 += 1

    if number % 2 == 0:
        sum_even += number
        count_even += 1

print(f"\nКоличество чисел, делящихся на 3: {count_divisible_by_3}")

if count_even > 0:
    average_even = sum_even / count_even
    print(f"Среднее арифметическое четных чисел: {average_even:.2f}")
else:
    print("В массиве нет четных чисел")
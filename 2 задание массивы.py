import random

print("\n ЗАДАЧА 2")

rows = int(input("Введите количество строк: "))
cols = int(input("Введите количество столбцов: "))

matrix = []

print(f"\nМассив {rows}x{cols} (заполнен случайными числами от -20 до 20):")
for i in range(rows):
    row = []
    for j in range(cols):
        number = random.randint(-20, 20)
        row.append(number)
    matrix.append(row)
    print(row)

min_element = matrix[0][0]
for i in range(rows):
    for j in range(cols):
        if matrix[i][j] < min_element:
            min_element = matrix[i][j]

print(f"\nМинимальный элемент: {min_element}")

if rows >= 2:
    print(f"Вторая строка: {matrix[1]}")
else:
    print("Вторая строка: нет такой строки (массив слишком маленький)")

print("Первый столбец:", end=" ")
if cols >= 1:
    for i in range(rows):
        print(matrix[i][0], end=" ")
    print()
else:
    print("нет такого столбца")
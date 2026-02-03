print("\n ЗАДАЧА 3 ")

n = int(input("Введите количество элементов массива: "))

array = []

print(f"Введите {n} чисел:")
for i in range(n):
    number = int(input(f"Элемент {i+1}: "))
    array.append(number)

print(f"\nВаш массив: {array}")

has_two_zeros = False
for i in range(len(array) - 1):
    if array[i] == 0 and array[i + 1] == 0:
        has_two_zeros = True
        break

if has_two_zeros:
    print("В массиве ЕСТЬ два подряд идущих нуля")
else:
    print("В массиве НЕТ двух подряд идущих нулей")
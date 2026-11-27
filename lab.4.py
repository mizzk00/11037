from math import *
from random import *

n = int(input("Элементов в массиве (N<=30) N: "))
if n > 30: 
    n = 30
elif n < 5: 
    n = 5

mas = []
print("Начальное состояние:")
for i in range(n):
    mas.append(uniform(-5.0, 5.0))
    print("{0:7.3f}".format(mas[i]), end=" ")
print()

sum_odd = 0.0
for i in range(0, n, 2):
    sum_odd += mas[i]

first_neg = -1
last_neg = -1

for i in range(n):
    if mas[i] < 0:
        if first_neg == -1:
            first_neg = i 
        last_neg = i
sum_between = 0.0

if first_neg != -1 and last_neg != -1 and first_neg < last_neg:
    for i in range(first_neg + 1, last_neg):
        sum_between += mas[i]
j = 0
for i in range(n):
    if abs(mas[i]) > 1.0:
        mas[j] = mas[i]
        j += 1
for i in range(j, n):
    mas[i] = 0.0

print("\nРезультаты:")
print("1. Сумма элементов с нечетными номерами: {0:.3f}".format(sum_odd))

if first_neg == -1:
    print("2. В массиве нет отрицательных элементов.")
elif first_neg == last_neg:
    print("2. В массиве только один отрицательный элемент, сумма между ними равна 0.")
else:
    print("2. Сумма между первым и последним отрицательными элементами: {0:.3f}".format(sum_between))

print("3. Конечное состояние (после удаления элементов по модулю <= 1):")
for i in range(n):
    print("{0:7.3f}".format(mas[i]), end=" ")
print()

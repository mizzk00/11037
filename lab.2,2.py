from math import *
try:
    R = float(input("Введите значение параметра R (R > 0): "))
    
    if R <= 0:
        print("Ошибка: Параметр R должен быть положительным числом.")
    else:
        x = float(input("Введите координату X: "))
        y = float(input("Введите координату Y: "))
        in_top = (y >= 0) and (x**2 + y**2 <= R**2)
        in_bottom = (x <= 0) and (y >= -R) and (y <= x)
        
        if in_top or in_bottom:
            result = "попадает"
        else:
            result = "не попадает" 
        print("Точка X={0:.2f} Y={1:.2f} {2} в область.".format(x, y, result))

except ValueError:
    print("Ошибка ввода! Пожалуйста, введите числовые значения.")

import random
from math import sqrt

try:
    R = float(input("Введите радиус R (например, 5): "))
    
    if R <= 0:
        print("Ошибка: Радиус R должен быть больше нуля.")
    else:
        print("      X       Y   Res")
        print("----------------------")
        
        for n in range(10):
            x = random.uniform(-R, R)
            y = random.uniform(-R, R)
            in_top = (y >= 0) and (x**2 + y**2 <= R**2)
            in_bottom = (x <= 0) and (y >= -R) and (y <= x)
            
            if in_top or in_bottom:
                res = "Yes"
            else:
                res = "No"
            print("{0:7.2f} {1:7.2f}   {2}".format(x, y, res))

except ValueError:
    print("Ошибка ввода! Пожалуйста, введите число.")

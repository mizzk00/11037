from math import sqrt
try:
    x = float(input("Введите значение аргумента x: "))
    
    if x <= -6:
        y = -0.75 * x - 4.5
    elif -6 < x <= 0:
        y = -0.5 * x - 3
    elif 0 < x <= 6:
        y = -3 + sqrt(36 - (x - 6)**2)
    else: 
        y = 3  
        
    print("X={0:.2f} \t Y={1:.2f}".format(x, y))

except ValueError:
    print("Ошибка! Введите корректное числовое значение (например, 3.5).")

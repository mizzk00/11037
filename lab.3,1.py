from math import sqrt
print('Введите Xbeg, Xend и Dx')
try:
    xb = float(input('Xbeg = '))
    xe = float(input('Xend = '))
    dx = float(input('Dx = '))
    
    if dx <= 0:
        print("Ошибка: Шаг Dx должен быть больше нуля!")
    else:
        print("Xbeg={0:.2f}  Xend={1:.2f}".format(xb, xe))
        print("  Dx={0:.2f}".format(dx))
        
        xt = xb
        print("+---------+---------+")
        print("|    X    |    Y    |")
        print("+---------+---------+")
        
        while xt <= xe + 1e-9: 
            if xt <= -6:
                y = -0.75 * xt - 4.5
            elif -6 < xt <= 0:
                y = -0.5 * xt - 3
            elif 0 < xt <= 6:
                y = -3 + sqrt(36 - (xt - 6)**2)
            else:
                y = 3
            print("| {0:7.2f} | {1:7.2f} |".format(xt, y))
            
            xt += dx
        print("+---------+---------+")

except ValueError:
    print("Ошибка ввода! Пожалуйста, введите числа (дробная часть отделяется точкой).")

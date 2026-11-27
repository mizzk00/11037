from math import *

print('Введите Xbeg, Xend, Dx и Eps')
try:
    xb = float(input('Xbeg = '))
    xe = float(input('Xend = '))
    dx = float(input('Dx = '))
    eps = float(input('Eps = '))
    
    if dx <= 0 or eps <= 0:
        print("Ошибка: Шаг Dx и точность Eps должны быть больше нуля.")
    else:
        print("Xbeg={0:7.2f}  Xend={1:7.2f}".format(xb, xe))
        print("  Dx={0:7.2f}  Eps={1:7.5f}".format(dx, eps))
        print("+---------+---------+----+")
        print("I    X    I    Y    I  N I")
        print("+---------+---------+----+")
        
        xt = xb
        
        while xt <= xe + 1e-9:
            if xt <= -1 or xt > 1:
                print("I {0:7.2f} I  Ошибка I    I (вне обл. сх-ти)".format(xt))
            else:
                an = xt  
                n = 0  
                y = an
                
                while True:
                    k = -xt * (n + 1) / (n + 2)
                    an = an * k 
                    y = y + an  
                    n = n + 1

                    if abs(an) < eps:
                        break
                        
                print("I {0:7.2f} I {1:7.3f} I {2:2d} I".format(xt, y, n))

            xt = xt + dx
            
        print("+---------+---------+----+")
        
except ValueError:
    print("Ошибка ввода! Введите числовые значения.")

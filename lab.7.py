
import turtle
import math
import random
import os
import time

screen = turtle.Screen()
screen.title("Лабораторная работа №7 (все задания)")
screen.setup(width=0.9, height=0.9)
screen.bgcolor("#f0f0f0")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
screen.tracer(0)

def read_params(filename, defaults):
    """Пытается прочитать числа из файла. Если файла нет, возвращает defaults."""
    if not os.path.exists(filename):
        print(f"Файл {filename} не найден. Используются значения по умолчанию.")
        return defaults
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
            numbers = []
            for word in content.replace(',', ' ').split():
                try:
                    numbers.append(float(word))
                except ValueError:
                    pass
            if numbers:
                print(f"Данные из {filename} успешно прочитаны.")
                return numbers
    except Exception as e:
        print(f"Ошибка чтения {filename}: {e}")
    return defaults

def draw_axes(xmin, xmax, ymin, ymax, scale_x, scale_y, off_x, off_y):
    """Рисует оси координат на текущем холсте."""
    t.pencolor("black")
    t.pensize(2)
    
    t.penup()
    t.goto(off_x + xmin * scale_x, off_y)
    t.pendown()
    t.goto(off_x + xmax * scale_x, off_y)
    t.stamp()
    
    t.penup()
    t.goto(off_x, off_y + ymin * scale_y)
    t.pendown()
    t.goto(off_x, off_y + ymax * scale_y)
    t.stamp()
    
    t.penup()
    t.goto(off_x + 10, off_y + 10)
    t.write("0", font=("Arial", 10, "normal"))
    t.goto(off_x + xmax * scale_x - 20, off_y - 20)
    t.write("X", font=("Arial", 12, "bold"))
    t.goto(off_x + 10, off_y + ymax * scale_y - 20)
    t.write("Y", font=("Arial", 12, "bold"))

def clear_screen():
    """Полностью очищает холст и сбрасывает черепашку."""
    screen.reset()
    t.speed(0)
    t.hideturtle()
    screen.tracer(0)

def wait_for_next():
    """Пауза для перехода к следующему заданию."""
    print("\nНажмите Enter в консоли IDLE, чтобы перейти к следующему заданию...")
    input()  
    clear_screen()

def task1():
    print("\n--- Задание 1: График функции ---")
    params = read_params("lab.3,1.txt", [-10.0, 10.0])
    xmin = params[0] if len(params) > 0 else -10.0
    xmax = params[1] if len(params) > 1 else 10.0
    
    screen.title(f"Задание 1: График функции [{xmin}; {xmax}]")
    
    width, height = screen.window_width(), screen.window_height()
    ymin, ymax = -5, 5
    scale_x = (width * 0.8) / (xmax - xmin)
    scale_y = (height * 0.8) / (ymax - ymin)
    off_x = -width / 2 + 50
    off_y = -height / 2 + 50
    
    def to_screen(x, y):
        return off_x + x * scale_x, off_y + y * scale_y

    draw_axes(xmin, xmax, ymin, ymax, scale_x, scale_y, off_x, off_y)
    
    t.pencolor("blue")
    t.pensize(3)
    t.penup()
    
    step = (xmax - xmin) / 500.0
    x = xmin
    first = True
    while x <= xmax:
        if x <= -6:
            y = -0.75 * x - 4.5
        elif -6 < x <= 0:
            y = -0.5 * x - 3
        elif 0 < x <= 6:
            y = -3 + math.sqrt(36 - (x - 6)**2)
        else:
            y = 3
        px, py = to_screen(x, y)
        if first:
            t.goto(px, py)
            t.pendown()
            first = False
        else:
            t.goto(px, py)
        x += step
        
    screen.update()

def task2():
    print("\n--- Задание 2: Метод Монте-Карло ---")
    params = read_params("lab.3,2.txt", [5.0])
    R = params[0] if len(params) > 0 else 5.0
    
    screen.title(f"Задание 2: Метод Монте-Карло (R={R})")
    
    width, height = screen.window_width(), screen.window_height()
    xmin, xmax = -R - 1, R + 1
    ymin, ymax = -R - 1, R + 1
    scale = (width * 0.8) / (xmax - xmin)
    off_x = -width / 2 + 50
    off_y = -height / 2 + 50
    
    def to_screen(x, y):
        return off_x + x * scale, off_y + y * scale

    draw_axes(xmin, xmax, ymin, ymax, scale, scale, off_x, off_y)
    
    t.pencolor("black")
    t.pensize(2)
    t.penup()
    t.goto(to_screen(-R, 0))
    t.pendown()
    t.setheading(0)
    t.circle(R * scale, 180)
    t.goto(to_screen(0, 0))
    t.goto(to_screen(0, -R))
    t.goto(to_screen(-R, -R))
    t.goto(to_screen(-R, 0))
    
    real_area = (math.pi * R**2 / 2) + (0.5 * R**2)
    N = 5000
    hits = 0
    
    for _ in range(N):
        x = random.uniform(-R, R)
        y = random.uniform(-R, R)
        
        in_top = (y >= 0) and (x**2 + y**2 <= R**2)
        in_bottom = (x <= 0) and (y >= -R) and (y <= x)
        
        px, py = to_screen(x, y)
        t.penup()
        t.goto(px, py)
        if in_top or in_bottom:
            hits += 1
            t.dot(3, "green")
        else:
            t.dot(3, "red")
            
    square_area = (2*R) * (2*R)
    estimated_area = (hits / N) * square_area
    error = abs(real_area - estimated_area) / real_area * 100
    
    t.penup()
    t.goto(off_x - 150, -height/2 + 80)
    t.pencolor("black")
    info = (f"Реальная площадь: {real_area:.3f}\n"
            f"Оценка Монте-Карло: {estimated_area:.3f}\n"
            f"Погрешность: {error:.2f}%\n"
            f"Испытаний (N): {N}")
    t.write(info, font=("Arial", 12, "normal"), align="left")
    
    screen.update()

def task3():
    print("\n--- Задание 3: Ряд Тейлора ---")
    params = read_params("lab.3,3.txt", [-0.9, 0.9, 0.001])
    xmin = params[0] if len(params) > 0 else -0.9
    xmax = params[1] if len(params) > 1 else 0.9
    eps = params[2] if len(params) > 2 else 0.001
    
    xmin = max(xmin, -0.99)
    xmax = min(xmax, 0.99)
    
    screen.title(f"Задание 3: Ряд Тейлора ln(1+x), eps={eps}")
    
    width, height = screen.window_width(), screen.window_height()
    ymin, ymax = -3, 3
    scale_x = (width * 0.8) / (xmax - xmin)
    scale_y = (height * 0.8) / (ymax - ymin)
    off_x = -width / 2 + 50
    off_y = -height / 2 + 50
    
    def to_screen(x, y):
        return off_x + x * scale_x, off_y + y * scale_y

    draw_axes(xmin, xmax, ymin, ymax, scale_x, scale_y, off_x, off_y)
    
    step = (xmax - xmin) / 200.0
    
    t.pencolor("red")
    t.pensize(2)
    t.penup()
    x = xmin
    first = True
    while x <= xmax:
        y = math.log(1 + x)
        px, py = to_screen(x, y)
        if first:
            t.goto(px, py)
            t.pendown()
            first = False
        else:
            t.goto(px, py)
        x += step
        
    t.pencolor("blue")
    t.pensize(2)
    t.penup()
    x = xmin
    first = True
    while x <= xmax:
        an = x
        y = an
        n = 0
        while True:
            k = -x * (n + 1) / (n + 2)
            an = an * k
            y = y + an
            n += 1
            if abs(an) < eps:
                break
        px, py = to_screen(x, y)
        if first:
            t.goto(px, py)
            t.pendown()
            first = False
        else:
            t.goto(px, py)
        x += step
        
    t.penup()
    t.goto(off_x, off_y + ymax * scale_y + 20)
    t.pencolor("red")
    t.write("Точное значение (math.log)", font=("Arial", 12, "bold"), align="left")
    t.goto(off_x, off_y + ymax * scale_y + 5)
    t.pencolor("blue")
    t.write(f"Ряд Тейлора (eps={eps})", font=("Arial", 12, "bold"), align="left")
    
    screen.update()

if __name__ == "__main__":
    print("--- Лабораторная работа №7 ---")
    print("Все задания будут отображаться в одном окне.")
    print("После каждого задания нажимайте Enter в консоли IDLE для перехода к следующему.")
    
    task1()
    wait_for_next()
    
    task2()
    wait_for_next()
    
    task3()
    
    print("\nВсе задания выполнены. Закройте окно с графиком.")
    screen.mainloop()

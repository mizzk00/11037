import math
import random

def create_test_files():
    """Функция для создания входных файлов с тестовыми данными"""
    
    with open("lab.1_in.txt", "w", encoding="utf-8") as f:
        f.write("# alpha\n#-----------\n")
        f.write("0.0\n0.5\n1.0\n1.5\n2.0\n")

    n_arr = 10
    arr = [round(random.uniform(-5, 5), 2) for _ in range(n_arr)]
    arr[2] = -3.5
    arr[7] = -1.2
    
    with open("lab.4_in.txt", "w", encoding="utf-8") as f:
        f.write(f"{n_arr}\n")
        f.write(" ".join(str(x) for x in arr) + "\n")

    n_mat = 4
    with open("lab.5_in.txt", "w", encoding="utf-8") as f:
        f.write(f"{n_mat}\n")
        for _ in range(n_mat):
            row = [random.randint(-5, 9) for _ in range(n_mat)]
            f.write(" ".join(str(x) for x in row) + "\n")

def process_lab1():
    """ЛР №1: Вычисление тригонометрических выражений"""
    try:
        fi = open("lab.1_in.txt", "r", encoding="utf-8")
        fo = open("lab.1_out.txt", "w", encoding="utf-8")
        
        fo.write("+===========================+\n")
        fo.write("|   Alpha   |    Z1     |    Z2     |\n")
        fo.write("+===========================+\n")
        
        for line in fi:
            if line.startswith("#") or not line.strip():
                continue
            alpha = float(line.strip())
            
            num = 2 * math.cos(alpha) * math.sin(2*alpha) - math.sin(alpha)
            den = math.cos(alpha) - 2 * math.sin(alpha) * math.sin(2*alpha)
            z1 = num / den if den != 0 else float('nan')
            z2 = math.tan(3 * alpha)
            
            fo.write(f"| {alpha:9.2f} | {z1:9.4f} | {z2:9.4f} |\n")
            
        fo.write("+===========================+\n")
        print("Задание 1 (ЛР №1) выполнено. Результат в lab.1_out.txt")
    finally:
        fi.close()
        fo.close()

def process_lab4():
    """ЛР №4: Обработка одномерного массива"""
    try:
        fi = open("lab.4_in.txt", "r", encoding="utf-8")
        fo = open("lab.4_out.txt", "w", encoding="utf-8")
        
        n = int(fi.readline().strip())
        mas = [float(x) for x in fi.readline().strip().split()]
        
        sum_odd = sum(mas[i] for i in range(0, n, 2))
        
        first_neg, last_neg = -1, -1
        for i in range(n):
            if mas[i] < 0:
                if first_neg == -1: first_neg = i
                last_neg = i
                
        sum_between = 0.0
        if first_neg != -1 and first_neg < last_neg:
            for i in range(first_neg + 1, last_neg):
                sum_between += mas[i]
                
        j = 0
        for i in range(n):
            if abs(mas[i]) > 1.0:
                mas[j] = mas[i]
                j += 1
        for i in range(j, n):
            mas[i] = 0.0
            
        fo.write(f"Исходная размерность: {n}\n")
        fo.write(f"Сумма элементов с нечетными номерами: {sum_odd:.3f}\n")
        fo.write(f"Сумма между первым и последним отрицательными: {sum_between:.3f}\n")
        fo.write("Массив после сжатия:\n")
        fo.write(" ".join(f"{x:.2f}" for x in mas) + "\n")
        
        print("Задание 2 (ЛР №4) выполнено. Результат в lab.4_out.txt")
    finally:
        fi.close()
        fo.close()

def process_lab5():
    """ЛР №5: Обработка двумерной матрицы (без NumPy)"""
    try:
        fi = open("lab.5_in.txt", "r", encoding="utf-8")
        fo = open("lab.5_out.txt", "w", encoding="utf-8")
        
        n = int(fi.readline().strip())
        mat = []
        for _ in range(n):
            row = [int(x) for x in fi.readline().strip().split()]
            mat.append(row)
           
        prod = 1
        has_valid_row = False
        for i in range(n):
            has_negative = False
            for x in mat[i]:
                if x < 0:
                    has_negative = True
                    break
                    
            if not has_negative:
                has_valid_row = True
                for x in mat[i]:
                    prod *= x
                    
        diag_sums = {}
        for i in range(n):
            for j in range(n):
                diff = i - j
                if diff not in diag_sums:
                    diag_sums[diff] = 0
                diag_sums[diff] += mat[i][j]
                
        max_diag_sum = -float('inf')
        for s in diag_sums.values():
            if s > max_diag_sum:
                max_diag_sum = s
        
        fo.write("Исходная матрица:\n")
        for row in mat:
            fo.write(" ".join(f"{x:4d}" for x in row) + "\n")
            
        fo.write(f"\n1. Произведение элементов в строках без отрицательных чисел: {prod if has_valid_row else 'Нет таких строк'}\n")
        fo.write(f"2. Максимум среди сумм диагоналей, параллельных главной: {max_diag_sum}\n")
        
        print("Задание 3 (ЛР №5) выполнено. Результат в lab.5_out.txt")
    finally:
        fi.close()
        fo.close()

if __name__ == "__main__":
    print("Генерация файлов с исходными данными...")
    create_test_files()
    print("Файлы созданы.\n")
    
    print("Запуск обработки...")
    process_lab1()
    process_lab4()
    process_lab5()
    
    print("\nВсе задачи выполнены.")

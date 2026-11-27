import numpy as np

def MakeMatrix(n):
    return np.random.randint(-5, 10, size=(n, n))

def PrintMatrix(mat):
    rows, cols = mat.shape
    for i in range(rows):
        for j in range(cols):
            print(f"{mat[i][j]:5d}", end=" ")
        print()
    print()

def Task1_ProductOfRows(mat):
    rows, cols = mat.shape
    total_product = 1
    found_any = False
    
    for i in range(rows):
        has_negative = False
        for j in range(cols):
            if mat[i][j] < 0:
                has_negative = True
                break
        if not has_negative:
            found_any = True
            for j in range(cols):
                total_product *= mat[i][j]
                
    if not found_any:
        return None
    return total_product

def Task2_MaxDiagonalSum(mat):
    rows, cols = mat.shape
    diagonals = {}
    
    for i in range(rows):
        for j in range(cols):
            diff = i - j
            if diff not in diagonals:
                diagonals[diff] = 0
            diagonals[diff] += mat[i][j]
            
    max_sum = -float('inf')
    for s in diagonals.values():
        if s > max_sum:
            max_sum = s
            
    return max_sum

def main():
    n = int(input("Введите размерность квадратной матрицы N: "))
    
    matrix = MakeMatrix(n)
    print("\nИсходная матрица:")
    PrintMatrix(matrix)
    
    prod_result = Task1_ProductOfRows(matrix)
    print("Результаты работы:")
    if prod_result is not None:
        print(f"1. Произведение элементов в строках без отрицательных чисел: {prod_result}")
    else:
        print("1. В матрице нет строк, состоящих только из неотрицательных чисел.")
        
    max_diag_sum = Task2_MaxDiagonalSum(matrix)
    print(f"2. Максимум среди сумм диагоналей, параллельных главной: {max_diag_sum}")

if __name__ == "__main__":
    main()

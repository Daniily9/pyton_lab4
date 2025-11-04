import math # Для функції abs() (хоча вона і вбудована)

# 1. Створення масиву
N = 7
# Створюємо "список списків" розміром 7x7, 
# одразу заповнюючи його нулями (це не обов'язково, але зручно)
matrix = [[0 for j in range(N)] for i in range(N)]

# 2. Заповнення масиву згідно з логікою
middle_row = N // 2 # 7 // 2 = 3

for i in range(N): # i -> номер рядка
    
    # Визначаємо, скільки нулів має бути в цьому рядку
    # 4 - abs(i - 3)
    num_zeros = (middle_row + 1) - abs(i - middle_row)
    
    for j in range(N): # j -> номер стовпця
        if j < num_zeros:
            matrix[i][j] = 0
        else:
            matrix[i][j] = 1

# 3. Виведення масиву на екран
print("Результат заповнення масиву 7x7:")
for i in range(N):
    for j in range(N):
        # end="" друкує без пробілів і переносів рядка
        print(matrix[i][j], end="") 
    print() # Перехід на новий рядок після кожного рядка матриці

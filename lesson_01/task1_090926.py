# Студент: Авсеев Кирилл Александрович (Группа РПО 25-2)

# Task 1
A = True
B = False
F = A & B or A & ~B
print("Task 1:", F)

# Task 2
A = bool(int(input("A (0 или 1): ")))
B = bool(int(input("B (0 или 1): ")))
C = bool(int(input("C (0 или 1): ")))
F = (A or B) and (not B or C) and (not C)
print("Task 2:", F)

# Таблица истинности для F = (A or B) and (not B or C) and (not C):
# A B C | F
# 0 0 0 | 0
# 0 0 1 | 0
# 0 1 0 | 0
# 0 1 1 | 0
# 1 0 0 | 1
# 1 0 1 | 0
# 1 1 0 | 0
# 1 1 1 | 0

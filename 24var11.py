# s = open("24var11.txt").read().rstrip()
# ml = len(s)+1
# n = len(s)
# kA = 0
# l = 0
# for r in range(n):
#     if s[r] == "A":
#         kA += 1
#
#     while kA >500:
#         if s[l] == "A":
#             kA -= 1
#
#         l += 1
#     if kA >= 500:
#         ml = min(ml, r-l+1)
# print(ml)

# s = open("24var13.txt").read().rstrip()
# ml = 0
# n = len(s)
# kA = 0
# l = 0
# for r in range(n):
#     if s[r] == "A":
#         kA += 1
#
#     while kA >3:
#         if s[l] == "A":
#             kA -= 1
#
#         l += 1
#     if kA <= 3:
#         ml = max(ml, r-l+1)
# print(ml)


# with open("24var11.txt", "r") as f:
#     s = f.read().replace("\n", "").replace("\r", "")
#
# ml = len(s) + 1  # Инициализируем значением больше максимально возможной длины
# n = len(s)
# kA = 0
# l = 0
#
# for r in range(n):
#     if s[r] == "A":
#         kA += 1
#
#     # Пытаемся сократить окно слева, пока в нём остаётся не менее 500 символов 'A'
#     while kA >= 500:
#         ml = min(ml, r - l + 1)  # Обновляем минимум ДО сдвига левой границы
#         if s[l] == "A":
#             kA -= 1
#         l += 1
#
# print(ml)

#24-20
s = open("24var17-20.txt").read().rstrip()
ml = 0
n = len(s)
l=0
for r in range(n):
    # Если мы не на первом символе, проверяем пару с предыдущим символом
    if r > 0:
        pair = s[r - 1] + s[r]
        if pair in ['12','21','13','31']:
            # Запрещённая пара найдена: начинаем новую подстроку с текущего символа
            l = r
    # Длина текущей допустимой подстроки
    current_len = r - l + 1
    ml = max(ml, current_len)
print(ml)

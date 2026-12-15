# #Задание 19-1
# def game(s, h):
#     if s<=60 and h!=2:
#         return 0
#     if s>60 and h==2:
#         return 0
#     if s <= 60 and h==2:
#         return 1
#     if h%2!=0:
#         return game(s-3,h+1) or game(s-5,h+1) or game(s//4,h+1)#любой ход
#     else:#Ход победителя
#         return game(s-3, h+1) and game(s-5, h+1) and game(s//4, h+1)#найдется ход победы
#
#
# for s in range(61, 300):
#     h = 0
#     if game(s, h):
#         print(s)
#
#
# # #Задание 20-1
# def game(s, h):
#     if s<=60 and h!=3:
#         return 0
#     if s>60 and h==3:
#         return 0
#     if s <= 60 and h==3:
#         return 1
#     if h%2!=0:#Ход победителя
#         return game(s-3,h+1) and game(s-5,h+1) and game(s//4,h+1)#любой ход
#     else:#ход противника
#         return game(s-3, h+1) or game(s-5, h+1) or game(s//4, h+1)#найдется ход победы
#
# for s in range(61, 300):
#     h = 0
#     if game(s, h):
#         print(s)
#


# #Задание 21-1
# def game(s, h):
#     if s<=60 and h!=2:
#         return 0
#     if s>60 and h==2:
#         return 0
#     if s <= 60 and h==2:
#         return 1
#     if h%2!=0:
#         return game(s-3,h+1) or game(s-5,h+1) or game(s//4,h+1)#любой ход
#     else:#Ход победителя
#         return game(s-3, h+1) and game(s-5, h+1) and game(s//4, h+1)#найдется ход победы
#
#
# for s in range(61, 300):
#     h = 0
#     if game(s, h):
#         print(s)
# print("----")
# def game1(s, h):
#     if s<=60 and h!=4:
#         return 0
#     if s>60 and h>4:
#         return 0
#     if s <= 60 and (h==4 or h==2):
#         return 1
#     if h%2==0:#Ход победителя
#         return game1(s-3,h+1) and game1(s-5,h+1) and game1(s//4,h+1)#любой ход
#     else:#ход противника
#         return game1(s-3, h+1) or game1(s-5, h+1) or game1(s//4, h+1)#найдется ход победы
#
# for s in range(61, 300):
#     h = 0
#     if game1(s, h):
#         print(s)

# def gameOver(pos):
#     return pos <= 60
#
# def moves(pos):
#     return pos-3,pos-5,pos//4
#
# def win1(pos):
#     return not gameOver(pos) and any(gameOver(move) for move in moves(pos))
#
# def lose1(pos):
#     return all(win1(move) for move in moves(pos))
#
# def win2(pos):
#     return not win1(pos) and any(lose1(move) for move in moves(pos))
#
# def lose2(pos):
#     return all(win1(move) or win2(move) for move in moves(pos)) and any(win2(move) for move in moves(pos))
#
# for s in range(61, 300):
#     if lose2(s):
#         print(s)


# def gameOver(pos):
#     return sum(pos) >= 101
# def steps(pos):
#     x,y = pos
#     return (x+1,y), (x*2,y), (x,y+1), (x, y*2)
#
# def win1(pos):
#     return not gameOver(pos) and any(gameOver(step) for step in steps(pos))
#
# def lose1(pos):
#     return all(win1(step) for step in steps(pos))
#
# def win2(pos):
#     return not win1(pos) and any(lose1(step) for step in steps(pos))
#
# def lose2(pos):
#     return all(win1(step) or win2(step) for step in steps(pos)) and any(win2(step) for step in steps(pos))
#
# for s in range(300):
#     if lose2((7,s)):
#         print(s)
#
# def f(start, stop):
#     if start > stop:
#         return 0
#     if start == stop:
#         return 1
#     comA = f(start+1, stop)
#     x = str(start)
#     if x[-2] < x[-1]:
#         parts = [sym for sym in x]
#         parts[-2], parts[-1] = parts[-1], parts[-2]
#         x = int("".join(parts))
#         comB = f(x, stop)
#         return comA + comB
#     return comA
#
#
# print(f(101,154))


# f = open("24var01.txt")
# data = f.readline()
# f.close()
# c = data.split('S')
# res = []
# for i in c:
#     nechet = 0
#     for j in i:
#         if j.isdigit():
#             if int(j)%2==1:
#                 nechet+=1
#     if nechet >= 35:
#         res.append(len(i))
# print(max(res))


# f = open("24var01.txt")
# data = f.readline().strip()
# f.close()
#
# max_len = 0
# n = len(data)
#
# for i in range(n):
#     if data[i] == 'S':
#         odd_count = 0
#         j = i + 1
#         while j < n and data[j] != 'S':
#             if data[j].isdigit() and int(data[j]) % 2 == 1:
#                 odd_count += 1
#             if odd_count == 35:
#                 max_len = max(max_len, j - i + 1)
#             elif odd_count > 35:
#                 break
#             j += 1
#         # проверка случая, когда 35 нечётных уже набрано и строка кончилась без S
#         if odd_count == 35:
#             max_len = max(max_len, j - i)
#
# print(max_len)




# f = open("24var02.txt")
# line = f.readline()
# f.close()
#
# ans = 0
# n = len(line)
# for i in range(n):
#     if line[i] == 'L':
#         even = 0
#         j = i + 1
#         while j<n and line[j] != 'L':
#             if line[j].isdigit() and int(line[j])%2==0:
#                 even += 1
#             if even == 14:
#                 ans = max(ans, j-i+1)
#             if even >14 :
#                 break
#             j += 1
#
#         if even == 14:

# s = open("24var03.txt").read().strip()
# n = len(s)
# ans = 0
#
# for i in range(n):
#     count1 = 0
#     countCAT = 0
#     for j in range(i, n):
#         # Считаем единицу, если она есть
#         if s[j] == '1':
#             count1 += 1
#
#         # Если единиц стало больше 700 — дальше для этого начала i нет смысла
#         if count1 > 700:
#             break
#
#         # Проверяем, заканчивается ли CAT ровно в позиции j (то есть подстрока s[j-2:j+1] == 'CAT')
#         is_cat_at_end = False
#         if j >= i + 2 and s[j-2:j+1] == 'CAT':
#             is_cat_at_end = True
#             countCAT += 1
#
#         # Если ровно 700 единиц, отрезок оканчивается на CAT и CAT внутри не менее 4
#         if count1 == 700 and is_cat_at_end and countCAT >= 4:
#             ans = max(ans, j - i + 1)
#
# print(ans)
#
# import bisect
#
# # Читаем весь файл целиком и убираем лишние пробелы/переносы
# s = open("24var03.txt").read().strip()
# n = len(s)
#
# # 1. Запоминаем все позиции, где начинается "CAT"
# cat_positions = []
# for i in range(n - 2):
#     if s[i:i + 3] == 'CAT':
#         cat_positions.append(i)
#
# # 2. Строим префиксные суммы для количества единиц
# # prefix_ones[k] = сколько символов '1' в s[0:k]
# prefix_ones = [0] * (n + 1)
# for i in range(n):
#     prefix_ones[i + 1] = prefix_ones[i] + (1 if s[i] == '1' else 0)
#
# ans = 0
#
# # 3. Перебираем все возможные начала отрезка [start, end)
# for start in range(n):
#     # Нам нужно ровно 700 единиц в отрезке
#     target = prefix_ones[start] + 700
#
#     # Ищем все концы end, где количество единиц ровно 700
#     left = bisect.bisect_left(prefix_ones, target, lo=start)
#     right = bisect.bisect_right(prefix_ones, target, lo=start)
#
#     # Проверяем все такие концы
#     for end in range(left, right):
#         # Отрезок должен оканчиваться на "CAT" (последние 3 символа)
#         if end - start >= 3 and s[end - 3:end] == 'CAT':
#             # Считаем, сколько "CAT" полностью лежит внутри [start, end)
#             # CAT начинается в позиции p и занимает [p, p+2], значит p <= end-3
#             l_idx = bisect.bisect_left(cat_positions, start)
#             r_idx = bisect.bisect_left(cat_positions, end - 2)  # первый CAT, который уже не входит
#             count_cat = r_idx - l_idx
#
#             if count_cat >= 4:
#                 ans = max(ans, end - start)
#
# print(ans)
#
# s = open("24var03.txt").readline().strip()
# left  = 0
# count1 = 0
# countCAT = 0
# maxL = 0
# for right in range(len(s)):
#     if s[right] == '1':
#         count1 +=1
#
#     if (right - left) >=2 and s[right-2:right+1] == "CAT":
#         countCAT +=1
#
#     while count1 > 700:
#         if s[left] == '1':
#             count1 -= 1
#         if s[left:left+3] == "CAT":
#             countCAT -=1
#
#         left +=1
#
#     if count1 == 700 and countCAT >= 4:
#         if s[right-2:right+1] == "CAT":
#             maxL = max(maxL, right-left+1)
# print(maxL)

#
# s = open("24var07.txt").read().rstrip()
# znak = "-*"
# n = len(s)
# left = 0
# maxL = 0
# zero = False
# for right in range(n):
#     if s[right] in znak:
#         if right == 0 or s[right-1] in znak:
#             left = right + 1
#         zero = False
#     else:
#         if zero == True:
#             left = right
#         zero = s[right] == '0' and left==right
#         if right>0 and s[right-1] in znak:
#             zero = s[right] == '0'
#         maxL = max(maxL, right-left+1)
#
# print(maxL)

s = open("24var07.txt").read().rstrip()
znak = "-*"  # Допустимые знаки операций
n = len(s)
left = 0  # Левая граница текущего окна
maxL = 0  # Максимальная длина найденной последовательности
zero = False  # Флаг для отслеживания нуля

for right in range(n):
    if s[right] in znak:  # Если текущий символ — знак
        # Если знак стоит в начале или после другого знака
        if right == 0 or s[right-1] in znak:
            left = right + 1  # Сдвигаем левую границу
        zero = False  # Сброс флага нуля
    else:  # Если текущий символ — цифра
        # Если встретили второй ноль подряд
        if zero:
            left = right  # Сдвигаем левую границу
        # Проверяем, является ли текущий символ нулём в начале
        zero = s[right] == '0' and left == right
        # Проверяем, стоит ли ноль после знака
        if right > 0 and s[right-1] in znak:
            zero = s[right] == '0'
        # Обновляем максимальную длину
        maxL = max(maxL, right - left + 1)

print(maxL)











#25-7-6-8-18-19-20
#поиск делителей
#поиск суммы делителей, заканчивающихся на 3
# def divs(x):
#     d = []
#     for i in range(2,int(x**0.5)+1):
#         if x%i==0:
#             d.append(i)
#             if x//i != i:
#                 d.append(x//i)
#     d = sorted(d)
#     return d
#
# n = 800_001
# k = 0
# while k!=5:
#     r = sum(divs(n))
#     if r%10 == 3:
#         print(n, r)
#         k = k + 1
#     n = n+1

#поиск суммы максимального и минимального делителей, оканчивающихся на 6
# def divs(x):
#     d = []
#     for i in range(2,int(x**0.5)+1):
#         if x%i==0:
#             d.append(i)
#             if x//i != i:
#                 d.append(x//i)
#     d = sorted(d)
#     return d
#
# n = 1_000_001
# k = 0
# while k!=5:
#     d = divs(n)
#     if len(d) == 0:
#         m = 0
#     else:
#         m = max(d)+min(d)
#     if m%10 == 6:
#         print(n, m)
#         k = k + 1
#     n = n+1


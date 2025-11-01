# n=1203102939124092340242428034203482342
# d = 3
# while d > 0:
#     m = int(input())
#     if  m == n:
#         print("Dung")
#         break
#     else:
#         d -= 1
#         print("sai r ku")
#     if d == 0:
#         print("Cook")
# mn= 123
# n=int(input())
# while n != mn:
#     if n < mn:
#         print("Qua be!")
#         n=int(input())
#     else:
#         print("Qua lon!")
#         n=int(input())
#     if n == mn:
#         print("Luck")
#         break
n=100
m=int(input())
while True:
    if 1 < m < n:
        while 1 < m <= n:
            print(m)
            m = m + 1
        break
    else:
        print("nhap so trong khoang 1 - 100")
        m = int(input())


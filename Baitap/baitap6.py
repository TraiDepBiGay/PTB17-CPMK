# n =int(input("Nhập số nguyên dương n:  "))
# s = 0
# for i in range(1,n):
#     if i%2 == 0:
#         s += i
# print(s)

n =int(input("Nhập số nguyên dương n:  "))
s = []
for i in range(1,n):
    if i%2 == 0:
        s.append(i)
print(s)
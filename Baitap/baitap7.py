# n = int(input("Nhập n: "))
# s= 0
# i = 1
# a = []

# while s <= n:
#     s += i
#     a.append(i)
#     i += 1

# print("Dãy số ngắn nhất:", *a)
n = "123127398123198237198273918231"  # tạo biến password cho trước

while True:
    m = input("Nhập mật khẩu: ")
    if m == n:
        print("Đăng nhập thành công")
        break
    else:
        print("Mật khẩu không chính xác. Vui lòng nhập lại.")
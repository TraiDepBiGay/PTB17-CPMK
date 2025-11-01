a=int(input("Nhập số thứ 1 để so sánh: "))
b=int(input("Nhập số thứ 2 để so sánh: "))
c=a-b
if c < 0:
    print("a bé hơn b")
elif c > 0:
    print("a lớn hơn b")
elif c == 0:
    print("a bằng b")
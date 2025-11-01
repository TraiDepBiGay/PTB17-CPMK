a=int(input("Nhập cạnh của tam giác: "))
b=int(input("Nhập cạnh của tam giác: "))
c=int(input("Nhập cạnh của tam giác: "))
if a >= b+c or b >= a+c or c >= a+b:
    print("Không là tam giác")
elif a == c or a == b or a == c or b == c:
    print("Tam giác cân")
elif a**2 == b**2 + c**2 or b**2 == a**2 + c**2 or c**2 == a**2 + b**2:
    print("Tam giác vuông")
elif a == b == c:
    print("Tam giác đều")
else:
    print("Tam giác thường")
    
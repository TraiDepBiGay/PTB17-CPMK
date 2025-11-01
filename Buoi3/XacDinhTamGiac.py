a=int(input())
b=int(input())
c=int(input())
if a==b and b==c and a==c:
    print("Đây là tam giác đều")
elif a==b or a==c or b==c:
    print("Đây là tam giác cân")
else:
    print("Đây là tam giác vuông")
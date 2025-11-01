input("Học sinh: ")
n=float(input("Nhập số tiền VNĐ để đổi qua USD: "))
a=int(input("Nhập chiều dài của HCN: "))
b=int(input("Nhập chiều rộng của HCN: "))
c=(a+b)*2
d=a*b
u=n/25000
m=float(input("Toán: "))
l=float(input("Văn: "))
t=(m+l)/2
print("Điểm trung bình:", t)
print("Bạn có", u,"USD khi đổi từ", n,"VNĐ")
print("Chu vi HCN là:",c)
print("Diện tích HCN là:", d)
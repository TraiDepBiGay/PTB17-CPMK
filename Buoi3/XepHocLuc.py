x=input("Nhập tên:")
e=int(input("Nhập điểm môn Anh: "))
m=int(input("Nhập điểm môn Toán: "))
l=int(input("Nhập điểm môn Văn: "))
a=int(input("Nhập số tuổi: "))
b=(e+m+l)/3
if a => 6 and a <= 10 and b <= 60:
    print(x,"sẽ vô cấp 1 với học lực yếu")
elif a=> 6 and a <= 10 and b >60 and b <= 89:
    print(x,"sẽ vô cấp 1 với học lực giỏi")
 elif a=> 6 and a <= 10 and b => 90:
    print(x,"sẽ vô cấp 1 với học lực xuất sắc")
elif a=> 11 and a <= 14 and b <= 60:
    print(x,"sẽ vô cấp 2 với học lực yếu")
elif a=> 11 and a <= 14 and b > 60 and b <= 89:
    print(x,"sẽ vô cấp 2 với học lực giỏi")
elif a=> 11 and a <= 14 and b => 90:
    print(x,"sẽ vô cấp 2 với học lực xuất sắc")
elif a => 15 and a<= 18 and b <= 60:
    print(x,"sẽ vô cấp 3 với học lực yếu")
elif a => 15 and a<=18 and b > 60 and b <= 89:
    print(x,"sẽ vô cấp 3 với học lực giỏi")
elif a => 15 and a<=18 and b => 90:
    print(x,"sẽ vô cấp 3 với học lực xuất sắc")
elif a > 18 and b <= 60:
    print(x,"sẽ vô đại học với học lực yếu")
elif a > 18 and b > 60 and b <= 89:
    print(x,"sẽ vô đại học với học lực giỏi")
elif a > 18 and b => 90:
    print(x,"sẽ vô đại học với học lực xuất sắc")
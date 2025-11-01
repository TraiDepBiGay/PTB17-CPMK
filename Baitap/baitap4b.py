an = float(input("Nhập chiều cao của An (cm): "))
minh = float(input("Nhập chiều cao của Minh (cm): "))
lan = float(input("Nhập chiều cao của Lan (cm): "))
if an >= minh and an >= lan:
    print("An là người cao nhất")
elif minh >= an and minh >= lan:
    print("Minh là người cao nhất")
else:
    print("Lan là người cao nhất")

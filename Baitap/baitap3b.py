s=int(input("Nhập số giây:"))
h=s//3600
s=s%3600
m=s//60
g=s%60
print(h,"giờ", m,"phút", g,"")
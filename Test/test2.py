d, m, y = map(int, input("Nhập ngày/tháng/năm: ").split("/"))
n = y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)
n_t_t = [0, 31, 29 if n else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if 1 <= m <= 12 and 1 <= d <= n_t_t[m]:
    print("Ngày hợp lệ")
else:
    print("Ngày không hợp lệ")
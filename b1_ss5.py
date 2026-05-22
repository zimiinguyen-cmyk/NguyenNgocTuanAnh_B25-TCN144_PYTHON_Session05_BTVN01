branch_count = int(input("Nhập sô lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhanh {branch}, thang {month}: "))
for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, tháng {month}: "f"{revenue} triệu đồng")

# Chương trình hiện tại bị sai ở sử dụng vòng lặp lồng nhau
# Thay đổi vị trí 
# Vòng lặp ngoài: duyệt theo chi nhánh
# Vòng lặp trong: duyệt theo tháng
# Con lai chua sua duoc
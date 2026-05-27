max_value = 0
min_value = 0
total_bill = int(input("Nhập số lượng hóa đơn trong ca:"))

for i in range(1, total_bill + 1):
    value = int(input(f"Nhập giá trị hóa đơn {i}:"))
    if (i == 1):
        min_value = value
    if (value > max_value):
        max_value = value
    if (value < min_value):
        min_value = value
print("Hóa đơn có giá trị cao nhất:", max_value)
print("Hóa đơn có giá trị thấp nhất:", min_value)
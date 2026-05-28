# Cau 1
stock = int(input("Nhập số lượng tồn kho: "))
if stock >= 50:
    print("Tình trạng: Hàng đầy kho")
elif stock >= 10:
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")

# Cau 2
total_error_product = 0
while True:
    error_product = int(input("Nhập số lượng hàng lỗi của quầy: "))
    if error_product == -1:
        break
    else:
        total_error_product = total_error_product + error_product

print(f"Tổng số hàng lỗi thu hồi trong ngày là: {total_error_product}")

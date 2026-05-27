total_invoice = int(input("Nhập tổng hóa đơn ban đầu: "))
if (total_invoice >= 500000):
    discount = total_invoice * 0.1
    total_invoice -= discount
    print("Bạn được giảm giá 10%: ", discount)
print("Tổng hóa đơn sau khi giảm giá: ", total_invoice)

print("số tiền khách phải trả là sau khi giảm giá: ", total_invoice)
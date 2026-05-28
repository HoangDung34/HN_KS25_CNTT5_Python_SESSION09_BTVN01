'''
1. Phân tích lỗi
    1.1. Sau khi chạy dòng lệnh dưới đây, danh sách delivery_orders thay đổi như thế nào?
        Sau khi chạy dòng lệnh thì "GE00" được thêm vào đầu danh sách
    1.2. Vì sao dòng sau sửa sai đơn hàng cần cập nhật?
        DO sau khi thêm đơn và đầu mảng vị trị index cũng thay đổi nên mới sửa sai đơn hàng
    1.3. Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index nào?
        G002 đang ở index = 2
    1.4. Vì sao dòng sau gây lỗi?
        Trong danh sách không có 3 nên báo lỗi
    1.5. Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?
        Xóa theo giá trị
    1.6. Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?
        delivery_orders.remove("GE003-CANCEL")
    1.7. Phương thức pop() có tác dụng gì?
        trả về giá trị vừa xóa
    1.8. Vì sao chương trình báo lỗi khi in biến transferred_order?
        VÌ chưa tạo biến transferred_order
    1.9. Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh như thế nào?
        transferred_order = delivery_orders.pop()
'''
# 2. Sửa code


# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove("GE003-CANCEL")

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)
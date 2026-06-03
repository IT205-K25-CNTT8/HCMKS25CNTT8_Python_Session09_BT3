# Input:
# - Người dùng nhập lựa chọn menu (có thể nhập sai: chữ, số ngoài 1-4)
# - Nhập mã đơn hàng (có thể viết thường, có khoảng trắng)
# Output:
# - In danh sách đơn hàng
# - Thông báo thêm/xóa thành công hoặc lỗi
# - Thoát chương trình khi chọn 4

# Ý tưởng làm:
# - Dùng while True để chạy menu liên tục
# - Dùng list để lưu đơn hàng
# - Dùng strip() + upper() để chuẩn hóa dữ liệu
# - Kiểm tra tồn tại bằng "in"
# - Bắt lỗi nhập sai bằng try/except

# Luồng chương trình (viết kiểu dễ hiểu):
# lặp vô hạn:
#   in menu
#   nhập lựa chọn
#   nếu sai, báo lỗi
#   nếu 1, in danh sách
#   nếu 2, nhập mã chuẩn hóa thêm vào list
#   nếu 3, nhập mã chuẩn hóa kiểm tra rồi xóa
#   nếu 4, break

order_list = ["GE001", "GE002", "GE003"]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    choice = int(choice)
    if choice == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for i in range(len(order_list)):
                print(f"{i+1}. {order_list[i]}")

    elif choice == 2:
        new_order = input("Nhập mã đơn hàng mới: ")
        new_order = new_order.strip().upper()

        if new_order == "":
            print("Mã đơn hàng không hợp lệ!")
        else:
            order_list.append(new_order)
            print("Đã thêm đơn hàng.")

    elif choice == 3:
        delete_order = input("Nhập mã đơn hàng cần xóa: ")
        delete_order = delete_order.strip().upper()

        if delete_order in order_list:
            order_list.remove(delete_order)
            print("Đã xóa đơn hàng.")
        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")

    elif choice == 4:
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
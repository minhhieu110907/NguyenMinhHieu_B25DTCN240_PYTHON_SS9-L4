order_list = [
    "GE001 - PENDING",
    "GE002 - ASSIGNED",
    "GE003 - DELIVERING"
]

status_list = []
while True:
    choice = int(input(f"""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
Nhập vào lựa chọn của bạn:
"""))
    if choice == 1:
        if len(order_list) != 0:
            print("Danh sách đơn hàng hiện tại:")
            for i,order in enumerate(order_list, start = 1):
                print(f"{i}: {order}")
        else:
            print("Danh sách đơn hàng hiện đang trống.")

    elif choice == 2:
        while True:
            choose = int(input(f"""
----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính
Nhập vào lựa chọn của bạn:
"""))
            if choose == 1:
                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                status = input("Nhập trạng thái đơn hàng: ").strip().upper()

                if order_code == "" or status == "":
                    print("Mã đơn hàng hoặc trạng thái không được để rỗng!")
                    continue
                else:
                    order = order_code + " - " + status
                    order_list.append(order)
                    print("Đã thêm thành công đơn hàng vào danh sách đơn!")
            
            elif choose == 2:
                position = input("Nhập vị trí đơn hàng cần sửa: ")
                if not position.isdigit():
                    print("Vị trí không hợp lệ!")

                position = int(position)

                if position > len(order_list) or position < 1:
                    print("Vị trí không hợp lệ")
                    continue

                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                status = input("Nhập trạng thái đơn hàng: ").strip().upper()

                if order_code == "" or status == "":
                    print("Mã đơn hàng hoặc trạng thái không được để rỗng!")
                    continue
                else:
                    order = order_code + "-" + status

                order_list[position - 1] = order
                print("Cập nhật thành công!")

                    
            elif choose == 3:
                position = input("Nhập vị trí đơn hàng cần xoá: ")
                if not position.isdigit():
                    print("Vị trí không hợp lệ!")

                position = int(position)
                if position > len(order_list) or position < 1:
                    print("Không tồn tại đơn hàng ở vị trí này")
                    continue

                
                deleted_order = order_list.pop(position - 1)
                print("Xoá thành công!")
                print("Đơn hàng vừa bị xoá: ", deleted_order)
            elif choose == 4:
                break
            

    elif choice == 3:
        for order in order_list:
            code, status = order.split(" - ")
            status_list.append(status)

        distinct_status = set(status_list)
        print("\n--- THỐNG KÊ SỐ ĐƠN HÀNG ---")

        for status in distinct_status:      
            count_number = status_list.count(status)
            print(f"{status}: {count_number} đơn")

    elif choice == 4:
        print("Thoát chương trình.")
        break

    elif choice not in [1,2,3,4]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
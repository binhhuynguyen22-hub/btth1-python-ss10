"""
INPUT: ĐỀ BÀI CHO CÁI GÌ
+ QUẢN LÍ GIỎ HÀNG
+ CHO GIỎ HÀNG BAN ĐẦU LÀ DANH SÁCH
+ CHO NGƯỜI DÙNG NHẬP LỰA CHỌN: DÙNG WHILE
    +1. HIỂN THỊ SẢN PHẨM VÀ TÍNH TỔNG TIỀN
    +2. THÊM MỚI SẢN PHẨM/ CỘNG DỒN SỐ LƯỢNG
    +3. CẬP NHẬT SỐ LƯỢNG CỦA MỘT SẢN PHẨM
    +4. XÓA SẢN PHẨM KHỎI GIỎ HÀNG
    +5. THOÁT CHƯƠNG TRÌNH

OUTPUT:
    THỰC HIỆN CÁC CHỨC NĂNG THEO ĐỀ BÀI
"""

cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

choice = 0

while choice != "5":
    print("""
========== SHOPEE CART MANAGEMENT SYSTEM ==========

1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
""")

    choice = input("Nhập vào lựa chọn: ")

    match choice:

        case "1":
            print("\n--- CHI TIẾT GIỎ HÀNG ---")

            total_quantity = 0
            total_price = 0

            print(f"{'STT':<5} | {'Mã SP':<7} | {'Tên Sản Phẩm':<25} | {'SL':<5} | {'Đơn giá':<12} | {'Thành tiền'}")
            print("-" * 95)

            for index, item in enumerate(cart_items):
                thanh_tien = item[2] * item[3]

                total_quantity += item[2]
                total_price += thanh_tien

                print(f"{index + 1:<5} | {item[0]:<7} | {item[1]:<25} | {item[2]:<5} | {item[3]:<12} | {thanh_tien}")

            print("-" * 95)

            print(f"=> Tổng số lượng sản phẩm: {total_quantity}")
            print(f"=> Tổng tiền thanh toán: {total_price}")

        case "2":
            product_id = input("Nhập mã sản phẩm: ")
            product_name = input("Nhập tên sản phẩm: ")
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

            if quantity <= 0 or price < 0:
                print("Số lượng hoặc đơn giá không hợp lệ")

            else:
                found = False

                for item in cart_items:
                    if item[0] == product_id:
                        item[2] += quantity
                        found = True
                        print("Đã cộng dồn số lượng")
                        break

                if not found:
                    cart_items.append([
                        product_id,
                        product_name,
                        quantity,
                        price
                    ])

                    print("Thêm sản phẩm thành công")

        case "3":
            product_id = input("Nhập mã sản phẩm cần cập nhật: ")
            new_quantity = int(input("Nhập số lượng mới: "))

            if new_quantity <= 0:
                print("Số lượng không hợp lệ")

            else:
                found = False

                for item in cart_items:
                    if item[0] == product_id:
                        item[2] = new_quantity
                        found = True
                        print("Cập nhật thành công")
                        break

                if not found:
                    print("Mã sản phẩm không tồn tại")

        case "4":
            product_id = input("Nhập mã sản phẩm cần xóa: ")

            found = False

            for item in cart_items:
                if item[0] == product_id:
                    cart_items.remove(item)
                    found = True
                    print("Xóa sản phẩm thành công")
                    break

            if not found:
                print("Mã sản phẩm không tồn tại")

        case "5":
            print("Thoát chương trình")

        case _:
            print("Lựa chọn không hợp lệ")
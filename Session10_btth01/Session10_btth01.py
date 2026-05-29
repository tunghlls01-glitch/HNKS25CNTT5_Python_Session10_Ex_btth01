"""
- Input:
    choice (int) để nhập các lệnh menu
    product_id (str) để nhập mã sản phẩm 
    name_product (str) để nhập tên sản phẩm
    quality (int) để nhập sô lượng sản phẩm
    price_product (float) để nhập giá tiền sản phẩm 
    new_quality_product (int) nhập số lượng mới sản phẩm 
- Output:
    hiển thị menu
    hiển thị danh sách sản phẩm 
    hiển thị thông báo thêm, sửa, xóa thành công
    hiển thị lỗi 
- phân tích:
    - các bước để làm và các phương thức để dùng:
        B1: tạo list để lưu
        B2: tạo menu sử dụng while True nhập đi nhập lại đến đúng
        B3: tạo các chức năng để chạy dùng match case
            3.1: xem giỏ hàng: dùng for duyệt qua mảng dùng enumerate() để lấy giá trị và index
            3.2: - thêm sản phẩm / cộng dồn số lượng: nhập sản phẩm chuẩn hóa dữ liệu strip(), upper()
                    - dùng for để duyệt lấy ra mã để so sánh mã nhập có thì tăng số lượng, không có thì thêm vào mảng append()
            3.3: - cập nhật số lượng: đầu tiên nhập mã sản phẩm muốn sửa số lượng
                    for duyệt lấy vị trí để kiểm tra xem mã đó không
                    + tìm thấy : nhập số lượng sửa:
                                    + nếu số lượng nhập âm thông báo lỗi
                                    + còn nhập đúng điều kiện: sửa số lượng tại mã đó
                    + không có mã đó in ra lỗi không có mã đó 
            3.4: nhập mã sản phẩm: 
                + không có thông báo lỗi
                + nếu có mã: Xóa sản phẩm tại vị trí mã đó dùng pop()
            3.5: in thông báo và break thoát vòng lặp
            3.6: default dùng case_      
"""
cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    try:
        choice = int(input("""
    ==============================================
             SHOPEE CART MANAGEMENT SYSTEM
    ==============================================
        1. Xem chi tiêt giỏ hàng & Tính tổng tiên
        2. Thêm sản phẩm mới / Cộng dôn sô lượng
        3. Cập nhật sô lượng của một sản phẩm
        4. Xóa sản phẩm khỏi giỏ hàng
        5. Thoát chương trình
    ==============================================
        Mời bạn chọn chức năng (1-5):
    ==============================================
    """))
    except:
        print("Mời bạn nhập lại!")
        continue
    match choice:
        case 1:
            total_quality = 0
            total_monney = 0
            print("--- CHI TIẾT GIỎ HÀNG ---")
            print("STT | Mã SP | Tên Sản Phẩm     | SL | Đơn giá      | Thành tiền ")
            print("----------------------------------------------------------------")
            for index, value in enumerate(cart_items):
                print(f"{index + 1} | {value[0]} | {value[1]} | {value[2]} | {value[3]:,}đ | {(value[2] * value[3]):,}đ")
                total_quality += value[2]
                total_monney += (value[2] * value[3])
            print("----------------------------------------------------------------")
            print(f"Tổng sản phẩm {total_quality}")
            print(f"Tổng tiền thanh toán: {total_monney:,}đ")
        case 2: 
            product_id = input("Mời bạn nhập mã sản phẩm: ").strip().upper()
            flag = False
            for index, value in enumerate(cart_items):
                if product_id == value[0]:
                    while True:
                        quality = int(input(f"Mời bạn nhập số lượng sản phẩm muốn thêm {product_id}: "))
                        if quality <= 0:
                            print("Nhập số lượng không được âm hay 0 sản phẩm")
                            continue
                        value[2] += quality
                        print("Sản phẩm đã có tăng số lương lên")
                        flag = True
                        break
                    break
            if not flag:
                name_product = input("Mời bạn nhập tên sản phẩm: ")
                while True:
                    quality = int(input("Mời bạn nhập số lượng sản phẩm: "))
                    if quality <= 0:
                        print("yêu cầu nhập lại số lượng")
                        continue
                    else: 
                        break
                while True:
                    price_product = float(input("Nhập giá tiền sản phẩm: ")) 
                    if price_product <=0:
                        print("yêu cầu nhập lại số lượng")
                        continue
                    else:
                        break
                new_product = [product_id, name_product, quality, price_product]
                cart_items.append(new_product)
                print("Sản phẩm đã được thêm thành công")
        case 3:
            product_id = input("Mời bạn nhập mã sản phẩm: ").strip().upper()
            flag = False 
            for index, value in enumerate(cart_items):
                if product_id == value[0]:
                    flag = True
                    new_quality_product = int(input("Mời bạn nhập số lượng sản phẩm: "))
                    if new_quality_product <= 0: 
                        print("Số lượng không thể âm")
                        break
                    value[2] = new_quality_product
                    print("Cấp nhật số lượng thành công")
                    break
            if not flag:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case 4:
            product_id = input("Mời bạn nhập mã sản phẩm: ").strip().upper()
            flag = False
            for index, value in enumerate(cart_items):
                if product_id == value[0]:
                    save_delete = cart_items.pop(index)
                    print(f"Xóa sản phẩm {save_delete[0]} thành công ")
                    flag = True
                    break
            if not flag:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Không có lựa chọn này")
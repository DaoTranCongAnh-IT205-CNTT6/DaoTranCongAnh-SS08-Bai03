while True:
    print("+===========================================================+\n" \
    "|          HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS        |\n" \
    "+=================================================================+\n" \
    "|  1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê               |\n" \
    "|  2. Chuẩn hóa mã đơn hàng                                       |\n" \
    "|  3. Ẩn số điện thoại khách hàng                                 |\n" \
    "|  4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng         |\n" \
    "|  5. Thoát chương trình                                          |\n" \
    "+=================================================================+")

    choice = input("> Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":
            sender_name = input("Nhập tên người gửi: ")
            sender_phone = input("Nhập vào số điện thoại: ")
            sender_address = input("Nhập địa chỉ lấy hàng: ")
            recipient_name = input("Nhập tên người nhận: ")
            recipient_phone = input("Nhập số điện thoại người nhận: ")
            Delivery_address = input("Nhập vào địa chỉ lấy hàng: ")
            Delivery_notes = input("Nhập ghi chú giao hàng: ")

            print(f"Tên người gửi: {sender_name.strip().title()}")
            print(f"Tên người nhận: {recipient_name.strip().title()}")
            print(f"Địa chỉ lấy hàng: {sender_address.replace(" ","")}")
            print(f"Địa chỉ giao hàng: {Delivery_address.replace(" ","")}")
            print(f"Ghi chú giao hàng: {Delivery_notes.strip()}")
            print(f"Độ dài ghi chú giao hàng: {len(Delivery_notes)}")
            space_count = len(Delivery_notes.split())
            print(f"Số lượng từ trong ghi chú giao hàng: {space_count}")
            print(f"Ghi chú giao hàng dạng chữ hoa: {Delivery_notes.upper()}")
            print(f"Ghi chú giao hàng dạng chữ thường: {Delivery_notes.lower()}")
        case "2":
            order_code = input("Nhập vào mã đơn hàng: ")

            if(" " in order_code):
                order_code = order_code.replace(" ","-")
            
            if(order_code.startswith("GRAB-")):
                print(f"Mã sau khi chuẩn hóa là: {order_code.strip().upper()}")
            else: 
                print(f"Mã sau khi chuẩn hóa là: GRAB-{order_code.strip().upper()}")
        case "3":
            flag = 0 
            if (sender_phone == "" and recipient_phone == ""):
                print("Số điện thoại không được rỗng")
                continue
            else:
                flag = 1

            if (sender_phone.isdigit() and recipient_phone.isdigit()):
                flag = 1
            else: 
                print("Số điện thoại chỉ được chứa chữ số")
                continue

            if (len(sender_phone) == 10 and len(recipient_phone) == 10):
                flag = 1
            else:
                print("Số điện thoại phải có đúng 10 ký tự")
                continue

            if (flag == 1):
                masked_sender_phone = sender_phone[:3] + "*****" + sender_phone[-2:]
                masked_recipient_phone = recipient_phone[:3] + "*****" + recipient_phone[-2:]

                print(f"SĐT người gửi: {masked_sender_phone}")
                print(f"SĐT người nhận: {masked_recipient_phone}")
        case "4":
            find_note = input("Nhập từ cần tìm vào: ")
            replace_note = input("Nhập vào từ vần thay thế: ")
            count_note = Delivery_notes.count(find_note)

            if(find_note in Delivery_notes):
                Delivery_notes = Delivery_notes.replace(find_note, replace_note)
                print(f"Số lần xuất hiện của từ khóa: {count_note}")
                print(f"Ghi chú đơn hàng sau khi thay thế: {Delivery_notes}")
        case "5":
            print("Thoát !")
            break
        case _:
            print("Lựa chọn ko hợp lệ !")

            

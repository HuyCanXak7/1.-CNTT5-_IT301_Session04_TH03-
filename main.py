
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def check_menu():
    while True:
        print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
        choice = input("Chọn: ").strip()

        if choice == "1":
            try:
                code = normalize(input("Mã vận đơn: "))
                if is_valid(code):
                    print(f"Mã {code} hợp lệ.")
                else:
                    print(f"Mã {code} sai chữ số kiểm tra.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            return

        elif choice == "2":
            try:
                body = input("9 chữ số đầu: ").strip()
                digit = check_digit(body)
                print(f"Mã đầy đủ: JT{body}{digit}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            return

        else:
            print("Lựa chọn không hợp lệ.")
            return


def receive_menu(parcels):
    code = input("Mã vận đơn: ")
    name = input("Người nhận: ")

    try:
        parcel = receive(parcels, code, name)
        print(f"Đã nhận {parcel[0]} cho {parcel[1]}. Có {len(parcels)} đơn.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def batch_menu():
    text = input("Nhập các mã vận đơn cách nhau bởi dấu phẩy: ")
    codes = text.split(",")
    invalid = invalid_codes(codes)
    total = len(codes)
    valid = total - len(invalid)

    print(f"Hợp lệ {valid}/{total} mã.")
    if invalid:
        print("Mã sai: " + ", ".join(invalid))


def show_parcels(parcels):
    print("Danh sách đơn đã nhận:")
    for index, parcel in enumerate(parcels, start=1):
        print(f"{index}. {parcel[0]} | {parcel[1]}")


def main():
    parcels = make_parcels()

    while True:
        print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
        print("1. Kiểm tra mã vận đơn")
        print("2. Nhận đơn")
        print("3. Kiểm tra lô mã của đối tác")
        print("4. Xem đơn đã nhận")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            check_menu()
        elif choice == "2":
            receive_menu(parcels)
        elif choice == "3":
            batch_menu()
        elif choice == "4":
            show_parcels(parcels)
        elif choice == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

"""Chương trình menu dòng lệnh kiểm tra mẫu in Sapo. Chạy: python main.py"""
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def show_templates(templates):
    """Chức năng 1: in các mẫu, đánh số từ 1."""
    if not templates:
        print("Chưa có mẫu in nào.")
    for number, template in enumerate(templates, start=1):
        print(f"{number}. {template}")


def add_new_template(templates):
    """Chức năng 2: đọc một mẫu, chỉ thêm khi hợp lệ; không thì in lỗi."""
    try:
        text = input("Mẫu in: ")
        add_template(templates, text)
        print(f"Đã thêm mẫu {len(templates)}.")
    except ValueError as error:
        print(f"Lỗi: {error}")
    except EOFError:
        pass


def check_one_template():
    """Chức năng 3: menu phụ chọn cách kiểm tra rồi kiểm tra một mẫu (không thêm vào danh sách)."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
    try:
        mode = input("Chọn cách kiểm tra: ").strip()
        if mode not in ("1", "2"):
            print("Lựa chọn không hợp lệ.")
            return
        text = clean(input("Mẫu in: "))     # dữ liệu sai (trống, quá dài) báo ValueError
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    except EOFError:
        return
    if mode == "1":
        print("Hợp lệ" if is_balanced(text) else "Không hợp lệ")
    else:
        error_message = check_template(text)
        print("Hợp lệ" if error_message is None else error_message)


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    templates = make_templates()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
        except EOFError:                    # hết dữ liệu nhập thì thoát êm, không báo lỗi
            break
        if choice == "1":
            show_templates(templates)
        elif choice == "2":
            add_new_template(templates)
        elif choice == "3":
            check_one_template()
        elif choice == "4":
            print("Đã lưu các mẫu in. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()

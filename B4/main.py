"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    s = input(prompt).strip()
    if not s.isascii():
        raise ValueError("Vị trí phải là số nguyên")
    try:
        return int(s)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            if not route:
                print("Lộ trình đang trống.")
            else:
                print(" -> ".join(f"{i}. {name}" for i, name in enumerate(route, 1)))
        elif choice == "2":
            try:
                pos = read_pos("Vị trí chèn: ")
                name = input("Tên điểm dừng: ")
                moved = insert_stop(route, pos, name)
                print(f"Đã chèn vào vị trí {pos} (dịch {moved} điểm).")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == "3":
            try:
                pos = read_pos("Vị trí xóa: ")
                name, moved = remove_stop(route, pos)
                print(f"Đã xóa {name} (dịch {moved} điểm).")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == "4":
            print("1. Đảo ngược lộ trình  2. Bắt đầu từ điểm thứ k")
            sub = input("Chọn: ").strip()
            if sub == "1":
                swaps = reverse_route(route)
                print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
            elif sub == "2":
                try:
                    k = read_pos("Vị trí bắt đầu: ")
                    swaps = rotate_route(route, k)
                    print(f"Đã xoay ({swaps} lần đổi chỗ).")
                except ValueError as e:
                    print(f"Lỗi: {e}")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "5":
            print("Chúc tài xế giao hàng thuận lợi!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

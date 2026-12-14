"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import SCREEN_SIZE, make_board, add_order, finish, bench_window

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    kitchen_board = make_board()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for order_code, dish_name in kitchen_board.orders:
                print(f"{order_code} | {dish_name}")
            print(f"Đang hiện {len(kitchen_board.orders)}/{SCREEN_SIZE} đơn")

        elif choice == "2":
            dish_input = input("Món: ")
            try:
                added_order, evicted_order = add_order(
                    kitchen_board, dish_input)
                print(f"Đã thêm {added_order[0]}: {added_order[1]}.")
                if evicted_order is not None:
                    print(f"{evicted_order[0]} rời màn hình.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            code_input = input("Mã đơn xong: ")
            try:
                completed_order = finish(kitchen_board, code_input)
                print(f"Đã xong {completed_order[0]}: {completed_order[1]}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "4":
            results = bench_window(SIZES)
            print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
            for window_size, del_ms, slice_ms, deque_ms in results:
                print(f"{window_size} | {del_ms} | {slice_ms} | {deque_ms}")

        elif choice == "5":
            print("Bếp đóng ca. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

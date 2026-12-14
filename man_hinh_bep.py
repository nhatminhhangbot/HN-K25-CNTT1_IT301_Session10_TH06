"""Nghiệp vụ màn hình bếp của nhà hàng Jollibee: chỉ hiện N đơn gần nhất.

Màn hình giữ đơn trong deque(maxlen=SCREEN_SIZE): thêm đơn mới khi đã đủ thì đơn cũ nhất tự rời màn hình.
Đơn là tuple (mã, món). Hàm đo so sánh ba cách giữ N phần tử gần nhất.
"""
import timeit
from collections import deque

SCREEN_SIZE = 6


class Board:
    """Có sẵn. Màn hình bếp: orders là deque(maxlen=SCREEN_SIZE), issued là số đơn đã cấp mã."""

    def __init__(self):
        self.orders = deque(maxlen=SCREEN_SIZE)
        self.issued = 0


def add_order(board, text):
    """Thêm đơn mới (món 1 đến 40 ký tự, bỏ khoảng trắng hai đầu; sai báo ValueError("Tên món phải có từ 1 đến 40 ký tự")).
    Mã "JB" + 3 chữ số. Trả về (đơn mới, đơn bị đẩy khỏi màn hình hoặc None)."""
    clean_item = text.strip()
    if not (1 <= len(clean_item) <= 40):
        raise ValueError("Tên món phải có từ 1 đến 40 ký tự")

    # Nếu màn hình đã đủ sức chứa tối đa thì phần tử đầu tiên (cũ nhất) sẽ bị đẩy ra
    removed_order = board.orders[0] if len(
        board.orders) == board.orders.maxlen else None

    board.issued += 1
    order_code = f"JB{board.issued:03d}"
    new_order = (order_code, clean_item)
    board.orders.append(new_order)

    return new_order, removed_order


def make_board():
    """Có sẵn. Màn hình mẫu 5 đơn."""
    board = Board()
    for item in ["Gà giòn 2 miếng", "Mì Ý sốt bò", "Burger tôm", "Gà giòn 1 miếng", "Kem sundae"]:
        add_order(board, item)
    return board


def finish(board, text):
    """Bếp làm xong đơn có mã text (viết hoa, bỏ khoảng trắng): bỏ khỏi màn hình, trả về đơn.
    Không có trên màn hình báo ValueError("Đơn <mã> không có trên màn hình")."""
    target_code = text.strip().upper()
    for order in board.orders:
        if order[0] == target_code:
            board.orders.remove(order)
            return order
    raise ValueError(f"Đơn {target_code} không có trên màn hình")


def keep_last_del(n, m):
    """Có sẵn. Giữ n phần tử gần nhất trong list: thêm m số, đủ n thì del items[0]."""
    items = []
    for k in range(m):
        if len(items) == n:
            del items[0]
        items.append(k)
    return items


def keep_last_slice(n, m):
    """Có sẵn. Giữ n phần tử gần nhất trong list: thêm m số, mỗi lần cắt lấy n phần tử cuối."""
    items = []
    for k in range(m):
        items.append(k)
        items = items[-n:]
    return items


def keep_last_deque(n, m):
    """Giữ n phần tử gần nhất bằng deque(maxlen=n): thêm m số. Trả về deque."""
    recent_items = deque(maxlen=n)
    for item_index in range(m):
        recent_items.append(item_index)
    return recent_items


def bench_window(sizes, m=20000):
    """Với từng n: đo (ms) ba hàm keep_last_* với cùng n, m. Trả về list bộ (n, ms del, ms cắt lát, ms deque)."""
    benchmark_rows = []
    repeat_count = 3
    for window_size in sizes:
        # Đo thời gian từng phương pháp và quy đổi từ giây sang mili-giây (ms)
        del_ms = timeit.timeit(lambda: keep_last_del(
            window_size, m), number=repeat_count) / repeat_count * 1000
        slice_ms = timeit.timeit(lambda: keep_last_slice(
            window_size, m), number=repeat_count) / repeat_count * 1000
        deque_ms = timeit.timeit(lambda: keep_last_deque(
            window_size, m), number=repeat_count) / repeat_count * 1000
        benchmark_rows.append(
            (window_size, round(del_ms, 2), round(slice_ms, 2), round(deque_ms, 2)))
    return benchmark_rows

"""Chương trình menu quản lý hàng chờ cáp treo Vinpearl."""

from cap_treo import QueueV1, QueueV2, make_station, join, board, switch, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """In menu chính."""
    print()
    print("===== VINPEARL - CÁP TREO =====")
    print("1. Xem hàng chờ")
    print("2. Khách xếp hàng")
    print("3. Cabin rời ga")
    print("4. Chọn giải pháp hàng chờ")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def show_queue(station):
    """Hiển thị các vé đang chờ."""

    tickets = station.queue.items()
    count = station.queue.size()
    capacity = station.queue.capacity

    if tickets:
        print(", ".join(tickets))
    else:
        print("Hàng chờ trống")

    message = f"Đang chờ {count}/{capacity} khách"

    if station.queue.is_full():
        message += " (đầy)"

    print(message)


def add_customers(station):
    """Nhập nhóm khách và cấp vé."""

    n_text = input("Số khách: ")

    tickets = join(station, n_text)

    print(f"Đã cấp vé {tickets[0]} đến {tickets[-1]}.")


def cabin_departure(station):
    """Đưa tối đa 6 khách đầu hàng lên cabin."""

    tickets = board(station)

    print("Cabin chở: " + ", ".join(tickets))


def choose_queue(station):
    """Chọn giải pháp hàng đợi."""

    print("1. Giải pháp 1  2. Giải pháp 2")

    choice = input("Chọn giải pháp: ").strip()

    if choice == "1":
        cls = QueueV1
        name = 1
    elif choice == "2":
        cls = QueueV2
        name = 2
    else:
        print("Lựa chọn không hợp lệ.")
        return

    current_cls = type(station.queue)

    if current_cls is cls:
        print(f"Đang dùng giải pháp {name}, " f"giữ {station.queue.size()} khách.")
        return

    count = station.queue.size()

    switch(station, cls)

    print(f"Đang dùng giải pháp {name}, giữ {count} khách.")


def measure_performance():
    """Đo và hiển thị hiệu năng hai giải pháp."""

    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")

    results = benchmark(SIZES)

    for n, time_v1, time_v2 in results:
        print(f"{n} | {time_v1:.1f} | {time_v2:.1f}")


def main():
    """Vòng lặp menu chính."""

    station = make_station()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        try:
            if choice == "1":
                show_queue(station)

            elif choice == "2":
                add_customers(station)

            elif choice == "3":
                cabin_departure(station)

            elif choice == "4":
                choose_queue(station)

            elif choice == "5":
                measure_performance()

            elif choice == "6":
                print("Cáp treo dừng hoạt động. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, " "vui lòng nhập số từ 1 đến 6.")

        except ValueError as error:
            print(f"Lỗi: {error}")

        except IndexError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()

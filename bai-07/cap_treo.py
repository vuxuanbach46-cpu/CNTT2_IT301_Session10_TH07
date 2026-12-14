"""Nghiệp vụ hàng chờ lên cáp treo Vinpearl có sức chứa giới hạn.

Khu chờ chứa tối đa capacity khách; khách đến trước lên cabin trước, mỗi cabin chở CABIN khách.
Hai cách cài cùng giao diện: QueueV1, QueueV2. Không dùng collections.deque.
"""

import timeit

CABIN = 6
FULL_MESSAGE = "Hàng chờ đã đầy"


class QueueV1:
    """Giải pháp 1. Hàng đợi có sức chứa capacity. enqueue khi đầy báo ValueError(FULL_MESSAGE); dequeue, peek khi rỗng
    báo IndexError("hàng đợi rỗng"); items() trả list từ đầu hàng tới cuối hàng (không làm đổi hàng đợi).
    """

    def __init__(self, capacity):
        """Hàng đợi rỗng có sức chứa capacity (giữ trong thuộc tính capacity)."""
        self.capacity = capacity
        # Tự chọn các thuộc tính lưu trữ của giải pháp 1.

    def enqueue(self, value):
        """Thêm vào cuối hàng."""
        # Kiểm tra sức chứa trước khi thêm.
        if self.is_full():
            raise ValueError(FULL_MESSAGE)

        self.data.append(value)

    def dequeue(self):
        """Lấy đầu hàng."""
        if self.size() == 0:
            raise IndexError("hàng đợi rỗng")

        return self.data.pop(0)

    def peek(self):
        """Xem đầu hàng."""
        if self.size() == 0:
            raise IndexError("hàng đợi rỗng")

        return self.data[0]

    def size(self):
        """Số phần tử."""
        return len(self.data)

    def is_full(self):
        """True nếu đã đủ capacity."""
        return self.size() == self.capacity

    def items(self):
        """List từ đầu tới cuối hàng."""
        return self.data.copy()


class QueueV2:
    """Giải pháp 2: cùng giao diện, cùng kết quả, cách làm khác, mọi thao tác trừ items() là O(1): khu chờ 100.000 chỗ,
    200.000 lượt thêm và 200.000 lượt lấy trong 1 giây. Chỉ tạo list lưu trữ một lần trong __init__; sau đó không append,
    pop, insert, del, cắt lát trên list đó."""

    def __init__(self, capacity):
        """Hàng đợi rỗng có sức chứa capacity (giữ trong thuộc tính capacity)."""
        self.capacity = capacity
        self.data = [None] * capacity
        self.front = 0
        self.rear = 0
        self.count = 0

    def enqueue(self, value):
        """Thêm vào cuối hàng."""
        if self.is_full():
            raise ValueError(FULL_MESSAGE)

        # Ghi dữ liệu vào vị trí rear hiện tại.
        self.data[self.rear] = value
        self.rear = (self.rear + 1) % self.capacity
        self.count += 1

    def dequeue(self):
        """Lấy đầu hàng."""
        if self.count == 0:
            raise IndexError("hàng đợi rỗng")
        value = self.data[self.front]
        self.data[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.count -= 1
        return value

    def peek(self):
        """Xem đầu hàng."""
        if self.count == 0:
            raise IndexError("hàng đợi rỗng")

        # Phần tử đầu hàng luôn nằm tại vị trí front.
        return self.data[self.front]

    def size(self):
        """Số phần tử."""
        return self.count

    def is_full(self):
        """True nếu đã đủ capacity."""
        return self.count == self.capacity

    def items(self):
        """List từ đầu tới cuối hàng."""
        result = []

        for i in range(self.count):

            # Tính vị trí thực tế của phần tử thứ i.
            index = (self.front + i) % self.capacity

            # Đưa phần tử vào danh sách kết quả.
            result.append(self.data[index])

        return result


class Station:
    """Có sẵn. Ga cáp treo: hàng chờ queue và số vé đã cấp."""

    def __init__(self, queue):
        self.queue = queue
        self.issued = 0


def join(station, n_text):
    """n khách (1 đến 10) cùng xếp hàng, cấp vé "CT" + 4 chữ số. Sai báo ValueError("Số khách phải từ 1 đến 10");
    không đủ chỗ cho cả nhóm báo ValueError("Hàng chờ chỉ còn <r> chỗ") và không thêm ai. Trả về list vé.
    """
    try:
        n = int(n_text.strip())

    except (ValueError, AttributeError):
        raise ValueError("Số khách phải từ 1 đến 10")

    # Kiểm tra giới hạn số lượng khách.
    if n < 1 or n > 10:
        raise ValueError("Số khách phải từ 1 đến 10")

    # Tính số chỗ còn trống trong khu chờ.
    remaining = station.queue.capacity - station.queue.size()

    # Phải đủ chỗ cho toàn bộ nhóm.
    # Nếu không đủ thì không cấp bất kỳ vé nào.
    if n > remaining:
        raise ValueError(f"Hàng chờ chỉ còn {remaining} chỗ")

    # Danh sách lưu các vé vừa được cấp.
    tickets = []

    # Cấp lần lượt n vé.
    for _ in range(n):

        # Tăng tổng số vé đã cấp.
        station.issued += 1

        # Tạo mã vé gồm CT và 4 chữ số.
        ticket = f"CT{station.issued:04d}"

        # Đưa khách vào cuối hàng đợi.
        station.queue.enqueue(ticket)

        # Lưu vé vào danh sách kết quả.
        tickets.append(ticket)

    # Trả về toàn bộ vé vừa cấp.
    return tickets


def board(station):
    """Một cabin rời ga: lấy tối đa CABIN khách đầu hàng, trả về list vé. Hàng trống báo ValueError("Không có khách đang chờ")."""
    if station.queue.size() == 0:
        raise ValueError("Không có khách đang chờ")

    # Danh sách lưu vé của khách lên cabin.
    tickets = []

    # Số khách thực tế được lên cabin.
    # Nếu hàng còn ít hơn 6 khách thì lấy tất cả.
    number_of_customers = min(CABIN, station.queue.size())

    # Lấy lần lượt khách đầu hàng.
    for _ in range(number_of_customers):

        # dequeue() vừa lấy vừa xóa khách khỏi hàng.
        ticket = station.queue.dequeue()

        # Lưu mã vé vào danh sách kết quả.
        tickets.append(ticket)

    return tickets


def switch(station, cls):
    """Chuyển ga sang hàng chờ lớp cls (cùng capacity), giữ nguyên khách và thứ tự. Trả về hàng chờ mới."""
    old_items = station.queue.items()

    # Tạo hàng đợi mới với cùng sức chứa.
    new_queue = cls(station.queue.capacity)

    # Đưa lần lượt từng khách sang hàng đợi mới.
    for item in old_items:
        new_queue.enqueue(item)

    # Thay hàng đợi cũ bằng hàng đợi mới.
    station.queue = new_queue

    return new_queue


def make_station(cls=QueueV1):
    """Có sẵn. Ga mẫu: sức chứa 12, đã có 8 khách."""
    station = Station(cls(12))
    join(station, "5")
    join(station, "3")
    return station


def workload(cls, n):
    """Có sẵn. Hàng chờ n chỗ: thêm đầy, lấy hết, làm hai vòng."""
    queue = cls(n)
    for _ in range(2):
        for k in range(n):
            queue.enqueue(k)
        while queue.size() > 0:
            queue.dequeue()


def benchmark(sizes):
    """Với từng n: đo (ms) workload trên QueueV1 và QueueV2. Trả về list bộ (n, ms 1, ms 2)."""
    results = []

    # Đo lần lượt từng giá trị n.
    for n in sizes:

        # Đo thời gian chạy QueueV1.
        # timeit trả về giây nên nhân 1000 để đổi sang ms.
        time_v1 = timeit.timeit(lambda: workload(QueueV1, n), number=1) * 1000

        # Đo thời gian chạy QueueV2.
        time_v2 = timeit.timeit(lambda: workload(QueueV2, n), number=1) * 1000

        # Lưu n và thời gian của hai giải pháp.
        results.append((n, time_v1, time_v2))

    return results

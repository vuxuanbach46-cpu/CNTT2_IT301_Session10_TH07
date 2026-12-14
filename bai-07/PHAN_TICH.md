# PHÂN TÍCH VÀ THIẾT KẾ: CÁP TREO VINPEARL

## 1. Input / Output |

Quy tắc nghiệp vụ:

- Hàng đợi hoạt động theo nguyên tắc FIFO (First In, First Out): khách đến trước được lên cabin trước.
- Mỗi cabin chở tối đa 6 khách. Nếu hàng còn ít hơn 6 khách thì cabin lấy tất cả khách còn lại.
- Một nhóm khách chỉ được vào hàng khi còn đủ chỗ cho cả nhóm. Nếu không đủ chỗ thì không cấp vé và không thêm bất kỳ khách nào.
- Khi chuyển giải pháp, mã vé và thứ tự khách phải được giữ nguyên.

## 2. Luồng chương trình

1. Chương trình khởi tạo ga cáp treo có sức chứa 12 khách và thêm trước 8 khách.
2. Hiển thị menu để người dùng lựa chọn chức năng.
3. Nếu chọn xem hàng chờ, chương trình hiển thị danh sách vé và số lượng khách hiện tại.
4. Nếu chọn thêm khách, chương trình nhận số lượng khách dưới dạng chuỗi, kiểm tra dữ liệu có hợp lệ và khu chờ có đủ chỗ hay không.
5. Nếu hợp lệ, chương trình cấp mã vé theo thứ tự và thêm khách vào cuối hàng đợi. Nếu không hợp lệ, hiển thị thông báo lỗi.
6. Nếu chọn cabin rời ga, chương trình lấy tối đa 6 khách ở đầu hàng đợi theo nguyên tắc FIFO.
7. Nếu chọn chuyển giải pháp, chương trình tạo hàng đợi mới và chuyển toàn bộ khách sang mà không thay đổi sức chứa hoặc thứ tự vé.
8. Nếu chọn đo hiệu năng, chương trình chạy thử QueueV1 và QueueV2 với các kích thước khác nhau.
9. Nếu chọn thoát, chương trình kết thúc.

## 3. Hai giải pháp

### Giải pháp 1 – QueueV1: Sử dụng Python List

Cách tổ chức dữ liệu:

- Sử dụng một danh sách Python self.data để lưu mã vé.
- Khách mới được thêm vào cuối danh sách bằng append(value).
- Khách lên cabin được lấy ở đầu danh sách bằng pop(0).
- peek() truy cập phần tử đầu tiên tại vị trí 0.
- size() sử dụng len(self.data) để đếm số khách.

Ví dụ:

Ban đầu:
[CT0001, CT0002, CT0003, CT0004]

Thêm CT0005:
[CT0001, CT0002, CT0003, CT0004, CT0005]

Một khách lên cabin:
[CT0002, CT0003, CT0004, CT0005]

Đặc điểm:

- Cài đặt đơn giản, dễ đọc và dễ hiểu.
- append() thêm phần tử vào cuối danh sách với độ phức tạp trung bình O(1).
- pop(0) phải dịch chuyển các phần tử còn lại sang trái, có độ phức tạp O(n).
- Khi số lượng khách tăng lớn, thao tác lấy khách đầu hàng trở nên chậm.

### Giải pháp 2 – QueueV2: Circular Queue (Hàng đợi vòng)

Cách tổ chức dữ liệu:

Sử dụng một danh sách có kích thước cố định ngay từ khi khởi tạo:

self.data = [None] \* capacity

Quản lý hàng đợi bằng ba biến:

| Biến  | Ý nghĩa                              |
| ----- | ------------------------------------ |
| front | Vị trí khách đầu tiên đang chờ       |
| rear  | Vị trí trống tiếp theo để thêm khách |
| count | Số lượng khách hiện có trong hàng    |

Nguyên lý hoạt động:

- enqueue(): Ghi khách vào vị trí rear, sau đó tăng rear.
- dequeue(): Lấy khách tại front, sau đó tăng front.
- peek(): Đọc khách tại front mà không xóa.
- size(): Trả về trực tiếp count.
- is_full(): So sánh count với capacity.

Khi chỉ số chạm cuối danh sách, sử dụng phép chia lấy dư để quay về đầu:

self.rear = (self.rear + 1) % self.capacity
self.front = (self.front + 1) % self.capacity

Ví dụ hàng đợi có sức chứa 5:

Ban đầu:
[CT1, CT2, CT3, None, None]

Lấy CT1 và CT2:
[None, None, CT3, None, None]

Thêm CT4, CT5, CT6:
[CT6, None, CT3, CT4, CT5]

Mặc dù rear đã quay về đầu danh sách, thứ tự khách vẫn được quản lý chính xác thông qua front, rear và count.

Đặc điểm:

- Không phải dịch chuyển các phần tử khi lấy khách.
- Các thao tác enqueue(), dequeue(), peek(), size() và is_full() đều có độ phức tạp O(1).
- Cần quản lý chỉ số và số lượng phần tử cẩn thận hơn QueueV1.
- Không sử dụng collections.deque.

## 4. So sánh

| Tiêu chí        | Giải pháp 1 – List                                                          | Giải pháp 2 – Circular Queue                                          |
| --------------- | --------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| Tốc độ (Big-O)  | enqueue: O(1) trung bình; dequeue: O(n)                                     | enqueue: O(1); dequeue: O(1)                                          |
| Bộ nhớ          | O(n), lưu các phần tử đang chờ; danh sách có thể thay đổi dung lượng nội bộ | O(capacity), cấp phát trước toàn bộ vùng lưu trữ                      |
| Độ dễ đọc       | Dễ đọc, dễ triển khai                                                       | Khó hơn do phải quản lý front, rear, count                            |
| Dễ bảo trì      | Dễ bảo trì với bài toán nhỏ                                                 | Cần kiểm tra kỹ logic quay vòng và trạng thái đầy/rỗng                |
| Phù hợp ngày lễ | Không phù hợp khi lượng khách lớn vì lấy khách đầu hàng chậm                | Phù hợp hơn khi lượng khách lớn và thao tác thêm/lấy diễn ra liên tục |

Lưu ý về bộ nhớ:
QueueV1 lưu các phần tử hiện có và danh sách có thể thay đổi dung lượng nội bộ. QueueV2 cấp phát trước capacity vị trí, kể cả khi một số vị trí đang trống. Vì vậy, QueueV2 có mức sử dụng bộ nhớ dự đoán được nhưng có thể chiếm chỗ cho những phần tử chưa được thêm vào.

### Kết quả đo hiệu năng

Các số liệu tham khảo dưới đây được đo bằng cách chạy workload() hai vòng: mỗi vòng thêm đầy n phần tử rồi lấy hết n phần tử. Thời gian được đo bằng timeit, đơn vị mili giây.

|      n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| -----: | ---------------: | ---------------: |
| 20.000 |           62,789 |           21,233 |
| 40.000 |          218,607 |           36,401 |
| 80.000 |          827,941 |           64,670 |

Nhận xét kết quả:

- Khi tăng từ 20.000 lên 80.000 phần tử, thời gian QueueV1 tăng mạnh do pop(0) phải dịch chuyển các phần tử còn lại sau mỗi lần lấy.
- QueueV2 tăng thời gian chậm hơn vì dequeue() chỉ lấy dữ liệu tại front và cập nhật chỉ số, không dịch chuyển phần tử.
- Ở kích thước 80.000, QueueV2 chạy nhanh hơn khoảng 12,8 lần trong lần đo tham khảo này.
- Kết quả thực nghiệm phù hợp với phân tích Big-O: QueueV1 có thao tác lấy đầu hàng O(n), trong khi QueueV2 có thao tác lấy đầu hàng O(1).

Lựa chọn và lý do:

Lựa chọn: Giải pháp 2 – Circular Queue (QueueV2).

Lý do:

1. Hiệu năng tốt hơn: enqueue() và dequeue() đều có độ phức tạp O(1), không phải dịch chuyển phần tử khi khách lên cabin.
2. Phù hợp với lượng khách lớn: Trong những ngày lễ hoặc mùa du lịch, số lượng khách có thể tăng cao và thao tác thêm/lấy khách diễn ra liên tục.
3. Quản lý bộ nhớ có kiểm soát: Hàng đợi được cấp phát trước theo sức chứa tối đa, không cần liên tục thay đổi kích thước danh sách.
4. Đảm bảo FIFO: Dù các vị trí trong danh sách được sử dụng theo vòng tròn, khách vẫn lên cabin đúng thứ tự đến trước – phục vụ trước.

QueueV1 vẫn phù hợp để minh họa nguyên lý hàng đợi và sử dụng trong bài toán nhỏ. Tuy nhiên, với hệ thống cáp treo có lượng khách lớn, QueueV2 là lựa chọn phù hợp hơn.

Lưu ý: Các số đo hiệu năng phía trên chỉ là số liệu tham khảo, không phải kết quả đo trên máy cá nhân. Khi nộp bài, cần chạy benchmark((20000, 40000, 80000)) trên máy của mình và thay bằng số liệu thực tế. Ghi rõ phiên bản Python và hệ điều hành đã sử dụng.

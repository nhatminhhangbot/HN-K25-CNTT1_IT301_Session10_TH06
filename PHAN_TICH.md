# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng                        | Dữ liệu nhập (kiểu)                                  | Kết quả in ra khi hợp lệ                                                                                                                  | Thông báo trong các bẫy                                                                                                                                                                                                                                                                                                                                                       |
| -------------------------------- | ---------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Chọn menu                        | Lựa chọn chức năng (`str`, nhập từ bàn phím `1`–`5`) | Chuyển sang thực thi chức năng tương ứng (`1` đến `5`)                                                                                    | Bẫy 4 (Menu sai): Nhập rỗng, chữ cái hoặc số ngoài khoảng `1`–`5` -> In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại menu chính.                                                                                                                                                                                                                         |
| 1. Xem màn hình                  | Không có (`str` chọn `"1"`)                          | Danh sách các đơn hiện có theo dạng `<mã> \| <món>`, dòng cuối in `Đang hiện <k>/6 đơn`                                                   | Khi màn hình trống (`k = 0`) hoặc sau khi làm xong bớt đơn (`k < 6`): vẫn liệt kê đúng các đơn còn lại theo thứ tự từ cũ đến mới và in `Đang hiện <k>/6 đơn`.                                                                                                                                                                                                                 |
| 2. Thêm đơn                      | Tên món (`str`, tự động cắt khoảng trắng 2 đầu)      | Cấp mã mới `JBxxx`, in `Đã thêm <mã>: <món>.`                                                                                             | - Bẫy 1 (Đủ 6 đơn): Đơn cũ nhất ở đầu hàng đợi bị đẩy ra -> In thêm dòng `<mã_cũ> rời màn hình.`.<br>- Bẫy 2 (Sau khi làm xong 1 đơn, còn chỗ): Thêm đơn mới không đẩy đơn nào ra -> Không in dòng `rời màn hình.`.<br>- Bẫy 4 (Tên món sai): Chuỗi rỗng, toàn khoảng trắng hoặc dài > 40 ký tự -> In `Lỗi: Tên món phải có từ 1 đến 40 ký tự` (không tăng số thứ tự mã đơn). |
| 3. Bếp làm xong đơn              | Mã đơn (`str`, cắt khoảng trắng 2 đầu và viết hoa)   | Xóa đơn khỏi màn hình, nhường chỗ trống -> In `Đã xong <mã>: <món>.`                                                                      | Bẫy 4 (Mã không tồn tại): Mã đã hoàn thành trước đó, chưa từng cấp hoặc nhập sai định dạng -> In `Lỗi: Đơn <MÃ> không có trên màn hình`.                                                                                                                                                                                                                                      |
| 4. Đo ba cách giữ N đơn gần nhất | Không có (`str` chọn `"4"`)                          | In bảng tiêu đề `n \| del items[0] (ms) \| cắt lát (ms) \| deque (ms)` cùng kết quả đo với `N = 1000, 2000, 4000` và `m = 20.000` phần tử | Bẫy 3 (Ít hơn N phần tử): Với `m < N`, cả 3 hàm `keep_last_del`, `keep_last_slice`, `keep_last_deque` đều giữ nguyên toàn bộ `m` phần tử theo đúng thứ tự thêm vào.                                                                                                                                                                                                           |
| 5. Thoát                         | Không có (`str` chọn `"5"`)                          | In `Bếp đóng ca. Tạm biệt!` và kết thúc chương trình                                                                                      | Không phát sinh lỗi.                                                                                                                                                                                                                                                                                                                                                          |

## 2. Luồng chương trình

- **Bước 1 — Khởi tạo màn hình mẫu:** Chương trình gọi `make_board()` để tạo đối tượng `Board` với hàng đợi `orders` có `maxlen = 6`, nạp sẵn 5 đơn mẫu từ `JB001` đến `JB005` và đặt `issued = 5`.
- **Bước 2 — Hiển thị menu và nhận lựa chọn:** Vào vòng lặp chính, gọi `show_menu()` để in danh sách 5 chức năng, sau đó đọc chuỗi người dùng nhập vào và loại bỏ khoảng trắng thừa ở hai đầu.
- **Bước 3 — Xử lý lựa chọn 1 (Xem màn hình):** Duyệt qua từng đơn `(mã, món)` đang có trong `board.orders` theo thứ tự từ cũ đến mới và in theo mẫu `<mã> | <món>`, cuối cùng in `Đang hiện <k>/6 đơn` (với `k` là số đơn hiện có).
- **Bước 4 — Xử lý lựa chọn 2 (Thêm đơn):** Đọc tên món từ bàn phím và gọi `add_order(board, text)`. Nếu hợp lệ, in `Đã thêm <mã>: <món>.`; nếu trước đó màn hình đã đủ 6 đơn và có đơn bị đẩy ra thì in thêm `<mã_cũ> rời màn hình.`. Nếu gặp `ValueError`, in `Lỗi: <thông báo lỗi>` và giữ nguyên vòng lặp.
- **Bước 5 — Xử lý lựa chọn 3 (Bếp làm xong đơn):** Đọc mã đơn từ bàn phím và gọi `finish(board, text)`. Nếu tìm thấy, xóa đơn khỏi `board.orders` và in `Đã xong <mã>: <món>.`. Nếu không có trên màn hình, bắt `ValueError` và in `Lỗi: <thông báo lỗi>`.
- **Bước 6 — Xử lý lựa chọn 4 (Đo ba cách giữ N đơn gần nhất):** Gọi `bench_window((1000, 2000, 4000))` để đo thời gian (tính bằng mili-giây) khi thêm `20.000` phần tử theo ba cách (`del items[0]`, cắt lát `items[-n:]`, và `deque(maxlen=n)`), sau đó in dòng tiêu đề và từng hàng kết quả.
- **Bước 7 — Xử lý lựa chọn 5 (Thoát) hoặc nhập sai menu:** Nếu người dùng chọn `5`, in `Bếp đóng ca. Tạm biệt!` và thoát khỏi vòng lặp để kết thúc chương trình. Nếu nhập giá trị khác `1`–`5`, in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại Bước 2.

## 3. Ba cách giữ N phần tử gần nhất

| Cách                 | Mỗi lần thêm (Big-O theo N)                                                              | m lần thêm                                                   |
| -------------------- | ---------------------------------------------------------------------------------------- | ------------------------------------------------------------ |
| del items[0]         | O(N) — Xóa phần tử đầu list buộc Python dịch chuyển các phần tử còn lại sang trái.       | O(m \* N) (khi m > N, có m - N lần xóa đầu mảng tốn O(N)).   |
| cắt lát (items[-n:]) | O(N) — Mỗi lần thêm đều tạo list mới và sao chép N phần tử cuối.                         | O(m \* N) (chi phí cấp phát và sao chép lặp lại ở mọi bước). |
| deque(maxlen)        | O(1) — Tự động bỏ phần tử cũ nhất và thêm phần tử mới ở hai đầu trong thời gian hằng số. | O(m) (không phụ thuộc vào kích thước cửa sổ N).              |

Phiên bản Python, máy đo: Python 3.14, Windows 10

| N     | del items[0] (ms) | cắt lát (ms) | deque (ms) |
| ----- | ----------------- | ------------ | ---------- |
| 1.000 | 13.87             | 80.28        | 0.96       |
| 2.000 | 21.44             | 163.37       | 1.01       |
| 4.000 | 41.29             | 288.98       | 0.99       |

**Mức tăng khi N gấp đôi:**

- **del items[0]:** Tăng khoảng **1,55 lần** (từ 13.87 ms lên 21.44 ms khi N tăng từ 1.000 lên 2.000) và **1,93 lần** (từ 21.44 ms lên 41.29 ms khi N tăng từ 2.000 lên 4.000), đúng với xu hướng tuyến tính O(N) theo N.
- **cắt lát:** Tăng khoảng **2,04 lần** (từ 80.28 ms lên 163.37 ms) và **1,77 lần** (từ 163.37 ms lên 288.98 ms) khi N gấp đôi; luôn chậm hơn del items[0] khoảng 5,8 đến 7,6 lần do tạo bản sao list mới liên tục.
- **deque(maxlen):** Gần như không đổi (khoảng **1,05 lần** từ 0.96 ms lên 1.01 ms và **0,98 lần** từ 1.01 ms xuống 0.99 ms), giữ ổn định quanh mức xấp xỉ 1 ms vì mỗi lần thêm có độ phức tạp O(1).

## 4. finish và kết luận

- **Vì sao finish dùng remove trên deque vẫn chấp nhận được với màn hình 6 đơn:** Thao tác tìm và xóa phần tử trên deque có độ phức tạp O(N) do phải duyệt qua các phần tử trong hàng đợi. Tuy nhiên, màn hình bếp chỉ chứa tối đa 6 đơn nên số phần tử cần duyệt và dịch chuyển rất nhỏ, thời gian thực thi thực tế không đáng kể và không ảnh hưởng tới thao tác của bếp.
- **Nếu N là 100.000 thì sao:** Khi N lên tới 100.000 và thao tác xóa theo mã xảy ra thường xuyên, chi phí O(N) cho mỗi lần tìm và dịch chuyển phần tử sẽ trở nên tốn kém. Khi đó cần kết hợp thêm cấu trúc tra cứu nhanh (như dict ánh xạ mã sang vị trí/trạng thái) để giảm thời gian tra cứu và quản lý việc xóa hiệu quả hơn.
- **Kết luận cho Jollibee:** Với màn hình bếp 6 đơn, deque(maxlen=6) vừa gọn nhẹ vừa đáp ứng tốt mọi thao tác thêm, xem và hoàn tất đơn. Với hệ thống báo cáo chuỗi cần lưu N sự kiện gần nhất ở quy mô hàng nghìn, dùng deque(maxlen=N) tối ưu hơn hẳn so với del items[0] và cắt lát list.

### Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output


| Chức năng                 | Dữ liệu nhập (kiểu)                                         | Kết quả in ra khi hợp lệ                                                                             |
| ----------------------------- | ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| 1. Xem lịch sử và điểm | Lựa chọn "1" (str)                                            | Danh sách từng hóa đơn có số thứ tự (1. 45.000đ ...), cuối cùng in Điểm:  - Hạng: <hạng> |
| 2. Thêm hóa đơn         | Lựa chọn "2" (str), số tiền hóa đơn (str đổi sang int) | Đã thêm hóa đơn <tiền>. Điểm mới: .                                                            |
| 3. Đếm hóa đơn lớn    | Lựa chọn "3" (str), ngưỡng đồng (str đổi sang int)      | Có <k></k> hóa đơn từ <ngưỡng> trở lên. (bằng ngưỡng vẫn tính)                             |
| 4. Hóa đơn lớn nhất    | Lựa chọn "4" (str)                                            | Hóa đơn lớn nhất: <tiền>                                                                           |

## 2. Luồng chương trình

1. Khởi tạo danh sách hóa đơn bills = make_bills() (bản sao của SAMPLE_BILLS).
2. Bắt đầu vòng lặp vô hạn while True:
   - Gọi show_menu() để in menu 5 chức năng.
   - Đọc lựa chọn choice = input("Chọn chức năng (1-5): ").strip().
   - Nếu choice == "1": gọi show_history(bills).
   - Nếu choice == "2": nhập chuỗi số tiền; gọi add_bill(bills, amount_text) trong khối try/except ValueError. Nếu hợp lệ thì in số tiền vừa thêm và điểm mới; nếu lỗi thì in Lỗi: <thông báo>.
   - Nếu choice == "3": gọi count_menu(bills) để nhập ngưỡng, kiểm tra số nguyên dương, đếm bằng count_big và in kết quả.
   - Nếu choice == "4": gọi largest(bills); nếu kết quả là None thì in Chưa có hóa đơn nào., ngược lại in Hóa đơn lớn nhất: <tiền>.
   - Nếu choice == "5": in Cảm ơn quý khách. Hẹn gặp lại! và break để thoát vòng lặp.
   - Các trường hợp còn lại: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và quay lại đầu vòng lặp.

## 3. Ba hàm đệ quy


| Hàm         | Trường hợp cơ sở                                               | Bước đệ quy                                                                                                         | Vì sao dừng                                                                                                                           |
| -------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| total_points | bills rỗng (not bills) -> trả về 0.                              | (bills[0] // 10000) + total_points(bills[1:])                                                                           | Mỗi lần gọi cắt bỏ 1 phần tử đầu (bills[1:]), độ dài list giảm đi 1 nên chắc chắn về 0 (rỗng).                       |
| count_big    | bills rỗng (not bills) -> trả về 0.                              | (1 nếu bills[0] >= threshold ngược lại 0) + count_big(bills[1:], threshold)                                         | Mỗi lần gọi cắt bỏ 1 phần tử đầu (bills[1:]), độ dài list giảm đi 1 nên chắc chắn về 0 (rỗng).                       |
| largest      | bills rỗng -> trả về None; len(bills) == 1 -> trả về bills[0]. | rest_largest = largest(bills[1:]); trả về bills[0] nếu bills[0] >= rest_largest, ngược lại trả về rest_largest. | Mỗi lần gọi cắt bỏ 1 phần tử đầu (bills[1:]), độ dài list giảm đi 1 nên chắc<br /> chắn về 1 phần tử (hoặc rỗng). |


Chuỗi lời gọi của total_points([45000, 120000, 59000]):

- Đi xuống (gọi đệ quy):
  - Tầng 1: total_points([45000, 120000, 59000]) = (45000 // 10000) + total_points([120000, 59000]) = 4 + ...
  - Tầng 2: total_points([120000, 59000]) = (120000 // 10000) + total_points([59000]) = 12 + ...
  - Tầng 3: total_points([59000]) = (59000 // 10000) + total_points([]) = 5 + ...
  - Tầng 4: total_points([]) -> trường hợp cơ sở, trả về 0.
- Quay lên (cộng dồn kết quả):
  - Tầng 3 nhận 0 -> trả về 5 + 0 = 5.
  - Tầng 2 nhận 5 -> trả về 12 + 5 = 17.
  - Tầng 1 nhận 17 -> trả về 4 + 17 = 21.

## 4. Hội viên có 5.000 hóa đơn

Nếu một hội viên có 5.000 hóa đơn, cả ba hàm đệ quy (total_points, count_big, largest) đều sẽ bị lỗi RecursionError (maximum recursion depth exceeded) và làm chương trình bị dừng nếu không bắt lỗi.

Nguyên nhân:

- Mỗi lần gọi đệ quy xử lý 1 phần tử đầu rồi gọi tiếp trên bills[1:], nên với 5.000 hóa đơn cần tạo ra khoảng 5.000 tầng (stack frame) đồng thời trên call stack.
- Trong khi đó, Python đặt giới hạn độ sâu call stack mặc định là 1.000 (sys.getrecursionlimit() == 1000) để tránh tràn bộ nhớ ngăn xếp. Vì 5.000 vượt xa ngưỡng 1.000 (bộ kiểm tra chỉ thử đến 500 hóa đơn nên chưa chạm ngưỡng), chương trình sẽ báo RecursionError. Ngoài ra, việc cắt list bills[1:] ở mỗi tầng cũng tốn thêm bộ nhớ và thời gian sao chép O(n^2). Để xử lý 5.000 hóa đơn ổn định trong thực tế, cần chuyển sang dùng vòng lặp.

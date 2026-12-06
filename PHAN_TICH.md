
# PHÂN TÍCH VÀ THIẾT KẾ
## 1. Input và Output

### Chức năng 1: Kiểm tra mã vận đơn
- Input: Mã vận đơn hoặc 9 chữ số đầu.
- Output: Thông báo mã hợp lệ, sai chữ số kiểm tra hoặc mã đầy đủ.
- Bẫy: Mã sai định dạng báo lỗi; 9 chữ số đầu không đủ hoặc có ký tự khác số báo lỗi.

### Chức năng 2: Nhận đơn
- Input: Mã vận đơn và tên người nhận.
- Output: Thêm đơn vào danh sách và thông báo nhận thành công.
- Bẫy: Mã sai định dạng, sai chữ số kiểm tra, mã đã nhận hoặc tên người nhận rỗng đều báo lỗi. Danh sách không thay đổi khi lỗi.

### Chức năng 3: Kiểm tra lô mã
- Input: Danh sách mã cách nhau bằng dấu phẩy.
- Output: Số mã hợp lệ trên tổng số mã và danh sách mã sai.
- Bẫy: Mã sai được giữ nguyên thứ tự; không in dòng Mã sai nếu tất cả đều hợp lệ.

### Chức năng 4: Xem đơn đã nhận
- Input: Không có.
- Output: Danh sách mã vận đơn và người nhận.

### Chức năng 5: Thoát
- Input: Lựa chọn 5.
- Output: Thông báo đóng ca và kết thúc chương trình.

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn bằng make_parcels().
2. Hiển thị menu chính.
3. Nhận lựa chọn của người dùng.
4. Gọi chức năng tương ứng.
5. Nếu có lỗi, bắt ValueError và in thông báo.
6. Quay lại menu chính cho đến khi chọn 5.

## 3. Giải thích các hàm đệ quy

### Hàm clean()
- Trường hợp cơ sở: Chuỗi rỗng thì trả về chuỗi rỗng.
- Bước đệ quy: Xét ký tự đầu tiên. Nếu là dấu cách hoặc dấu gạch ngang thì bỏ qua; nếu không thì chuyển thành chữ hoa và nối với kết quả xử lý phần còn lại.
- Điều kiện dừng: Mỗi lần gọi bỏ đi một ký tự, đến khi chuỗi rỗng.

### Hàm luhn_sum()
- Trường hợp cơ sở: Chuỗi chữ số rỗng thì trả về 0.
- Bước đệ quy: Lấy chữ số cuối, nếu cần thì nhân đôi. Nếu kết quả lớn hơn 9 thì trừ 9. Cộng với kết quả đệ quy của phần chuỗi còn lại.
- Điều kiện dừng: Mỗi lần gọi bỏ đi một chữ số.

### Hàm invalid_codes()
- Trường hợp cơ sở: Danh sách rỗng thì trả về danh sách rỗng.
- Bước đệ quy: Kiểm tra mã đầu tiên. Nếu sai thì thêm mã đó vào kết quả, sau đó tiếp tục kiểm tra phần danh sách còn lại.
- Điều kiện dừng: Mỗi lần gọi bỏ đi một phần tử, đến khi danh sách rỗng.

## 4. Chạy tay luhn_sum("8402193752", False)

Tính từ phải sang trái:

| Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|
| 2 | Không | 2 |
| 5 | Có: 5 × 2 = 10, trừ 9 | 1 |
| 7 | Không | 7 |
| 3 | Có: 3 × 2 | 6 |
| 9 | Không | 9 |
| 1 | Có: 1 × 2 | 2 |
| 2 | Không | 2 |
| 0 | Có: 0 × 2 | 0 |
| 4 | Không | 4 |
| 8 | Có: 8 × 2 = 16, trừ 9 | 7 |

Tổng = 2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 = 40.

Vì 40 chia hết cho 10 nên mã JT8402193752 hợp lệ.

## 5. Độ phức tạp của clean()

Mỗi lần gọi text[1:] tạo một chuỗi mới và phải sao chép các ký tự còn lại.

Với chuỗi có n ký tự, tổng số ký tự phải sao chép là:

(n - 1) + (n - 2) + ... + 1 + 0

= n(n - 1) / 2

Vì vậy, độ phức tạp thời gian là O(n²). Độ sâu đệ quy và bộ nhớ ngăn xếp là O(n).

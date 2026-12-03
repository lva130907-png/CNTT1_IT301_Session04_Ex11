# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `digits_value` | `digits` kiểu chuỗi | Số nguyên | `None` nếu rỗng hoặc có ký tự không phải chữ số |
| `parse_amount` | `text` kiểu chuỗi | Số nguyên | `None` nếu sai định dạng, có ký tự lạ hoặc chuỗi rỗng |
| `total_amounts` | `texts` kiểu danh sách chuỗi | Tuple `(tổng tiền, số dòng lỗi)` | Danh sách rỗng trả về `(0, 0)` |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi | digits_value | total_amounts |
|---|---|---|
| Cơ sở | Chuỗi rỗng hoặc đến chữ số đầu tiên | Đã xử lý hết danh sách |
| Phần ghép | Nhân kết quả trước với 10 rồi cộng chữ số hiện tại | Cộng tiền hợp lệ hoặc tăng số dòng lỗi |
| Tiến về cơ sở | Giảm vị trí đi 1 | Tăng vị trí lên 1 |

## 3. Chạy tay digits_value("305"); None được truyền lên thế nào

- `read_number(0)` trả về 3
- `read_number(1)` = 3 × 10 + 0 = 30
- `read_number(2)` = 30 × 10 + 5 = 305

Kết quả là 305.

Nếu gặp ký tự không hợp lệ, hàm trả về `None`. Các lần gọi phía trên kiểm tra kết quả, nếu nhận được `None` thì cũng trả về `None`.

## 4. Các bước của parse_amount

1. Bỏ khoảng trắng ở hai đầu chuỗi
2. Bỏ chữ `đ` ở cuối nếu có
3. Kiểm tra chuỗi rỗng
4. Tách chuỗi theo dấu chấm
5. Kiểm tra độ dài nhóm đầu nếu có dấu chấm
6. Kiểm tra các nhóm chỉ chứa chữ số và không được rỗng
7. Kiểm tra các nhóm phía sau có đúng 3 chữ số
8. Ghép các nhóm và gọi `digits_value` để chuyển thành số

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

- **Bỏ chữ số cuối:** Lấy giá trị phần trước nhân 10 rồi cộng chữ số cuối. Cách này đơn giản vì xử lý lần lượt từ trái sang phải khi ghép kết quả.
- **Bỏ chữ số đầu:** Phải xác định chữ số đầu thuộc hàng nào dựa vào độ dài phần còn lại, nên cách làm phức tạp hơn.

## 6. Độ phức tạp

- `digits_value`: O(d), với d là số chữ số trong chuỗi
- `parse_amount`: O(d), do cần duyệt và kiểm tra các ký tự
- `total_amounts`: O(n × d), với n là số dòng và d là số chữ số tối đa trong mỗi dòng
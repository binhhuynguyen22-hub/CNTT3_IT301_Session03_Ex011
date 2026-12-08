# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output

| Hàm             | Đầu vào (kiểu dữ liệu)    | Trả về khi hợp lệ                  | Trả về trong các bẫy                                     |
| --------------- | ------------------------- | ---------------------------------- | -------------------------------------------------------- |
| `digits_value`  | Chuỗi str chỉ chứa chữ số | Số nguyên int tương ứng            | None nếu rỗng hoặc có ký tự không phải chữ số            |
| `parse_amount`  | Chuỗi str chứa số tiền    | Số nguyên int sau khi chuẩn hóa    | None nếu rỗng, sai nhóm dấu chấm, có ký tự lạ hoặc số âm |
| `total_amounts` | Danh sách chuỗi list[str] | Bộ (tổng tiền hợp lệ, số dòng sai) | Dòng sai không được cộng, chỉ tăng số dòng sai           |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi       | digits_value                                                        | total_amounts                                                                       |
| ------------- | ------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Cơ sở         | Chuỗi rỗng trong hàm hỗ trợ trả về 0; hàm chính từ chối chuỗi rỗng. | Đã duyệt hết danh sách thì trả về (0, 0).                                           |
| Phần ghép     | Giá trị chuỗi bỏ chữ số cuối nhân 10 rồi cộng giá trị chữ số cuối.  | Cộng tổng tiền hợp lệ và số dòng sai của phần tử hiện tại với kết quả phần còn lại. |
| Tiến về cơ sở | Mỗi lần giảm một vị trí chữ số.                                     | Mỗi lần chuyển sang phần tử tiếp theo, chỉ số tăng 1.                               |

## 3. Chạy tay digits_value("305"); None được truyền lên thế nào
Công thức:
digits_value(digits) = digits_value(digits[:-1]) * 10 + DIGITS.index(digits[-1])
Chạy tay với "305"

|Lời gọi            |Phần xử lý                    |Giá trị trả về|
|digits_value("305")| digits_value("30") * 10 + 5  |   305        |
| digits_value("30")|   digits_value("3") * 10 + 0 |    30        |
|digits_value("3")  |    Chữ số cuối là 3             |              |
Quá trình quay lên:
"3" trả về 3.
"30" nhận 3, tính 3 * 10 + 0 = 30.
"305" nhận 30, tính 30 * 10 + 5 = 305.
Nếu một tầng trả về None, tầng phía trên kiểm tra kết quả trước khi thực hiện phép nhân và cộng. None tiếp tục được truyền lên các tầng trên, cuối cùng toàn bộ lời gọi trả về None.
Không được thực hiện phép tính None * 10, vì sẽ gây TypeError.
## 4. Các bước của parse_amount
Thực hiện theo đúng thứ tự:
Bỏ khoảng trắng hai đầu: Dùng strip() để chuẩn hóa chuỗi nhập.
Bỏ chữ đ: Nếu chuỗi kết thúc bằng đ, bỏ ký tự này rồi tiếp tục strip().
Kiểm tra chuỗi rỗng: Nếu không còn dữ liệu thì trả về None.
Kiểm tra nhóm dấu chấm:
Nếu không có dấu chấm, chuỗi phải chứa ít nhất một chữ số.
Nếu có dấu chấm, nhóm đầu phải có từ 1 đến 3 chữ số.
Mỗi nhóm phía sau phải có đúng 3 chữ số.
Tất cả ký tự trong các nhóm phải thuộc DIGITS.
Đọc chữ số: Loại bỏ dấu chấm, gọi digits_value() để chuyển chuỗi thành số nguyên.
Nếu bất kỳ bước kiểm tra nào không hợp lệ thì trả về None.
Vì sao phải đúng thứ tự?
Phải chuẩn hóa khoảng trắng và chữ đ trước khi kiểm tra nhóm, vì chúng là ký tự được phép xuất hiện trong cách nhập tiền. Phải kiểm tra cấu trúc nhóm trước khi loại bỏ dấu chấm, vì nếu loại bỏ dấu chấm trước thì các chuỗi sai như "1.23.456" có thể bị hiểu nhầm thành một chuỗi chữ số hợp lệ.
## 5. Bỏ chữ số cuối và bỏ chữ số đầu
Cách 1: Bỏ chữ số cuối
Ví dụ "305":
Bài toán nhỏ hơn là "30".
Lấy kết quả "30" nhân 10.
Cộng thêm giá trị chữ số cuối là 5.
Công thức:
value("305") = value("30") * 10 + 5
Ưu điểm: Dễ ghép kết quả vì chỉ cần nhân 10 và cộng chữ số cuối.
Cách 2: Bỏ chữ số đầu
Ví dụ "305":
Bỏ chữ số đầu được "05".
Cần tính giá trị phần còn lại rồi cộng thêm giá trị chữ số đầu nhân với lũy thừa của 10.
Công thức: value("305") = 3 * 10² + value("05")
## 6. Độ phức tạp
Quy ước:
d: số chữ số trong một chuỗi tiền.
n: số dòng tiền trong danh sách.
Mỗi chữ số được xử lý một lần, mỗi lần thực hiện kiểm tra và tính toán có chi phí hằng số nếu dùng chỉ số trong chuỗi.
Thời gian: O(d).
Không gian ngăn xếp đệ quy: O(d).
digits_value có độ phức tạp tuyến tính theo số chữ số. total_amounts có độ phức tạp tuyến tính theo số dòng khi độ dài mỗi dòng được giới hạn tối đa d chữ số.
# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Dữ liệu sai / trường hợp đặc biệt |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi là số nguyên 1.000.000–10.000.000.000 đồng; lãi suất là 0–20%/năm, tối đa 2 chữ số thập phân, nhập dấu phẩy hoặc dấu chấm | Lưu tiền gửi và lãi suất theo điểm cơ bản; in `Đã lưu: gửi <tiền>, lãi <lãi suất>%/năm.` | Tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`. Lãi suất sai: `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân`. Dữ liệu mới chỉ được lưu sau khi cả hai hợp lệ. |
| 2. Số dư sau n tháng | Số tháng nguyên từ 1 đến 600 | `Sau <n> tháng: <số dư>đ` | Trước chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).` Sai tháng: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600`. |
| 3. Số tháng để đạt mục tiêu | Mục tiêu tiền gửi hợp lệ theo cùng giới hạn tiền gửi | `Cần <k> tháng để đạt <mục tiêu>đ.` | Trước chức năng 1: thông báo chưa nhập như chức năng 2. Mục tiêu không lớn hơn tiền gửi: 0 tháng. Lãi tháng bằng 0: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`. Cần hơn 600 tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu`. Mục tiêu sai: thông báo lỗi tiền gửi. |
| 4. Bảng số dư cuối mỗi năm | Số năm nguyên từ 1 đến 50 | Mỗi năm in một dòng `Năm <i>: <số dư>đ` | Trước chức năng 1: thông báo chưa nhập như chức năng 2. Sai năm: `Lỗi: Số năm phải là số nguyên từ 1 đến 50`. |
| 5. Thoát | Lựa chọn `5` | `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` | Lựa chọn menu khác `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi in lại menu. |

Lãi một tháng được tính bằng phép chia nguyên: `số dư * lãi suất (điểm cơ bản) // 120000`. Các hàm nghiệp vụ chỉ nhận tham số và trả kết quả; việc đọc/ghi được thực hiện ở `main.py`.

## 2. Luồng chương trình

1. Khởi tạo tiền gửi và lãi suất ở trạng thái chưa có; in menu và đọc lựa chọn.
2. Lựa chọn 1 lần lượt phân tích tiền gửi rồi lãi suất. Chỉ cập nhật dữ liệu đã lưu khi cả hai lần phân tích thành công.
3. Với lựa chọn 2–4, nếu chưa có dữ liệu thì in thông báo yêu cầu thực hiện chức năng 1. Nếu đã có dữ liệu, đọc và kiểm tra đầu vào riêng của chức năng.
4. Gọi hàm nghiệp vụ, định dạng kết quả bằng dấu chấm phân cách hàng nghìn và bắt `ValueError` để in `Lỗi: <thông báo>` rồi quay lại menu.
5. Lựa chọn menu không hợp lệ in thông báo tương ứng rồi quay lại menu. Lựa chọn 5 (hoặc hết input) kết thúc chương trình.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after(principal, rate_bp, months)` | `months <= 0`: trả về số dư hiện tại. | Tính lãi tháng, cộng vào gốc, gọi lại với số dư mới và `months - 1`. | Mỗi lần gọi giảm số tháng đúng 1; với số tháng không âm hữu hạn, bộ đếm cuối cùng về 0. |
| `months_to_reach(principal, rate_bp, target, months)` | Nếu số dư đã đạt mục tiêu thì trả về số tháng. | Nếu chưa đạt và lãi tháng dương, gọi lại với số dư mới và `months + 1`. | Lãi tháng bằng 0 thì báo lỗi ngay, không gọi lại. Nếu vẫn chưa đạt, bộ đếm bị chặn ở 600 và báo lỗi; do đó không thể gọi vô hạn. |
| `yearly_table(principal, rate_bp, years)` | `years <= 0`: trả về danh sách rỗng. | Tính số dư sau 12 tháng, ghép số dư đó vào đầu danh sách của lời gọi với `years - 1`. | Mỗi lời gọi giảm số năm đúng 1, nên sau hữu hạn năm sẽ về 0. |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

`months_to_reach` được gọi từ tháng 0. Nếu cần vượt quá 600 tháng, lời gọi tại `months == 600` phát hiện chưa đạt và báo lỗi. Vì vậy tối đa có **601 tầng lời gọi hàm này** (các giá trị tháng từ 0 đến 600); không có lời gọi sang tháng 601. Mục tiêu đạt đúng tháng 600 vẫn được trả về do kiểm tra đạt mục tiêu trước giới hạn.

Ngưỡng 601 tầng thấp hơn nhiều so với giới hạn đệ quy mặc định phổ biến của Python (khoảng 1.000), nên thuật toán dừng có kiểm soát thay vì tiến tới `RecursionError`. Các lời gọi cho số tháng không tăng vì lãi bằng 0 được chặn ngay tại bước đầu tiên. `balance_after` cũng chỉ xử lý tối đa 600 tháng trong luồng CLI; `yearly_table` xử lý tối đa 50 năm.

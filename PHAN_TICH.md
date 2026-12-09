# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi (str), lãi suất (str) | In tiền gửi và lãi suất đã lưu | Tiền gửi sai: Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000; lãi suất sai: Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân |
| 2. Số dư sau n tháng | Số tháng (int) từ 1–600 | In số dư sau n tháng | Chưa nhập thông tin hoặc số tháng sai |
| 3. Số tháng đạt mục tiêu | Số tiền mục tiêu (str, chuyển thành int) | In số tháng cần để đạt mục tiêu | Đã đạt: 0 tháng; lãi không tăng: báo không bao giờ đạt; quá 600 tháng: báo vượt giới hạn |
| 4. Bảng số dư cuối mỗi năm | Số năm (int) từ 1–50 | In số dư cuối mỗi năm | Chưa nhập thông tin hoặc số năm sai |
| 5. Thoát | Lựa chọn (str) | In lời chào và kết thúc chương trình | Lựa chọn ngoài 1–5: in thông báo lỗi và hỏi lại |


## 2. Luồng chương trình
1. Khởi tạo tiền gửi và lãi suất ở trạng thái chưa nhập (None)
2. Hiển thị menu chính
3. Nhận lựa chọn từ bàn phím
4. Dùng match case để xử lý:
   - Chọn 1: Nhập tiền gửi và lãi suất, kiểm tra bằng parse_money() và parse_rate(), sau đó lưu thông tin
   - Chọn 2: Kiểm tra đã nhập thông tin chưa, nhập số tháng và gọi balance_after()
   - Chọn 3: Kiểm tra đã nhập thông tin chưa, nhập số tiền mục tiêu và gọi months_to_reach()
   - Chọn 4: Kiểm tra đã nhập thông tin chưa, nhập số năm và gọi yearly_table()
   - Chọn 5: In lời chào và kết thúc chương trình
   - Trường hợp khác: In thông báo lựa chọn không hợp lệ
5. Nếu dữ liệu nhập sai, in thông báo lỗi và quay lại menu
6. Sau mỗi chức năng, tiếp tục hiển thị menu chính, trừ chức năng 5

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | Số tháng bằng 0, trả về số dư hiện tại | Tính lãi tháng, cộng vào số dư rồi gọi lại hàm với số tháng giảm 1 | Số tháng giảm 1 sau mỗi lần gọi, cuối cùng bằng 0 |
| months_to_reach | Số dư đã đạt mục tiêu, trả về số tháng hiện tại | Tính lãi tháng, cộng vào số dư và gọi lại hàm với số tháng tăng 1 | Số dư tăng dần hoặc phát hiện lãi bằng 0; giới hạn tối đa 600 tháng |
| yearly_table | 	Số năm bằng 0, trả về danh sách rỗng | Tính số dư sau 12 tháng, thêm vào kết quả rồi gọi lại với số năm giảm 1 | Số năm giảm 1 sau mỗi lần gọi, cuối cùng bằng 0 |

## 4. Độ sâu đệ quy và giới hạn 600 tháng
- Hàm months_to_reach() được phép gọi tối đa 600 tháng để tìm mục tiêu.
- Nếu sau 600 tháng vẫn chưa đạt mục tiêu thì báo Cần hơn 600 tháng để đạt mục tiêu.
- Giới hạn 600 tháng giúp số tầng đệ quy nằm trong phạm vi an toàn, thấp hơn giới hạn đệ quy mặc định thường khoảng 1.000 tầng của Python.
- Nếu không giới hạn số tháng, hàm có thể gọi quá sâu và gây lỗi RecursionError.
- Nếu lãi một tháng bằng 0 thì số dư không tăng. Hàm phải báo lỗi ngay, không tiếp tục gọi đệ quy.
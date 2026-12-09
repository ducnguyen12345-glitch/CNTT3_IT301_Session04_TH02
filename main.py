"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    try:
        number = int(input(prompt).strip())
    except ValueError:
        raise ValueError(message)

    if number < low or number > high:
        raise ValueError(message)

    return number


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        try:
            match choice:

                case "1":
                    money_text = input("Tiền gửi (đồng): ")
                    new_principal = parse_money(money_text)

                    rate_text = input("Lãi suất (%/năm): ")
                    new_rate = parse_rate(rate_text)

                    principal = new_principal
                    rate_bp = new_rate

                    print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")

                case "2":
                    if principal is None:
                        print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                        continue

                    months = read_count("Số tháng: ",1,600,"Số tháng phải là số nguyên từ 1 đến 600")

                    result = balance_after(principal, rate_bp, months)

                    print(f"Sau {months} tháng: {money(result)}")

                case "3":
                    if principal is None:
                        print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                        continue

                    target_text = input("Số tiền mục tiêu (đồng): ")
                    target = parse_money(target_text)

                    months = months_to_reach(principal,rate_bp,target)

                    print(f"Cần {months} tháng để đạt {money(target)}.")

                case "4":
                    if principal is None:
                        print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                        continue

                    years = read_count("Số năm: ",1,50,"Số năm phải là số nguyên từ 1 đến 50")

                    results = yearly_table(principal, rate_bp, years)

                    for i in range(len(results)):
                        print(f"Năm {i + 1}: {money(results[i])}")

                case "5":
                    print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()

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
    text = input(prompt).strip()
    if not text.isdigit():
        raise ValueError(message)

    count = int(text)
    if not low <= count <= high:
        raise ValueError(message)
    return count


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if choice not in ("1", "2", "3", "4", "5"):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue
        if choice == "5":
            break

        try:
            if choice == "1":
                new_principal = parse_money(input("Tiền gửi (đồng): "))
                new_rate_bp = parse_rate(input("Lãi suất (%/năm): "))
                principal = new_principal
                rate_bp = new_rate_bp
                print(
                    f"Đã lưu: gửi {money(principal)}, "
                    f"lãi {rate_bp / 100:.2f}%/năm."
                )
            elif principal is None or rate_bp is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
            elif choice == "2":
                months = read_count(
                    "Số tháng: ", 1, 600,
                    "Số tháng phải là số nguyên từ 1 đến 600",
                )
                balance = balance_after(principal, rate_bp, months)
                print(f"Sau {months} tháng: {money(balance)}")
            elif choice == "3":
                target = parse_money(input("Số tiền mục tiêu (đồng): "))
                months = months_to_reach(principal, rate_bp, target)
                print(f"Cần {months} tháng để đạt {money(target)}.")
            elif choice == "4":
                years = read_count(
                    "Số năm: ", 1, 50,
                    "Số năm phải là số nguyên từ 1 đến 50",
                )
                balances = yearly_table(principal, rate_bp, years)
                for year, balance in enumerate(balances, start=1):
                    print(f"Năm {year}: {money(balance)}")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break

    print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")


if __name__ == "__main__":
    main()

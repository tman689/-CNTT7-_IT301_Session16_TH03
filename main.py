"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def view_shows(shows):
    """Menu phụ: xem lịch theo giờ hoặc theo ghế trống."""
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    choice = input("Xếp theo (1-2): ").strip()
    modes = {"1": "gio", "2": "ghe"}
    if choice not in modes:
        print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
        return
    rows, passes = sort_shows(shows, modes[choice])
    for code, film, show_time, seats in rows:
        status = "Hết vé" if seats == 0 else f"{seats} ghế trống"
        print(f"{code} | {show_time} | {film} | {status}")
    print(f"(xếp xong sau {passes} lượt)")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                view_shows(shows)
            elif choice == "2":
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                show_time = input("Giờ chiếu (HH:MM): ")
                seats = input("Số ghế trống: ")
                print(f"Đã thêm suất {add_show(shows, code, film, show_time, seats)}")
            elif choice == "3":
                code = input("Mã suất: ")
                qty = input("Số vé: ")
                print(f"Đặt vé thành công. Còn {book(shows, code, qty)} ghế")
            elif choice == "4":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            # Người dùng đóng luồng nhập hoặc bấm Ctrl+C: thoát êm
            print()
            break
    print("Tạm biệt!")


if __name__ == "__main__":
    main()
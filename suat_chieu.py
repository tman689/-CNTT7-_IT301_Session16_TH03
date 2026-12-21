"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""
import re


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_text = text.strip()
    # Đúng 2 chữ số giờ, 2 chữ số phút; chuỗi cùng độ dài nên so sánh trực tiếp được
    if not re.fullmatch(r"([01][0-9]|2[0-3]):[0-5][0-9]", time_text) or time_text < "08:00":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time_text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for show in shows:
        if show[0].upper() == code:
            return show
    raise ValueError(f"Không có suất {code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = code.strip().upper()
    if not code or any(show[0].upper() == code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")
    film = film.strip()
    if not film:
        raise ValueError("Tên phim không được để trống")
    show_time = check_time(time_text)
    seats_text = seats_text.strip()
    if not re.fullmatch(r"[0-9]+", seats_text) or int(seats_text) > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    # Chỉ thêm khi mọi dữ liệu đều hợp lệ
    shows.append([code, film, show_time, int(seats_text)])
    return code


def comes_before(a, b, mode):
    """True nếu suất a đứng trước suất b theo cách xếp mode."""
    if mode == "gio" and a[2] != b[2]:
        return a[2] < b[2]
    if mode == "ghe" and a[3] != b[3]:
        return a[3] > b[3]
    return a[0] < b[0]  # cùng khóa thì theo mã


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    rows = [show[:] for show in shows]  # bản chép, lịch gốc giữ nguyên
    passes = 0
    end = len(rows) - 1  # vị trí cuối của vùng chưa xếp
    swapped = True
    while swapped and end > 0:
        swapped = False
        passes += 1
        for j in range(end):
            if comes_before(rows[j + 1], rows[j], mode):
                rows[j], rows[j + 1] = rows[j + 1], rows[j]
                swapped = True
        end -= 1
    return rows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    qty_text = qty_text.strip()
    if not re.fullmatch(r"[0-9]+", qty_text) or not 1 <= int(qty_text) <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_text)
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
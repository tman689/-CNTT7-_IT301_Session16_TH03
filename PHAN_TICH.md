# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

Mỗi suất là `[mã (str), tên phim (str), giờ "HH:MM" (str), ghế trống (int)]`.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất | lựa chọn "1"/"2" (str) | Mỗi dòng `mã \| giờ \| phim \| n ghế trống` (0 ghế: `Hết vé`), cuối là `(xếp xong sau k lượt)` | Khác 1, 2: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| 2. Thêm suất | mã, tên phim, giờ, số ghế (str) | `Đã thêm suất <mã>` | `Lỗi: Mã suất trống hoặc đã có: <mã>`; `Lỗi: Tên phim không được để trống`; `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`; `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| 3. Đặt vé | mã, số vé (str) | `Đặt vé thành công. Còn <k> ghế` | `Lỗi: Không có suất <mã>`; `Lỗi: Số vé phải từ 1 đến 10`; `Lỗi: Suất <mã> chỉ còn <k> ghế` |
| 4. Thoát | "4" | `Tạm biệt!` | Lựa chọn menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

### Các bẫy dữ liệu

| Bẫy | Input | Output |
|---|---|---|
| 1. Cùng khóa | S1 và S5 cùng 42 ghế | S1 đứng trước S5 (so sánh mã theo chuỗi) |
| 2. Dừng sớm | lịch đã xếp / lệch một cặp kề | 1 lượt / 2 lượt |
| 3. Giờ sai | 07:59, 24:00, 9:15, 09:60, 09-15, chữ | báo lỗi giờ chiếu, không thêm suất |
| 4. Đặt sai | suất hết vé; 0 hoặc 11 vé; mã không có | báo lỗi tương ứng, số ghế không đổi |
| 5. Lịch gốc | xem theo hai cách liên tiếp | xếp trên bản chép, lịch gốc giữ thứ tự nhập |

Lưu ý: mã được so theo chuỗi nên "S10" đứng trước "S2" khi cùng khóa.

## 2. Luồng chương trình

```text
shows = make_shows()
lặp:
    in menu chính, đọc lựa chọn
    "1": in menu phụ, đọc cách xếp
         nếu khác 1, 2: báo lỗi, quay lại menu chính
         rows, k = sort_shows(shows, cách xếp); in rows và k
    "2": đọc đủ 4 trường; add_show kiểm tra mã → tên → giờ → ghế rồi mới thêm
    "3": đọc mã, số vé; book kiểm tra mã → số vé → số ghế còn rồi mới trừ
    "4": thoát vòng lặp
    khác: báo lựa chọn không hợp lệ
    ValueError: in "Lỗi: <thông báo>", lặp tiếp
in "Tạm biệt!"
```

Hàm nghiệp vụ không gọi `input()`, `print()`; chỉ `main.py` nhập xuất.

## 3. Hàm "suất a đứng trước suất b"

- Theo giờ: nếu `a.giờ != b.giờ` thì `a.giờ < b.giờ`, ngược lại `a.mã < b.mã`.
- Theo ghế: nếu `a.ghế != b.ghế` thì `a.ghế > b.ghế`, ngược lại `a.mã < b.mã`.

Giờ luôn có dạng HH:MM (cùng độ dài) nên so sánh chuỗi cho đúng thứ tự thời gian.

## 4. Bubble sort có cờ

1. Chép danh sách sang `rows`; `số lượt = 0`, `end = n - 1`, `cờ = True`.
2. Khi `cờ` còn True và `end > 0`: đặt `cờ = False`, tăng số lượt.
3. Với `j` từ 0 đến `end - 1`: nếu `rows[j+1]` đứng trước `rows[j]` thì đổi chỗ và đặt `cờ = True`.
4. Giảm `end` (phần tử cuối vùng đã đúng chỗ), quay lại bước 2.
5. Trả `(rows, số lượt)`. Danh sách rỗng hoặc 1 phần tử: 0 lượt.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chép list; lượt=0; end=n-1; cờ=True]
    B --> C{cờ và end > 0?}
    C -- Không --> Z([Trả rows, lượt])
    C -- Có --> D[cờ=False; lượt+=1; j=0]
    D --> E{j < end?}
    E -- Không --> F[end-=1]
    F --> C
    E -- Có --> G{rows j+1 đứng trước rows j?}
    G -- Có --> H[Đổi chỗ; cờ=True]
    G -- Không --> I[j+=1]
    H --> I
    I --> E
```

### Chạy tay xếp theo giờ

Ban đầu: `S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50)`

| Lượt | Các lần đổi chỗ | List sau lượt | Cờ |
|---|---|---|---|
| 1 | S1↔S2, S1↔S3, S1↔S4 | S2, S3, S4, S1, S5 | True |
| 2 | S3↔S4 | S2, S4, S3, S1, S5 | True |
| 3 | không có | S2, S4, S3, S1, S5 | False → dừng |

Lượt 3 không đổi chỗ nhưng vẫn phải chạy: sau lượt 2 cờ còn True, chương trình chưa biết list đã đúng thứ tự. Chỉ khi so hết các cặp kề mà không đổi chỗ lần nào mới chắc chắn đã xếp xong.
# PHAN_TICH.md — Bài 3: Hệ thống kiểm tra mẫu in hóa đơn của Sapo

Họ tên: ...............................  Lớp: ...............

## 1. Input / Output từng chức năng

Quy ước: mẫu in luôn được `clean` (bỏ khoảng trắng hai đầu, độ dài 1–200) trước khi kiểm tra; vị trí đếm từ 1 trên mẫu đã bỏ khoảng trắng.

| Chức năng | Input | Output trường hợp thường | Output khi gặp bẫy |
|---|---|---|---|
| Menu chính | Một dòng gõ ở "Chọn chức năng (1-4): " | Chạy chức năng 1–4 rồi in lại menu | Gõ khác 1–4 (kể cả rỗng, chữ): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`, không dừng |
| 1. Xem các mẫu | không | In `1. <mẫu>`, `2. <mẫu>`, ... theo thứ tự | Danh sách rỗng: `Chưa có mẫu in nào.` |
| 2. Thêm mẫu in | Một mẫu | Mẫu hợp lệ: thêm vào cuối, in `Đã thêm mẫu <số thứ tự>.` | Mẫu trống / chỉ khoảng trắng / > 200 ký tự: `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự`. Mẫu sai ngoặc: `Lỗi: <thông báo của check_template>`. Cả hai trường hợp đều không thêm gì |
| 3. Kiểm tra một mẫu | Cách kiểm tra (1/2), rồi mẫu | Cách 1: `Hợp lệ` hoặc `Không hợp lệ`. Cách 2: `Hợp lệ` hoặc thông báo lỗi đầu tiên kèm vị trí. Không thêm mẫu vào danh sách | Cách kiểm tra khác 1/2: `Lựa chọn không hợp lệ.` rồi về menu chính (chưa hỏi mẫu). Mẫu trống / quá dài: `Lỗi: Mẫu in phải có từ 1 đến 200 ký tự` |
| 4. Thoát | không | `Đã lưu các mẫu in. Tạm biệt!` rồi kết thúc | — |

Đầu ra của `check_template` cho từng bẫy:

| Bẫy | Mẫu | Kết quả |
|---|---|---|
| 1. Đúng số lượng, sai thứ tự | `([)]` | `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2` |
| 2. Ngoặc trong nháy kép | `"{" "}"` | hợp lệ (`None`) |
| 2. Nháy kép chưa đóng | `Lời cảm ơn "hẹn gặp lại` | `Vị trí 12: dấu nháy kép chưa được đóng` |
| 3. Lỗi đầu tiên | `a)(` | `Vị trí 2: dấu ')' không có dấu mở` (dừng ngay, không báo `(` chưa đóng) |
| 4. Còn nhiều ngoặc mở | `{[(` | `Vị trí 3: dấu '(' chưa được đóng` (ngoặc mở gần cuối nhất) |
| 5. Nhập sai | `""`, `"   "`, 201 ký tự | `Mẫu in phải có từ 1 đến 200 ký tự` (từ `clean`) |

## 2. Luồng chương trình (mã giả)

`check_template(text)`:

```text
stack = LinkedStack rỗng; quote_position = 0
với mỗi (position, char) trong text, position từ 1:
    nếu đang trong nháy kép (quote_position != 0):
        nếu char là '"': quote_position = 0        # chỉ dấu nháy đóng có nghĩa
    ngược lại nếu char là '"': quote_position = position
    ngược lại nếu char là ngoặc mở ( [ {: push (char, position)
    ngược lại nếu char là ngoặc đóng ) ] }:
        nếu stack rỗng: trả "Vị trí position: dấu 'char' không có dấu mở"
        (mở, vị trí mở) = pop
        nếu mở không khớp char: trả "Vị trí position: dấu 'char' không khớp với 'mở' ở vị trí vị trí mở"
hết chuỗi:
    nếu quote_position != 0: trả "Vị trí quote_position: dấu nháy kép chưa được đóng"
    nếu stack không rỗng: (mở, vị trí mở) = peek; trả "Vị trí vị trí mở: dấu 'mở' chưa được đóng"
    trả None   # hợp lệ
```

`main()`:

```text
templates = make_templates()
lặp:
    in menu; đọc lựa chọn
    "1": in danh sách đánh số
    "2": đọc mẫu -> add_template -> in "Đã thêm mẫu n." ; nếu ValueError: in "Lỗi: <thông báo>"
    "3": đọc cách kiểm tra; nếu không phải 1/2: in "Lựa chọn không hợp lệ." và quay lại menu
         đọc mẫu -> clean (ValueError: in "Lỗi: ...") -> in kết quả theo cách 1 hoặc 2
    "4": in lời tạm biệt, thoát vòng lặp
    khác: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Hàm nghiệp vụ (`mau_in.py`) không gọi `input()`/`print()`; mọi việc nhập xuất nằm trong `main.py`. Lỗi dữ liệu là `ValueError`, được bắt trong `main.py` nên chương trình không dừng.

## 3. Chạy tay `check_template`

Ngăn xếp viết từ đáy → đỉnh; mỗi phần tử là (ngoặc mở, vị trí). Chỉ ghi các ký tự ngoặc.

**Mẫu `Giảm (10%]`** (G1 i2 ả3 m4 ␣5 `(`6 1 7 0 8 %9 `]`10):

| Ký tự | Vị trí | Thao tác | Ngăn xếp sau bước |
|---|---|---|---|
| `(` | 6 | push | `[('(', 6)]` |
| `]` | 10 | pop được `('(', 6)`; `PAIRS[']']` là `[` khác `(` → lỗi | dừng |

Kết quả: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`.

**Mẫu `([)]`:**

| Ký tự | Vị trí | Thao tác | Ngăn xếp sau bước |
|---|---|---|---|
| `(` | 1 | push | `[('(', 1)]` |
| `[` | 2 | push | `[('(', 1), ('[', 2)]` |
| `)` | 3 | pop được `('[', 2)`; `PAIRS[')']` là `(` khác `[` → lỗi | dừng (đã bỏ `[` khỏi ngăn xếp, còn `('(', 1)`) |

Kết quả: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`.

## 4. Vì sao chỉ đếm số ngoặc là không đủ

Đếm chỉ so sánh tổng số ngoặc mở và đóng, nên bỏ qua **thứ tự** và **loại** ngoặc: `([)]` có 2 mở, 2 đóng, mỗi loại đủ cặp nhưng vẫn sai vì `)` đóng khi ngoặc mở gần nhất chưa đóng là `[`. Tương tự `)(` có số lượng bằng nhau nhưng đóng trước khi mở. Quy tắc đúng là "mở sau thì đóng trước" (vào sau ra trước), đúng là hành vi của ngăn xếp: đỉnh luôn là ngoặc mở gần nhất chưa đóng, ngoặc đóng phải khớp với đỉnh. Ngoài ra bộ đếm không biết **vị trí** lỗi, trong khi ngăn xếp lưu sẵn vị trí của mỗi ngoặc mở nên báo được cả hai vị trí. Bộ đếm cũng phải xử lý riêng phần trong nháy kép; ở đây ta dùng một cờ trạng thái để bỏ qua ngoặc trong `"..."`.

## 5. Độ phức tạp

- **Thời gian: O(n)**, n là độ dài mẫu. Mỗi ký tự được đọc đúng một lần; `push`, `pop`, `peek`, `is_empty`, `size` của `LinkedStack` đều O(1) (không duyệt, `size` đọc biến đếm `_size`). Mỗi ngoặc mở được push tối đa một lần và pop tối đa một lần. Vì n ≤ 200 nên rất nhanh.
- **Bộ nhớ ngăn xếp: O(n) trong trường hợp xấu nhất.** Ngăn xếp lớn nhất khi có nhiều ngoặc mở liên tiếp mà chưa đóng cái nào, ví dụ `((((((` hoặc `{[({[(`: ngăn xếp chứa tất cả n ngoặc mở (tối đa 200 nút). Mẫu mà ngoặc đóng ngay như `()()()` chỉ cần 1 phần tử. Phần trong nháy kép không vào ngăn xếp.

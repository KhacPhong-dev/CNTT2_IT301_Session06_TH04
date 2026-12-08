# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không nhập | Chuỗi `1. <điểm 1> -> 2. <điểm 2> -> ...` | Lộ trình rỗng: `Lộ trình đang trống.` |
| 2 | Vị trí (`int`, `1..n+1`), tên điểm (`str`, 1–40 ký tự) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` (đầu dịch `n`, cuối dịch `0`) | Không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; ngoài khoảng: `Lỗi: Vị trí phải từ 1 đến <n+1>`; tên trống/quá 40 ký tự: `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| 3 | Vị trí (`int`, `1..n`) | `Đã xóa <tên> (dịch <k> điểm).` (cuối dịch `0`) | Không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; ngoài khoảng hoặc list rỗng: `Lỗi: Vị trí phải từ 1 đến <n>` |
| 4.1 | Chọn `1` ở menu phụ | Đảo ngược tại chỗ, in `Đã đảo ngược (<m> lần đổi chỗ).` | List rỗng hoặc 1 điểm: `0` lần đổi chỗ |
| 4.2 | Chọn `2`, vị trí `k` (`int`, `1..n`) | Xoay tại chỗ, in `Đã xoay (<m> lần đổi chỗ).` (`k=1` giữ nguyên, `k=n` điểm cuối lên đầu) | Không phải số nguyên: `Lỗi: Vị trí phải là số nguyên`; ngoài `1..n`: `Lỗi: Vị trí phải từ 1 đến <n>` |
| Menu | Số chọn (`str`) | Chạy mục 1–4 rồi lặp lại; chọn `5` in `Chúc tài xế giao hàng thuận lợi!` và thoát | Menu phụ sai: `Lựa chọn không hợp lệ.`; menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Gán `route = make_route()`, lặp `while True` hiện menu chính và đọc `choice`.
2. Chọn `1`: nối và in các điểm dừng kèm số thứ tự cách nhau bởi ` -> ` (nếu rỗng báo trống).
3. Chọn `2`: gọi `read_pos` đọc vị trí, đọc tên điểm, gọi `insert_stop` trong `try...except ValueError`.
4. Chọn `3`: gọi `read_pos` đọc vị trí rồi gọi `remove_stop` trong `try...except ValueError`.
5. Chọn `4`: hiện menu phụ, nhánh `1` gọi `reverse_route`, nhánh `2` đọc `k` bằng `read_pos` rồi gọi `rotate_route`; chọn `5` chào tạm biệt và `break`.

## 3. Số điểm phải dịch

Với lộ trình đang có `n` điểm (chèn dịch lùi từ cuối về để không ghi đè, xóa dịch tiến từ vị trí xóa ra cuối rồi `pop()`):

| Thao tác | Vị trí 1 | Giữa (vị trí `pos`) | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | `n` | `n - pos + 1` (khoảng `n/2`) | `0` (vị trí `n + 1`) | `O(n)` |
| Xóa | `n - 1` | `n - pos` (khoảng `n/2`) | `0` (vị trí `n`) | `O(n)` |

## 4. Xoay bằng ba lần đảo

Ban đầu (`k = 3`, chia đoạn đầu `0..1` và đoạn sau `2..4`):
`["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu (`0..1`) | `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]` |
| Đảo đoạn sau (`2..4`) | `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]` |
| Đảo cả list (`0..4`) | `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]` |

- Vì sao đúng: tách list thành hai đoạn `A` (`k - 1` điểm đầu) và `B` (`n - k + 1` điểm sau). Sau hai lần đảo riêng từng đoạn ta được `A^R B^R`, đảo tiếp toàn bộ sẽ được `(A^R B^R)^R = (B^R)^R (A^R)^R = B A`, nên `B` lên đầu còn `A` xuống cuối và giữ đúng thứ tự cũ.
- Số lần đổi chỗ, bộ nhớ phụ: với `k = 1` là `0` lần; với `k > 1` (đặt `m = k - 1`) là `(m // 2) + ((n - m) // 2) + (n // 2) ≈ n` lần (`O(n)`). Xoay tại chỗ chỉ dùng biến chỉ số nên tốn `O(1)` bộ nhớ phụ, còn cách cắt lát tạo bản sao mới tốn `O(n)` bộ nhớ phụ.

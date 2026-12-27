# PHÂN TÍCH LỖI don_cua_khach.py

Dữ liệu dùng để chạy tay (n = 7, vị trí 0 đến 6):

```
orders = [("KH01","GH10021"), ("KH03","GH10047"), ("KH03","GH10052"), ("KH03","GH10088"),
          ("KH05","GH10113"), ("KH07","GH10160"), ("KH07","GH10194")]
keys   = ["KH01", "KH03", "KH03", "KH03", "KH05", "KH07", "KH07"]
```

## 1. Chạy tay insert_position(keys, "KH03") của mã hiện tại

| Vòng | lo | hi | mid | keys[mid] | ket_qua | Quyết định |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | KH03 | 7 | keys[mid] == target nên return 3 |

Kết quả là **3**, đúng phải là **1** (chỉ số nhỏ nhất có keys[i] >= "KH03").

## 2. Dòng nào làm KH03 thiếu hai đơn?

Dòng `if keys[mid] == target: return mid`. Dòng này dừng ngay khi gặp một phần tử bằng target, trong khi đặc tả B3 nói "không có nhánh dừng khi bằng nhau": gặp keys[mid] >= target phải ghi ket_qua = mid rồi tìm tiếp bên trái. Vì vậy hàm trả về một vị trí bất kỳ trong nhóm (ở đây là vị trí 3, đơn cuối) chứ không phải vị trí đầu, và orders_of bắt đầu đọc từ GH10088.

Tra KH01 vẫn đúng vì KH01 chỉ có một đơn. Chạy tay: vòng 1 mid = 3, KH03 > KH01 nên ket_qua = 3, hi = 2; vòng 2 mid = 1, KH03 > KH01 nên ket_qua = 1, hi = 0; vòng 3 mid = 0, keys[0] == KH01 nên return 0. Nhóm chỉ có một phần tử nên phần tử bằng cũng chính là phần tử đầu.

## 3. Chạy tay orders_of(orders, "KH07") của mã hiện tại

insert_position(keys, "KH07"): vòng 1 lo = 0, hi = 6, mid = 3, KH03 < KH07 nên lo = 4; vòng 2 lo = 4, hi = 6, mid = 5, keys[5] == KH07 nên return 5. Vậy i = 5.

| Vòng while | i | keys[i] | Kết quả |
|---|---|---|---|
| 1 | 5 | KH07 | thêm GH10160, i = 6 |
| 2 | 6 | KH07 | thêm GH10194, i = 7 |
| 3 | 7 | đọc keys[7] | **IndexError** (len(keys) = 7, chỉ số hợp lệ 0 đến 6) |

Lần đọc gây lỗi là `keys[i]` với i = 7 ở điều kiện `while keys[i] == customer`.

## 4. Vì sao IndexError chỉ xảy ra với khách có đơn ở cuối list?

Nhóm của khách kéo dài đến phần tử cuối nên i chạy tới len(keys) mà vòng while vẫn đọc keys[i]. Với khách ở giữa, i dừng ở một mã khách khác, nằm trong list nên không lỗi. Lỗi cũng xảy ra khi khách lớn hơn mọi mã (ví dụ KH09): insert_position trả len(keys) và đọc keys[len(keys)] ngay vòng đầu.

Điều kiện đúng:

```python
while i < len(keys) and keys[i] == customer:
```

Thứ tự hai vế quan trọng vì `and` trong Python dừng ngay khi vế trái sai (đánh giá ngắn mạch). Kiểm tra `i < len(keys)` trước thì khi i = len(keys) vế phải không bao giờ được tính, nên không đọc ngoài list. Đảo thứ tự thì keys[i] bị đọc trước và vẫn IndexError.

## 5. Chạy tay insert_position(keys, "KH03") của bản đã sửa

Bản sửa: `if keys[mid] >= target: ket_qua = mid; hi = mid - 1`, ngược lại `lo = mid + 1`, không còn nhánh return khi bằng.

| Vòng | lo | hi | mid | keys[mid] | ket_qua (sau vòng) | Quyết định |
|---|---|---|---|---|---|---|
| 1 | 0 | 6 | 3 | KH03 | 3 | KH03 >= KH03, ghi ket_qua = 3, hi = 2 |
| 2 | 0 | 2 | 1 | KH03 | 1 | KH03 >= KH03, ghi ket_qua = 1, hi = 0 |
| 3 | 0 | 0 | 0 | KH01 | 1 | KH01 < KH03 nên lo = 1 |

Sau vòng 3, lo = 1 > hi = 0 nên trả ket_qua = **1**, đúng.

## 6. Số bước của orders_of sau khi sửa

Tìm vị trí chèn tốn O(log n) vòng, đi sang phải lấy đơn tốn k bước, tổng cộng **O(log n + k)**. Duyệt cả list tốn O(n). Khi k nhỏ hơn nhiều so với n thì cách nhị phân nhanh hơn rõ rệt.

Lưu ý: dòng `keys = [o[0] for o in orders]` dựng list mới mỗi lần gọi, tốn O(n) thời gian và bộ nhớ. Nếu tính cả dòng này thì hàm hiện tại vẫn là O(n); phần O(log n + k) đúng khi list keys đã có sẵn.

## 7. Hàm đếm số đơn của khách bằng hai lần tìm nhị phân

Dùng hai lần tìm nhị phân:

- Lần 1: vị trí chèn trái `lower` = chỉ số nhỏ nhất có keys[i] >= customer (chính là insert_position).
- Lần 2: vị trí chèn phải `upper` = chỉ số nhỏ nhất có keys[i] > customer (đổi `>=` thành `>` trong hàm trên).

Công thức: **số đơn = upper - lower**. Ví dụ KH03: lower = 1, upper = 4 nên có 4 - 1 = 3 đơn. Khách không có đơn thì upper == lower nên được 0. Tổng chi phí O(log n), không cần đi từng đơn.

## 8. Năm bộ dữ liệu thử

Kết quả thật là kết quả chạy bản đã sửa.

| STT | Bộ dữ liệu | Khách tra | Mong đợi | Kết quả thật |
|---|---|---|---|---|
| 1 | list rỗng `[]` | KH01 | `[]` | `[]` |
| 2 | list 7 đơn, khách nhỏ hơn mọi mã | KH00 | `[]` | `[]` |
| 3 | list 7 đơn, khách lớn hơn mọi mã | KH09 | `[]` | `[]` |
| 4 | list 7 đơn, khách nhiều đơn ở giữa | KH03 | `['GH10047', 'GH10052', 'GH10088']` | `['GH10047', 'GH10052', 'GH10088']` |
| 5 | list 7 đơn, khách nhiều đơn ở cuối | KH07 | `['GH10160', 'GH10194']` | `['GH10160', 'GH10194']` |

Chạy `python don_cua_khach.py` sau khi sửa:

```
KH03 -> ['GH10047', 'GH10052', 'GH10088']
KH01 -> ['GH10021']
KH04 -> []
KH07 -> ['GH10160', 'GH10194']
```

# Phân tích lỗi đếm số cách đi trong trò chơi Lì xì MoMo

## 1. Liệt kê tay và xác định trường hợp cơ sở

Mỗi dãy dưới đây ghi các lượt đi theo thứ tự. Chẳng hạn, `1-2` và `2-1` là hai cách khác nhau.

| Số ô | Các cách đi | Số cách |
|---:|---|---:|
| 2 | `1-1`, `2` | 2 |
| 3 | `1-1-1`, `1-2`, `2-1` | 3 |
| 4 | `1-1-1-1`, `1-1-2`, `1-2-1`, `2-1-1`, `2-2` | 5 |

- `route_count(0) = 1` vì người chơi đã ở đích. Dãy gồm 0 lượt đi là một cách hợp lệ.
- `route_count(1) = 1` vì chỉ có một cách là tiến 1 ô.
- `route_count(cells) = 0` nếu `cells < 0`, vì không có cách đi hợp lệ.

Mã cũ dùng `if cells <= 1: return cells`. Với 1 ô, hàm tình cờ trả đúng 1. Với 0 ô, hàm trả 0 và làm mất các cách đi kết thúc vừa đúng ở đích. Ví dụ, với 2 ô, nhánh đi thẳng 2 ô còn lại 0 ô. Mã cũ đếm nhánh này là 0 nên chỉ tính được 1 cách thay vì 2 cách.

## 2. Ba câu hỏi kiểm tra mã hiện tại

| Câu hỏi | Trả lời |
|---|---|
| Trường hợp cơ sở trả đúng chưa? | Chỉ đúng với 1 ô. Với 0 ô, mã cũ trả 0 thay vì 1. Với số âm, mã cũ trả chính số âm đó, ví dụ `route_count(-3)` trả `-3` thay vì `0`. |
| Phần ghép hai kết quả nhỏ có đúng không? | Đúng. Với ít nhất 2 ô, lượt đầu có thể đi 1 ô hoặc 2 ô. Hai nhóm cách đi có lượt đầu khác nhau và bao quát mọi khả năng, nên số cách là `R(n - 1) + R(n - 2)`. |
| Mỗi lời gọi có tiến về cơ sở không? | Có. Với `n >= 2`, cả `n - 1` và `n - 2` đều nhỏ hơn `n`. Các nhánh cuối cùng đều tới 0 hoặc 1. |

## 3. Cây lời gọi của route_count(5)

Ký hiệu `R(n)` là `route_count(n)`. Mỗi nút là một lần gọi thực tế của mã cũ, kể cả khi cùng đối số đã xuất hiện ở nhánh khác.

```mermaid
flowchart LR
    A["R(5)"] --> B["R(4)"]
    A --> C["R(3)"]
    B --> D["R(3)"]
    B --> E["R(2)"]
    C --> F["R(2)"]
    C --> G["R(1)"]
    D --> H["R(2)"]
    D --> I["R(1)"]
    E --> J["R(1)"]
    E --> K["R(0)"]
    F --> L["R(1)"]
    F --> M["R(0)"]
    H --> N["R(1)"]
    H --> O["R(0)"]
```

Cây có tổng cộng 15 lời gọi. `route_count(3)` xuất hiện **2 lần** và `route_count(2)` xuất hiện **3 lần**.

## 4. Đo số lời gọi của mã cũ

Để đo, thêm biến toàn cục `calls` vào phiên bản đệ quy cũ. Mỗi lần vào hàm, tăng `calls` trước khi kiểm tra cơ sở. Như vậy cả lời gọi đầu tiên và các lời gọi ở lá đều được tính. Đặt lại bộ đếm về 0 trước mỗi lần thử.

Có thể chạy riêng phép đo sau trong Terminal PowerShell:

```powershell
@'
calls = 0

def route_count(cells):
    global calls
    calls += 1
    if cells <= 1:
        return cells
    return route_count(cells - 1) + route_count(cells - 2)

for n in (10, 20, 25):
    calls = 0
    route_count(n)
    print(n, calls)
'@ | python -
```

| Số ô n | Số lời gọi đo được |
|---:|---:|
| 10 | 177 |
| 20 | 21.891 |
| 25 | 242.785 |

Gọi `T(n)` là số lời gọi. Ta có `T(0) = T(1) = 1`. Với `n >= 2`, ta có `T(n) = 1 + T(n - 1) + T(n - 2)`. Số 1 là lời gọi hiện tại.

Từ công thức này, bản đồ 40 ô cần **331.160.281 lời gọi**. Mã cũ tính lại cùng một bài toán con ở nhiều nhánh. Số lời gọi tăng theo hàm mũ, có cận trên O(2ⁿ). Màn hình phải chờ vì `print` chỉ in kết quả sau khi `route_count(40)` hoàn tất.

## 5. Cách cải thiện và độ phức tạp

Chọn dùng vòng lặp để tính từ bản đồ nhỏ đến bản đồ lớn. Đặt `R(0) = 1`, `R(1) = 1`. Từ 2 ô trở đi, lấy tổng hai kết quả liền trước. Sau mỗi lần cộng, chỉ giữ lại hai kết quả cần cho lượt kế tiếp.

Với 80 ô, hai giá trị cơ sở đã biết. Vòng lặp chạy từ 2 đến 80, nghĩa là có **79 lượt tính mới**, mỗi lượt thực hiện một phép cộng. Nếu tính cả hai giá trị cơ sở, có **81 giá trị** từ `R(0)` đến `R(80)`. Kết quả cuối cùng là `37889062373143906`.

Theo mô hình đếm phép toán của bài, thời gian là **O(n)** và bộ nhớ phụ là **O(1)** vì số biến lưu kết quả không tăng theo số ô.

## 6. Ba bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa | Lý do |
|---|---:|---:|---|
| `route_count(0)` | 1 | 1 | Đã ở đích, có đúng một cách là không đi lượt nào. |
| `route_count(4)` | 5 | 5 | Có đủ 5 dãy lượt đi như bảng ở mục 1. |
| `route_count(-3)` | 0 | 0 | Số ô âm không có cách đi hợp lệ. |
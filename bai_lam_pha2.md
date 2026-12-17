# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:**Trần Đức Thành
- **Lớp:**CNTT1
- **Link repository:**https://github.com/tranthanh27022007-dotcom/HN_K25_CNTT1_CTDL-GT_H10.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**ChatGPT/Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**https://chatgpt.com/c/6b234ab2-ddac-83ec-85d3-bc9f7a6ce0e8

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
============================== warnings summary ===============================
..\..\..\..\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\anyio\pytest_plugin.py: CallSpec2
_pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 class is deprecated and will be removed in pytest 10.

2 passed, 1 warning in 0.07s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp                                    | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| --------------------------------------------- | ----------------------- | ---------------- |
| TH1. Hàng rỗng                                | Đúng                    |                  |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng       | Đúng                    |                  |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | Đúng                    |                  |
| TH4. Mã bảo hành không có trong hàng          | Đúng                    |                  |

### b) Độ phức tạp của roi_hang

| Bước                                                   | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                   |
| ------------------------------------------------------ | ---------------------- | --------------------------------------------------------------------------------- |
| Tìm node có giá trị value                              | O(n)                   | Trong trường hợp xấu nhất, phải duyệt từ `head` đến cuối hoặc không tìm thấy node |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                   | Chỉ cập nhật liên kết `next` và các trường `head`, `tail`, `_size`                |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không làm giảm độ phức tạp tổng thể của `roi_hang`, vì chi phí chủ yếu vẫn là tìm node theo giá trị, có độ phức tạp O(n) trong trường hợp xấu nhất. Danh sách liên kết đôi chỉ làm việc gỡ node khi đã có node nhanh hơn hoặc thuận tiện hơn một chút, nhưng trong trường hợp của đề vẫn cần duyệt để tìm node.

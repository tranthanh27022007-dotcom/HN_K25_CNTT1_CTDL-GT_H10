# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:**Trần Đức Thành
- **Lớp:**CNTT1
- **Link repository:**https://github.com/tranthanh27022007-dotcom/HN_K25_CNTT1_CTDL-GT_H10.git
- **Hệ điều hành (Windows/macOS):**Windows
- **Phiên bản Python (gõ `python --version`):**Python 3.14.5

## 4.1. Phân tích độ phức tạp

| Hàm       | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)             |
| --------- | -------------------------------- | --------------------------- |
| tim_may   | O(n)                             | Duyệt qua danh sách các máy |
| loc_trung | O(n)                             | Duyệt qua danh sách các máy |
| goi_het   | O(n)                             | Duyệt qua danh sách các máy |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [x] huy_bao_hanh
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [x] hoan_tac đẩy thao tác vào \_lam_lai
- [x] lam_lai
- [x] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
  if len(ma) <= 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])
```

### b) Tên lỗi Python báo

```text
Không phát sinh lỗi sau khi bổ sung đủ hai điều kiện cơ sở.

```

### b) Nguyên nhân

Hàm chỉ cần kiểm tra chuỗi rỗng hoặc có một ký tự trước khi so sánh hai đầu chuỗi. Nếu thiếu điều kiện cơ sở và gọi hàm với chuỗi con ngày càng ngắn, đệ quy có thể không dừng.

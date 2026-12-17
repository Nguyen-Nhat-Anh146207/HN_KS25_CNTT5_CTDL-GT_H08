# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:*Nguyễn Nhật Anh*
- **Lớp:*CNTT5*
- **Link repository:**https://github.com/Nguyen-Nhat-Anh146207/HN_KS25_CNTT5_CTDL-GT_H08
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):*Gemini*
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**https://gemini.google.com/app/96a42ecdd0705229

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.02s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
(Dán toàn bộ kết quả in ra từ terminal khi chạy python kiem_chung.py vào đây)

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có |
| TH2. Hàng chỉ có 1 đơn giặt, đơn giặt đó rời hàng | Đúng | Không có |
| TH3. Đơn giặt cuối rời hàng, sau đó thêm 1 đơn giặt mới | Đúng | Không có |
| TH4. Mã đơn giặt không có trong hàng | Đúng | Không có |
### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Trong trường hợp xấu nhất (node ở cuối hàng hoặc không tồn tại), vòng lặp phải duyệt tuần tự qua toàn bộ n node trong danh sách. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ thực hiện một số lượng cố định các phép cập nhật con trỏ (prev.next, head, tail) và giảm _size đi 1, không phụ thuộc vào n. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp thời gian trong trường hợp xấu nhất của cả roi_hang vẫn là O(n). Dù danh sách liên kết đôi có con trỏ trỏ ngược về node đứng trước, bước tìm node có giá trị value vẫn phải duyệt tuần tự tối đa n phần tử, trong khi bước gỡ node vốn đã là O(1).

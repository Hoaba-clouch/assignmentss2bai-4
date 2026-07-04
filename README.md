# HNKS25CNTT1_FastAPI_Session01_Ex01: API Lấy Danh Sách Sách Sắp Hết Hàng

## Giới thiệu
Bài tập này yêu cầu xây dựng một API bằng FastAPI để lấy danh sách các quyển sách sắp hết hàng trong kho. API cần xử lý các trường hợp dữ liệu không hợp lệ (thiếu thông tin, số lượng âm) và trả về thông báo phù hợp khi không có sách nào sắp hết hàng.

## Chức năng chính
*   **Endpoint:** `GET /books/low-stock`
*   **Mô tả:** Trả về danh sách các quyển sách có số lượng tồn kho nhỏ hơn hoặc bằng 5.
*   **Xử lý lỗi:**
    *   Bỏ qua sách bị thiếu trường `quantity`.
    *   Bỏ qua sách có `quantity` âm.
    *   Trả về thông báo cụ thể khi không có sách nào sắp hết hàng.

## Các phần đã thực hiện

### Phần 1: Phân tích Input/Output
*   **Input:**
    *   Yêu cầu HTTP `GET` đến URL `/books/low-stock`.
    *   Dữ liệu nội bộ (hoặc từ database) là một danh sách các đối tượng sách, mỗi đối tượng có các trường `id`, `title`, `quantity` (có thể thiếu).
*   **Output mong muốn:**
    *   Một đối tượng JSON chứa `message` (chuỗi) và `data` (danh sách các đối tượng sách).
    *   Nếu không có sách nào sắp hết hàng, `data` là một mảng rỗng `[]` và `message` là `
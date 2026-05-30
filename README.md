# Hệ Thống Quản Lý Giáo Viên Trung Tâm STEM & Tự Động Xuất Mã QR

Hệ thống quản lý thông tin hồ sơ giáo viên bằng ngôn ngữ **Python** kết hợp với cơ sở dữ liệu **SQLite**. Ứng dụng hỗ trợ phân loại nhân sự thông minh và tích hợp tính năng tự động chuyển đổi liên kết hồ sơ số thành mã QR kích thước chuẩn.

## ✦ Các Tính Năng Cốt Lõi (CRUD & QR)
* **Quản lý danh sách:** Tự động phân loại hiển thị giáo viên thành 2 nhóm riêng biệt: *Giáo viên Cơ hữu* và *Giáo viên Thỉnh giảng*.
* **Chuẩn hóa dữ liệu đầu vào (Validation):** Sử dụng **Regular Expression (Regex)** để bắt lỗi nhập liệu:
    * Mã giáo viên bắt buộc phải bắt đầu bằng `CH` (Cơ hữu) hoặc `TG` (Thỉnh giảng) kèm số phía sau.
    * Số CCCD bắt buộc phải nhập đúng 12 ký số.
    * Số điện thoại bắt buộc phải nhập từ 10 - 11 ký số.
* **Tự động nhận diện hình thức:** Hệ thống tự đọc Mã giáo viên để phân loại hợp đồng, giảm thiểu sai sót logic dữ liệu.
* **Tạo mã QR tự động:** Trích xuất link Google Drive của giáo viên và sử dụng thư viện **Pillow** để ép kích thước ảnh QR về đúng chuẩn $200 \times 200\text{ px}$.

## ✦ Kiến Trúc Mã Nguồn (Refactoring)
Dự án được tổ chức theo kiến trúc phân lớp (Layered Architecture) giúp mã nguồn sạch sẽ, dễ bảo trì:
* `main.py`: Tầng giao diện người dùng (Menu CLI điều hướng).
* `teacher_service.py`: Tầng xử lý logic nghiệp vụ và kiểm tra dữ liệu đầu vào.
* `database.py`: Tầng quản lý kết nối và tương tác với Cơ sở dữ liệu SQLite.
* `qr_service.py`: Tầng dịch vụ tiện ích xử lý hình ảnh mã QR.

## ✦ Hướng Dẫn Cài Đặt & Khởi Chạy
1. Cài đặt các thư viện bổ trợ cần thiết:
   ```bash
   pip install qrcode pillow
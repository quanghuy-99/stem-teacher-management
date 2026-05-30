import database
import teacher_service

def main():
    # Khởi tạo bảng dữ liệu khi bắt đầu chạy ứng dụng
    database.init_database()
    
    while True:
        print("\n=====================================")
        print("  HỆ THỐNG QUẢN LÝ GIÁO VIÊN STEM (SQL)  ")
        print("=====================================")
        print("1. Xem danh sách giáo viên")
        print("2. Thêm giáo viên mới")
        print("3. Sửa thông tin giáo viên")
        print("4. Xóa giáo viên")
        print("5. Tải ảnh mã QR hồ sơ (200x200)")
        print("6. Thoát chương trình")
        print("=====================================")
        
        choice = input("Vui lòng chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            teacher_service.show_teachers()
        elif choice == "2":
            teacher_service.add_teacher()
        elif choice == "3":
            teacher_service.update_teacher()
        elif choice == "4":
            teacher_service.delete_teacher()
        elif choice == "5":
            teacher_service.download_qr_menu()
        elif choice == "6":
            print("Cảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()
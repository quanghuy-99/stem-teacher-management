import re
import database  # Gọi file kết nối DB
import qr_service  # Gọi file xử lý ảnh QR

def show_teachers():
    """Đọc dữ liệu từ SQL và hiển thị phân loại theo Cơ hữu và Thỉnh giảng"""
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM teachers")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("\n" + "="*80)
        print("Hiện tại chưa có giáo viên nào trong hệ thống.")
        print("="*80)
        return

    # Tách dữ liệu thành 2 danh sách riêng biệt
    co_huu_list = []
    thinh_giang_list = []
    
    for row in rows:
        t_id = row[0] # Mã giáo viên nằm ở cột đầu tiên
        if t_id.startswith("CH"):
            co_huu_list.append(row)
        else:
            thinh_giang_list.append(row)

    print("\n" + "═"*80)
    print("               DANH SÁCH CHI TIẾT GIÁO VIÊN TRUNG TÂM STEM")
    print("═"*80)

    # 1. HIỂN THỊ NHÓM GIÁO VIÊN CƠ HỮU
    print("\n✦ GIÁO VIÊN CƠ HỮU ✦")
    print("─"*80)
    if not co_huu_list:
        print("  (Chưa có giáo viên cơ hữu nào)")
    else:
        for index, row in enumerate(co_huu_list, start=1):
            t_id, name, cccd, address, health_date, degree, has_cert, phone, drive_url = row
            cc_su_pham = "Có" if has_cert == 1 else "Không"
            print(f" {index}. [{t_id}] - Họ tên: {name}")
            print(f"    - CCCD: {cccd if cccd else 'N/A'} | Địa chỉ: {address if address else 'N/A'}")
            print(f"    - Bằng cấp: {degree if degree else 'N/A'} | CC Sư phạm: {cc_su_pham} | Ngày khám SK: {health_date if health_date else 'N/A'}")
            print(f"    - SĐT: {phone if phone else 'N/A'}")
            print(f"    - Link Hồ Sơ Drive: {drive_url if drive_url else 'Chưa cập nhật'}")
            print("    " + "┈"*70)

    # 2. HIỂN THỊ NHÓM GIÁO VIÊN THỈNH GIẢNG
    print("\n✦ GIÁO VIÊN THỈNH GIẢNG ✦")
    print("─"*80)
    if not thinh_giang_list:
        print("  (Chưa có giáo viên thỉnh giảng nào)")
    else:
        for index, row in enumerate(thinh_giang_list, start=1):
            t_id, name, cccd, address, health_date, degree, has_cert, phone, drive_url = row
            cc_su_pham = "Có" if has_cert == 1 else "Không"
            print(f" {index}. [{t_id}] - Họ tên: {name}")
            print(f"    - CCCD: {cccd if cccd else 'N/A'} | Địa chỉ: {address if address else 'N/A'}")
            print(f"    - Bằng cấp: {degree if degree else 'N/A'} | CC Sư phạm: {cc_su_pham} | Ngày khám SK: {health_date if health_date else 'N/A'}")
            print(f"    - SĐT: {phone if phone else 'N/A'}")
            print(f"    - Link Hồ Sơ Drive: {drive_url if drive_url else 'Chưa cập nhật'}")
            print("    " + "┈"*70)
            
    print("═"*80)
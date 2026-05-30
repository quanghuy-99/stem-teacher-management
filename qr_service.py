import os
import qrcode
from PIL import Image

QR_DIR = "teacher_qrcodes"

if not os.path.exists(QR_DIR):
    os.makedirs(QR_DIR)

def export_qr_200x200(teacher_id, drive_url):
    """Tạo mã QR từ link Drive và ép kích thước đúng 200x200 px"""
    if not drive_url:
        print("Giáo viên này chưa cập nhật link hồ sơ Google Drive!")
        return None
    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=10,
            border=2,
        )
        qr.add_data(drive_url)
        qr.make(fit=True)

        img_raw = qr.make_image(fill_color="black", back_color="white")
        img_pil = img_raw.convert("RGB")
        img_resized = img_pil.resize((200, 200), Image.Resampling.LANCZOS)
        
        file_path = os.path.join(QR_DIR, f"{teacher_id}_qr_200x200.png")
        img_resized.save(file_path)
        return file_path
    except Exception as e:
        print(f"Lỗi trong quá trình xuất mã QR: {e}")
        return None
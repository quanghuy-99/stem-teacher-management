import sqlite3

DB_FILE = "stem_center.db"

def get_connection():
    """Tạo và trả về kết nối tới Database"""
    return sqlite3.connect(DB_FILE)

def init_database():
    """Khởi tạo database và tạo bảng teachers nếu chưa tồn tại"""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS teachers (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            cccd TEXT,
            address TEXT,
            health_check_date TEXT,
            degree TEXT,
            has_pedagogy_cert INTEGER,
            phone TEXT,
            drive_url TEXT
        )
    ''')
    conn.commit()
    conn.close()
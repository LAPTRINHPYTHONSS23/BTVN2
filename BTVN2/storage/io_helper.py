import os

def safe_create_dir(path):
    # Dùng exist_ok=True để không văng lỗi nếu thư mục đã tồn tại
    os.makedirs(path, exist_ok=True)
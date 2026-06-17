from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

def run_system():
    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    
    # Tạo sẵn các thư mục cần thiết
    safe_create_dir("media_vault/audio")
    safe_create_dir("media_vault/video")
    
    print("---------------------------------------------------------------------------")
    
    success_count = 0
    for file_info in raw_files:
        print(f"\n[TỆP TIN: {file_info['filename']}]")
        
        # Kiểm tra ngày tháng
        upload_date = parse_and_inspect_date(file_info['upload_at'])
        if not upload_date:
            continue
            
        # Tính toán
        blocks = calculate_disk_blocks(file_info['size_bytes'])
        
        # Phân loại
        category = "audio" if file_info['filename'].endswith(".mp3") else "video"
        
        print(f" + Dung lượng thực tế: {file_info['size_bytes']:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")
        print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{category}')")
        success_count += 1

    print("========================================================")
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công. Hệ thống ổn định.")

if __name__ == "__main__":
    run_system()
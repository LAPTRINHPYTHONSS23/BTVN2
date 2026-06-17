import math

def calculate_disk_blocks(size_bytes, block_size=4096):
    # Sử dụng math.ceil để làm tròn lên số block
    return math.ceil(size_bytes / block_size)
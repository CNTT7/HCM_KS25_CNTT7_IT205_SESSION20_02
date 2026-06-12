# Dữ liệu từ API: (Tên, Số trận, MMR)
player_records = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR
    ("Optimus", 100, "N/A"),   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
    ("Kiaya", 110, 2600)       # Tuyển thủ phía sau (để kiểm tra tính năng không bị sập)
]

def calculate_bonus(matches_played: int, mmr: int) -> float:
    """
    Hàm chuyên biệt (Modular) dùng để tính toán điểm thưởng RP.
    Công thức: Bonus RP = (Số trận * 10) + (MMR * 0.5)
    """
    return (matches_played * 10) + (mmr * 0.5)


def process_end_of_season_bonus(records):
    """
    Hàm chính xử lý danh sách hồ sơ, bẫy lỗi và in kết quả bảng tính thưởng.
    """
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    
    for record in records:
        # Lấy tên tuyển thủ trước để phục vụ việc in thông báo lỗi chính xác
        player_name = record[0]
        
        try:
            # 1. Bẫy lỗi IndexError bằng cách kiểm tra hoặc truy cập phần tử
            matches_played = record[1]
            mmr_raw = record[2]  # Nếu thiếu phần tử, dòng này sẽ ném ra IndexError
            
            # 2. Bẫy lỗi ValueError khi ép kiểu số
            mmr = int(mmr_raw)
            
            # Gọi hàm tính toán đã tách biệt
            bonus_rp = calculate_bonus(matches_played, mmr)
            print(f"Tuyển thủ {player_name} nhận được {bonus_rp} RP")
            
        except IndexError:
            # Xử lý khi tuple bị thiếu thông tin (như trường hợp của SofM)
            print(f"[{player_name}]: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue  # Bỏ qua và chạy tiếp tuyển thủ sau
            
        except ValueError:
            # Xử lý khi MMR không phải là số (như trường hợp của Optimus)
            print(f"[{player_name}]: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue  # Bỏ qua và chạy tiếp tuyển thủ sau

# Chạy hệ thống trao thưởng
process_end_of_season_bonus(player_records)


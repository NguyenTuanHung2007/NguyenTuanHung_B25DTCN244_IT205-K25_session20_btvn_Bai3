import logging

# Cấu hình logging
logging.basicConfig(
    filename='tournament_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    encoding='utf-8'
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]

def display_matches(match_list):
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống")
        return

    logging.info("User viewed the match list.")
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
    print("-" * 70)
    for match in match_list:
        score = f"{match['score_a']}-{match['score_b']}"
        print(f"{match['match_id']:<10} | {match['team_a']:<15} | {match['team_b']:<15} | {score:<7} | {match['status']}")

def add_match(match_list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    m_id = input("Nhập mã trận đấu: ").strip()
    
    if not m_id:
        print("Mã trận đấu không được để trống")
        logging.warning("User tried to add a match with empty match ID.")
        return

    for match in match_list:
        if match["match_id"] == m_id:
            print(f"Lỗi: Mã trận đấu {m_id} đã tồn tại")
            logging.warning(f"Match ID {m_id} already exists.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        print("Tên đội không được để trống")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": m_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"Thành công: Đã thêm trận đấu {m_id}")
    logging.info(f"Match {m_id} added successfully")

def update_score(match_list):
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    m_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = None
    for match in match_list:
        if match["match_id"] == m_id:
            target_match = match
            break
            
    if not target_match:
        print(f"Không tìm thấy trận đấu mang mã {m_id}")
        logging.warning(f"User tried to update non-existing match {m_id}")
        return

    print(f"Trận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")
    
    scores = []
    for team in [target_match['team_a'], target_match['team_b']]:
        while True:
            try:
                val = int(input(f"Nhập điểm {team}: "))
                if val < 0:
                    print("Điểm số phải lớn hơn hoặc bằng 0")
                    logging.error(f"Negative score input detected: {val}")
                    continue
                scores.append(val)
                break
            except ValueError as e:
                print("Điểm số phải là số nguyên. Vui lòng nhập lại")
                logging.error(f"Invalid score input. Error: {e}")

    target_match["score_a"] = scores[0]
    target_match["score_b"] = scores[1]

    if scores[0] == 0 and scores[1] == 0:
        confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").lower()
        if confirm == 'y':
            target_match["status"] = "Completed"
    else:
        target_match["status"] = "Completed"

    print(f"Thành công: Đã cập nhật tỷ số trận đấu {m_id}")
    logging.info(f"Match {m_id} score updated successfully")

def determine_winner(match):
    if match["status"] != "Completed":
        return "Not Started"
    if match["score_a"] > match["score_b"]:
        return match["team_a"]
    elif match["score_b"] > match["score_a"]:
        return match["team_b"]
    else:
        return "Draw"

def generate_report(match_list):
    completed_matches = [m for m in match_list if m["status"] == "Completed"]
    
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    if not completed_matches:
        print("Chưa có trận đấu nào hoàn thành")
    else:
        for match in completed_matches:
            winner = determine_winner(match)
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}")
    
    print(f"\nTổng số trận đã hoàn thành: {len(completed_matches)}")
    logging.info("User generated tournament report.")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
    print("1. Hiển thị lịch thi đấu & Kết quả")
    print("2. Thêm trận đấu mới")
    print("3. Cập nhật tỷ số trận đấu")
    print("4. Báo cáo thống kê")
    print("5. Thoát chương trình")
    
    choice = input("Chọn chức năng (1-5): ")
    
    if choice == "1":
        display_matches(matches)
    elif choice == "2":
        add_match(matches)
    elif choice == "3":
        update_score(matches)
    elif choice == "4":
        generate_report(matches)
    elif choice == "5":
        logging.info("System closed by user")
        print("Cảm ơn bạn đã sử dụng hệ thống")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        logging.warning("Invalid menu choice selected")
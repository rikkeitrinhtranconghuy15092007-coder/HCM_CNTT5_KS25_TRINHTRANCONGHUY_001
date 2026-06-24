class Player:
    def __init__(self, id, name, speed_score, technique_score, goal_score):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        self.average_score = 0.0
        self.performance_type = ""
        
        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        raw_score = (self.speed_score * 0.3) + (self.technique_score * 0.4) + (self.goal_score * 0.3)
        self.average_score = round(raw_score, 2)

    def classify_performance(self):
        if self.average_score < 5.0:
            self.performance_type = "Dự bị yếu"
        if 5.0 < self.average_score< 6.5:
            self.performance_type = "Trung bình "
        if 6.5 < self.average_score< 8.0:
            self.performance_type = "Ngôi sao"
     


class PlayerManager:
    def __init__(self):
        self.players = []

    def show_all(self):
        if len(self.players) == 0:
            print("Danh sách cầu thủ đang rỗng!")
            return
        print("-" * 110)
        print(f"{'Mã cầu thủ':<12} | {'Họ tên':<25} | {'Tốc độ':<8} | {'Kỹ thuật':<8} | {'Ghi bàn':<8} | {'Điểm phong độ':<15} | {'Phân loại'}")
        print("-" * 110)
        for p in self.players:
            print(f"{p.id:<12} | {p.name:<25} | {p.speed_score:<8} | {p.technique_score:<8} | {p.goal_score:<8} | {p.average_score:<15} | {p.performance_type}")
        print("-" * 110)
    

    def add_player(self, player):
        self.players.append(player)
        print("Thêm cầu thủ thành công!")


    def update_player(self, player_id, speed_score, technique_score, goal_score):
        for p in self.players:
            if p.id == player_id:
                p.speed_score = speed_score
                p.technique_score = technique_score
                p.goal_score = goal_score
                p.calculate_average()
                p.classify_performance()
                print("Cập nhật cầu thủ thành công!")
                return
        print("Không tìm thấy cầu thủ cần cập nhật")

    def delete_player(self, player_id):
        for p in self.players:
            if p.id == player_id:
                confirm = input("Bạn có chắc muốn xóa cầu thủ này không? (Y/N): ").strip()
                if confirm == "Y" or confirm == "y":
                    self.players.remove(p)
                    print("Xóa cầu thủ thành công!")
                    return
                if confirm == "N" or confirm == "n":
                    print("Đã hủy thao tác!")
                    return
                print("Vui lòng nhập kí tự khác")
                return
            print("Không tìm thấy cầu thủ cần xóa ")

    def search_player(self, keyword):
        found = False
        keyword = keyword.lower()
        print("--- KẾT QUẢ TÌM KIẾM ---")
        for p in self.players:
            if keyword in p.name.lower():
                print(f"Mã: {p.id} | Họ tên: {p.name} | Điểm TB: {p.average_score} | Phong độ: {p.performance_type}")
                found = True
            if not found:
             print("Không tìm thấy cầu thủ phù hợp!")

manager = PlayerManager()

def get_non_empty_string(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input != "":
            return user_input
        print("Dữ liệu không được để trống!")

def get_valid_float_score(prompt):
    while True:
        try:
            val = float(input(prompt))
            if 0.0 <= val <= 10.0:
                return val
            print("Điểm phải từ 0 đến 10!")
        except ValueError:
            print("Lỗi vui lòng nhập lại nha")

def display_feature():
    manager.show_all()

def add_feature():
    print("\n--- THÊM CẦU THỦ MỚI ---")
    while True:
        player_id = get_non_empty_string("Nhập mã cầu thủ: ")
        is_duplicate = False
        for p in manager.players:
            if p.id == player_id:
                is_duplicate = True
        if not is_duplicate:
            break
        print("Mã cầu thủ không được trùng!")
        print("Vui lòng nhập lại ")

    player_name = get_non_empty_string("Nhập họ tên cầu thủ: ")
    speed = get_valid_float_score("Nhập điểm tốc độ (0-10): ")
    technique = get_valid_float_score("Nhập điểm kỹ thuật (0-10): ")
    goal = get_valid_float_score("Nhập điểm ghi bàn (0-10): ")

    new_player = Player(player_id, player_name, speed, technique, goal)
    manager.add_player(new_player)

def update_feature():
    print("\n--- CẬP NHẬT THÔNG TIN CẦU THỦ ---")
    player_id = get_non_empty_string("Nhập mã cầu thủ cần cập nhật: ")
    
    is_exist = False
    for p in manager.players:
        if p.id == player_id:
            is_exist = True
    if not is_exist:
        print("Không tìm thấy cầu thủ cần cập nhật!")
        return

    speed = get_valid_float_score("Nhập điểm tốc độ mới (0-10): ")
    technique = get_valid_float_score("Nhập điểm kỹ thuật mới (0-10): ")
    goal = get_valid_float_score("Nhập điểm ghi bàn mới (0-10): ")
    
    manager.update_player(player_id, speed, technique, goal)

def delete_feature():
    print("\n--- XÓA CẦU THỦ ---")
    player_id = get_non_empty_string("Nhập mã cầu thủ cần xóa: ")
    manager.delete_player(player_id)

def search_feature():
    print("\n--- TÌM KIẾM CẦU THỦ ---")
    keyword = get_non_empty_string("Nhập tên cầu thủ cần tìm: ")
    manager.search_player(keyword)

def exit_feature():
    print("Cảm ơn các bạn đã sử dụng hệ thống quản lý bóng đá!")
    exit()

def invalid_choice():
    print("Lựa chọn không hợp lệ!")

def show_menu():
    print("==============Menu==================")
    print("1.Hiển thị danh sách cầu thủ")
    print("2.Thêm cầu thủ mới ")
    print("3.Cập nhập thông tin cầu thủ ")
    print("4.Xóa cầu thủ")
    print("5.Tìm kiếm cầu thủ ")
    print("6.Thoát chương trình")
    print("====================================")

def main():
    menu_actions = {
        "1": display_feature,
        "2": add_feature,
        "3": update_feature,
        "4": delete_feature,
        "5": search_feature,
        "6": exit_feature
    }

    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        action = menu_actions.get(choice, invalid_choice)
        action()

if __name__ == "__main__":
    main()
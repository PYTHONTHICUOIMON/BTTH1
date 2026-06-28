class Player:
    def __init__(self, player_id, name, speed_score, technique_score, goal_score):
        self.id = player_id
        self.name = name
        self.speed_score = float(speed_score)
        self.technique_score = float(technique_score)
        self.goal_score = float(goal_score)
        self.average_score = 0.0
        self.performance_type = ""
        # Tự động tính điểm và phân loại ngay khi khởi tạo
        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        # Công thức: Điểm tốc độ × 30% + điểm kỹ thuật × 40% + điểm ghi bàn × 30%
        self.average_score = round(self.speed_score * 0.3 + self.technique_score * 0.4 + self.goal_score * 0.3, 2)

    def classify_performance(self):
        if self.average_score < 5.0:
            self.performance_type = "Dự bị yếu"
        elif 5.0 <= self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif 6.5 <= self.average_score < 8.0:
            self.performance_type = "Tốt"
        else:
            self.performance_type = "Ngôi sao"

class PlayerManager:
    def __init__(self):
        self.players = []

    def _find_player_by_id(self, player_id):
        # Hàm nội bộ hỗ trợ tìm cầu thủ theo ID
        for player in self.players:
            if player.id == player_id:
                return player
        return None

    def show_all(self):
        if not self.players:
            print("\nDanh sách cầu thủ đang rỗng!")
            return
        
        print("\n" + "="*85)
        print(f"{'Mã CT':<10} | {'Họ tên':<20} | {'Tốc độ':<10} | {'Kỹ thuật':<10} | {'Ghi bàn':<10} | {'Điểm PĐ':<10} | {'Phân loại'}")
        print("-" * 85)
        for p in self.players:
            print(f"{p.id:<10} | {p.name:<20} | {p.speed_score:<10} | {p.technique_score:<10} | {p.goal_score:<10} | {p.average_score:<10} | {p.performance_type}")
        print("="*85)

    def add_player(self):
        print("\n--- THÊM CẦU THỦ ---")
        player_id = input("Nhập mã cầu thủ: ").strip()
        if not player_id:
            print("Lỗi: Mã cầu thủ không được rỗng!")
            return
        if self._find_player_by_id(player_id):
            print("Lỗi: Mã cầu thủ đã tồn tại!")
            return
        
        name = input("Nhập họ tên: ").strip()
        if not name:
            print("Lỗi: Họ tên không được rỗng!")
            return
        
        try:
            speed = float(input("Nhập điểm tốc độ (0-10): "))
            tech = float(input("Nhập điểm kỹ thuật (0-10): "))
            goal = float(input("Nhập điểm ghi bàn (0-10): "))
            if not (0 <= speed <= 10 and 0 <= tech <= 10 and 0 <= goal <= 10):
                print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
                return
        except ValueError:
            print("Lỗi: Điểm phải là một con số hợp lệ!")
            return
        
        new_player = Player(player_id, name, speed, tech, goal)
        self.players.append(new_player)
        print("Thêm cầu thủ thành công!")

    def update_player(self):
        print("\n--- CẬP NHẬT CẦU THỦ ---")
        player_id = input("Nhập mã cầu thủ cần cập nhật: ").strip()
        player = self._find_player_by_id(player_id)
        
        if not player:
            print("Không tìm thấy cầu thủ cần cập nhật!")
            return
        
        try:
            speed = float(input("Nhập điểm tốc độ mới (0-10): "))
            tech = float(input("Nhập điểm kỹ thuật mới (0-10): "))
            goal = float(input("Nhập điểm ghi bàn mới (0-10): "))
            if not (0 <= speed <= 10 and 0 <= tech <= 10 and 0 <= goal <= 10):
                print("Lỗi: Điểm số phải nằm trong khoảng từ 0 đến 10!")
                return
        except ValueError:
            print("Lỗi: Điểm phải là một con số hợp lệ!")
            return
        
        # Cập nhật thông tin
        player.speed_score = speed
        player.technique_score = tech
        player.goal_score = goal
        
        # Tính toán lại dữ liệu
        player.calculate_average()
        player.classify_performance()
        print("Cập nhật thông tin cầu thủ thành công!")

    def delete_player(self):
        print("\n--- XÓA CẦU THỦ ---")
        player_id = input("Nhập mã cầu thủ cần xóa: ").strip()
        player = self._find_player_by_id(player_id)
        
        if not player:
            print("Không tìm thấy cầu thủ cần xóa!")
            return
        
        confirm = input(f"Bạn có chắc muốn xóa cầu thủ '{player.name}' không? (Y/N): ").strip().upper()
        if confirm == 'Y':
            self.players.remove(player)
            print("Xóa cầu thủ thành công!")
        elif confirm == 'N':
            print("Đã hủy thao tác xóa.")
        else:
            print("Lựa chọn không hợp lệ!")

    def search_player(self):
        print("\n--- TÌM KIẾM CẦU THỦ ---")
        search_term = input("Nhập mã hoặc tên cầu thủ cần tìm: ").strip().lower()
        found = False
        
        for p in self.players:
            if search_term in p.id.lower() or search_term in p.name.lower():
                if not found:
                    print("\n" + "="*85)
                    print(f"{'Mã CT':<10} | {'Họ tên':<20} | {'Tốc độ':<10} | {'Kỹ thuật':<10} | {'Ghi bàn':<10} | {'Điểm PĐ':<10} | {'Phân loại'}")
                    print("-" * 85)
                
                print(f"{p.id:<10} | {p.name:<20} | {p.speed_score:<10} | {p.technique_score:<10} | {p.goal_score:<10} | {p.average_score:<10} | {p.performance_type}")
                found = True
                
        if found:
            print("="*85)
        else:
            print("Không tìm thấy cầu thủ nào khớp với từ khóa!")

def main():
    manager = PlayerManager()
    while True:
        print("\n================ MENU ================")
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Thêm cầu thủ mới")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xóa cầu thủ")
        print("5. Tìm kiếm cầu thủ")
        print("6. Thoát")
        print("======================================")
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == '1':
            manager.show_all()
        elif choice == '2':
            manager.add_player()
        elif choice == '3':
            manager.update_player()
        elif choice == '4':
            manager.delete_player()
        elif choice == '5':
            manager.search_player()
        elif choice == '6':
            print("Thoát chương trình. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 6.")

if __name__ == '__main__':
    main()
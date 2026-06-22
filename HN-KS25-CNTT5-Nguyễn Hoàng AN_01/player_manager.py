from tabulate import tabulate

class Player:
    def __init__(self, player_id, name, speed_score, technique_score, goal_score):
        self.id = player_id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        self.average_score = 0
        self.performance_type = ""
        self.calculate_average()
        self.classify_performance()

    def calculate_average(self):
        self.average_score = round(
            self.speed_score * 0.3 +
            self.technique_score * 0.4 +
            self.goal_score * 0.3, 2
        )

    def classify_performance(self):
        if self.average_score < 5:
            self.performance_type = "Du bi yeu"
        elif self.average_score < 6.5:
            self.performance_type = "Trung binh"
        elif self.average_score < 8:
            self.performance_type = "Tot"
        else:
            self.performance_type = "Ngoi sao"


class PlayerManager:
    def __init__(self):
        self.players = []

    def input_score(self, message):
        while True:
            try:
                score = float(input(message))
                if 0 <= score <= 10:
                    return score
                print("Diem phai tu 0 den 10!")
            except ValueError:
                print("Vui long nhap dung dinh dang so!")

    def find_player(self, player_id):
        for player in self.players:
            if player.id == player_id:
                return player
        return None

    def show_all(self):
        if not self.players:
            print("Danh sach cau thu dang rong!")
            return

        data = []
        for p in self.players:
            data.append([
                p.id, p.name, p.speed_score, p.technique_score,
                p.goal_score, p.average_score, p.performance_type
            ])

        print(tabulate(
            data,
            headers=["Ma CT","Ho ten","Toc do","Ky thuat","Ghi ban","Phong do","Phan loai"],
            tablefmt="grid"
        ))

    def add_player(self):
        player_id = input("Ma cau thu: ").strip()
        if not player_id:
            print("Ma cau thu khong duoc rong!")
            return
        if self.find_player(player_id):
            print("Ma cau thu da ton tai!")
            return

        name = input("Ho ten cau thu: ").strip()
        if not name:
            print("Ho ten khong duoc rong!")
            return

        speed = self.input_score("Diem toc do: ")
        technique = self.input_score("Diem ky thuat: ")
        goal = self.input_score("Diem ghi ban: ")

        self.players.append(Player(player_id, name, speed, technique, goal))
        print("Them cau thu thanh cong!")

    def update_player(self):
        player_id = input("Nhap ma cau thu: ").strip()
        player = self.find_player(player_id)

        if player is None:
            print("Khong tim thay cau thu can cap nhat!")
            return

        player.speed_score = self.input_score("Diem toc do moi: ")
        player.technique_score = self.input_score("Diem ky thuat moi: ")
        player.goal_score = self.input_score("Diem ghi ban moi: ")

        player.calculate_average()
        player.classify_performance()
        print("Cap nhat cau thu thanh cong!")

    def delete_player(self):
        player_id = input("Nhap ma cau thu: ").strip()
        player = self.find_player(player_id)

        if player is None:
            print("Khong tim thay cau thu can xoa!")
            return

        choice = input("Ban co chac muon xoa cau thu nay khong? (Y/N): ").strip().upper()

        if choice == "Y":
            self.players.remove(player)
            print("Xoa cau thu thanh cong!")
        elif choice == "N":
            print("Da huy thao tac!")
        else:
            print("Nhap chua dung!")

    def search_player(self):
        keyword = input("Nhap ten cau thu: ").strip().lower()
        data = []

        for p in self.players:
            if keyword in p.name.lower():
                data.append([p.id, p.name, p.average_score, p.performance_type])

        if not data:
            print("Khong tim thay cau thu phu hop!")
            return

        print(tabulate(
            data,
            headers=["Ma CT","Ho ten","Phong do","Phan loai"],
            tablefmt="grid"
        ))

    def statistics(self):
        if not self.players:
            print("Danh sach cau thu dang rong!")
            return

        du_bi = 0
        trung_binh = 0
        tot = 0
        ngoi_sao = 0

        for p in self.players:
            if p.performance_type == "Du bi yeu":
                du_bi += 1
            elif p.performance_type == "Trung binh":
                trung_binh += 1
            elif p.performance_type == "Tot":
                tot += 1
            else:
                ngoi_sao += 1

        print("\n===== THONG KE PHONG DO =====")
        print("Du bi yeu:", du_bi)
        print("Trung binh:", trung_binh)
        print("Tot:", tot)
        print("Ngoi sao:", ngoi_sao)


def menu():
    print("\n================ MENU ================")
    print("1. Hien thi danh sach cau thu")
    print("2. Them cau thu moi")
    print("3. Cap nhat thong tin cau thu")
    print("4. Xoa cau thu")
    print("5. Tim kiem cau thu")
    print("6. Thong ke phong do")
    print("7. Thoat")
    print("=====================================")


def main():
    manager = PlayerManager()

    while True:
        menu()
        choice = input("Nhap lua chon cua ban: ")

        if choice == "1":
            manager.show_all()
        elif choice == "2":
            manager.add_player()
        elif choice == "3":
            manager.update_player()
        elif choice == "4":
            manager.delete_player()
        elif choice == "5":
            manager.search_player()
        elif choice == "6":
            manager.statistics()
        elif choice == "7":
            print("Cam on ban da su dung he thong quan ly cau thu bong da!")
            break
        else:
            print("Lua chon khong hop le!")
if __name__ == "__main__":
    main()

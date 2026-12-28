"""Tâm Anh Visit Lookup CLI."""
from lich_kham import make_visits, check_doctor, visits_of, add_visit


def show_menu():
    """In menu chính."""
    print()
    print("===== TÂM ANH - LỊCH KHÁM TRONG NGÀY =====")
    print("1. Xem lịch khám")
    print("2. Tra lượt khám của bác sĩ")
    print("3. Thêm lượt khám")
    print("4. Thoát")


def show_rows(rows, start):
    """In các lượt khám kèm vị trí trong lịch."""
    for index, (doctor, time_text, patient) in enumerate(rows, start):
        print("%d. %s | %s | %s" % (index, doctor, time_text, patient))


def main():
    """Chạy vòng lặp menu, bắt lỗi dữ liệu để chương trình không bị dừng."""
    visits = make_visits()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_rows(visits, 0)
        elif choice == "2":
            try:
                doctor = check_doctor(input("Mã bác sĩ: "))
                start, rows = visits_of(visits, doctor)
                show_rows(rows, start)
                if rows:
                    end_position = start + len(rows) - 1
                    print(f"{doctor}: {len(rows)} lượt khám, từ vị trí {start} đến {end_position}")
                else:
                    print(f"{doctor}: chưa có lượt khám (vị trí chèn {start})")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                doctor = input("Mã bác sĩ: ")
                time_text = input("Giờ khám (HH:MM): ")
                patient = input("Mã bệnh nhân: ")
                doctor = check_doctor(doctor)
                position = add_visit(visits, doctor, time_text, patient)
                print(f"Đã thêm {doctor} lúc {time_text.strip()} ở vị trí {position}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print(f"Lịch có {len(visits)} lượt khám. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()

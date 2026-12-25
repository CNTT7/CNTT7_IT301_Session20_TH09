"""Chương trình menu dòng lệnh sổ tour Vietravel. Chạy: python main.py"""
from so_tour import TourBook, make_rows, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETRAVEL - LỊCH KHỞI HÀNH TOUR =====")
    print("1. Xem lịch tour")
    print("2. Thêm tour")
    print("3. Đặt chỗ")
    print("4. Tìm tour gần nhất còn đủ chỗ")
    print("5. Đếm tour trong khoảng ngày")
    print("6. Đo bản cũ và bản mới")
    print("7. Thoát")


def main():
    """Vòng lặp menu dùng TourBook; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    book = TourBook(make_rows())
    while True:
        show_menu()
        menu = input("Chọn chức năng (1-7): ").strip()
        if menu == "1":
            for date, code, seats in book.listing():
                print("%s | %s | còn %d chỗ" % (date, code, seats))
        elif menu == "2":
            date = input("Ngày khởi hành: ")
            code = input("Mã tour: ")
            seats = input("Số chỗ: ")
            try:
                added = book.add(date, code, seats)
                print("Đã thêm " + added)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif menu == "3":
            code = input("Mã tour: ")
            seats = input("Số chỗ cần đặt: ")
            try:
                left = book.book(code, seats)
                print("Đặt xong, tour còn %d chỗ" % left)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif menu == "4":
            date = input("Từ ngày: ")
            seats = input("Số chỗ cần: ")
            try:
                result = book.next_tour(date, seats)
                if result is None:
                    print("Không có tour phù hợp")
                else:
                    found_date, code, left = result
                    print("Tour gần nhất: %s ngày %s (còn %d chỗ)" % (code, found_date, left))
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif menu == "5":
            start = input("Từ ngày: ")
            end = input("Đến ngày: ")
            try:
                count = book.count_between(start, end)
                print("Có %d tour" % count)
            except ValueError as error:
                print("Lỗi: " + str(error))
        elif menu == "6":
            print("n | bản cũ (ms) | bản mới (ms)")
            for count, ms_old, ms_new in benchmark():
                print("%d | %.1f | %.1f" % (count, ms_old, ms_new))
        elif menu == "7":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 7.")


if __name__ == "__main__":
    main()

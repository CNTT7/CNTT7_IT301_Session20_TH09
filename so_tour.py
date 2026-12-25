"""Sổ lịch khởi hành tour Vietravel: viết lại bản cũ duyệt tuần tự bằng tìm kiếm nhị phân, giữ nguyên kết quả và lỗi."""
from bisect import bisect_left, bisect_right, insort
import random
import timeit


def merge_sort_rows(rows):
    """Sap xep (ngay, ma, cho) bang merge sort, khong dung sorted() hay sort()."""
    if len(rows) <= 1:
        return [list(row) for row in rows]
    middle = len(rows) // 2
    left = merge_sort_rows(rows[:middle])
    right = merge_sort_rows(rows[middle:])
    merged = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i][:2] <= right[j][:2]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def make_rows():
    """Có sẵn. Dữ liệu mẫu: (ngày khởi hành, mã tour, số chỗ còn)."""
    return [("2027-01-05", "VT0003", 12), ("2027-01-05", "VT0001", 0), ("2027-01-12", "VT0004", 4),
            ("2027-01-19", "VT0002", 20), ("2027-01-26", "VT0005", 2), ("2027-02-02", "VT0006", 30)]


def check_code(text):
    """Có sẵn. Mã tour dạng VT và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    c = text.strip().upper()
    if len(c) != 6 or c[:2] != "VT" or not c[2:].isdigit():
        raise ValueError("Mã tour phải có dạng VT và 4 chữ số")
    return c


def check_date(text):
    """Có sẵn. Ngày dạng YYYY-MM-DD (tháng 01-12, ngày 01-31); trả chuỗi đã bỏ khoảng trắng."""
    t = text.strip()
    p = t.split("-")
    if len(t) != 10 or len(p) != 3 or not all(x.isdigit() for x in p) or len(p[0]) != 4 \
            or not 1 <= int(p[1]) <= 12 or not 1 <= int(p[2]) <= 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")
    return t


def check_seats(text):
    """Có sẵn. Số chỗ nguyên từ 1 đến 60 (khi thêm tour, đặt chỗ, tìm tour); trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 60:
        raise ValueError("Số chỗ phải là số nguyên từ 1 đến 60")
    return int(t)


class SlowTourBook:
    """Có sẵn. Bản cũ: đúng nhưng chậm. Lịch xếp theo (ngày, mã); mọi thao tác duyệt từ đầu danh sách."""

    def __init__(self, rows=()):
        self.rows = sorted([list(r) for r in rows])

    def add(self, date_text, code, seats_text):
        """Có sẵn. Thêm tour (kiểm tra theo thứ tự: mã, trùng mã, ngày, số chỗ); trả mã."""
        c = check_code(code)
        for row in self.rows:
            if row[1] == c:
                raise ValueError("Mã tour đã có: " + c)
        d, s = check_date(date_text), check_seats(seats_text)
        self.rows.append([d, c, s])
        self.rows.sort()
        return c

    def book(self, code, seats_text):
        """Có sẵn. Đặt chỗ; trả số chỗ còn lại."""
        c, k = check_code(code), check_seats(seats_text)
        for row in self.rows:
            if row[1] == c:
                if row[2] < k:
                    raise ValueError("Tour %s chỉ còn %d chỗ" % (c, row[2]))
                row[2] -= k
                return row[2]
        raise ValueError("Không có tour: " + c)

    def next_tour(self, date_text, seats_text):
        """Có sẵn. Tour đầu tiên (theo ngày, rồi mã) khởi hành từ ngày date trở đi và còn ít nhất seats chỗ; không có thì None."""
        d, k = check_date(date_text), check_seats(seats_text)
        for row in self.rows:
            if row[0] >= d and row[2] >= k:
                return tuple(row)
        return None

    def count_between(self, start_text, end_text):
        """Có sẵn. Số tour khởi hành từ start đến end (gồm cả hai đầu)."""
        a, b = check_date(start_text), check_date(end_text)
        if a > b:
            raise ValueError("Khoảng ngày không hợp lệ: %s - %s" % (a, b))
        return sum(1 for row in self.rows if a <= row[0] <= b)

    def listing(self):
        """Có sẵn. Toàn bộ lịch: list (ngày, mã, số chỗ còn)."""
        return [tuple(row) for row in self.rows]


class TourBook:
    """Bản mới: cùng kết quả và cùng thông báo lỗi với SlowTourBook, nhưng không duyệt từ đầu danh sách."""

    def __init__(self, rows=()):
        self.rows = []
        self.dates = []
        self.seats = {}
        self.row_by_code = {}
        self.rows = merge_sort_rows(rows)
        for row in self.rows:
            date, code, seats = row
            insort(self.dates, date)
            self.seats[code] = seats
            self.row_by_code[code] = row

    def add(self, date_text, code, seats_text):
        """Thêm tour; trả mã."""
        c = check_code(code)
        if c in self.seats:
            raise ValueError("Mã tour đã có: " + c)
        d = check_date(date_text)
        s = check_seats(seats_text)
        insort(self.rows, [d, c, s])
        insort(self.dates, d)
        self.seats[c] = s
        i = bisect_left(self.rows, [d, c, 0])
        self.row_by_code[c] = self.rows[i]
        return c

    def book(self, code, seats_text):
        """Đặt chỗ; trả số chỗ còn lại."""
        c = check_code(code)
        k = check_seats(seats_text)
        if c not in self.seats:
            raise ValueError("Không có tour: " + c)
        left = self.seats[c]
        if left < k:
            raise ValueError("Tour %s chỉ còn %d chỗ" % (c, left))
        left -= k
        self.seats[c] = left
        self.row_by_code[c][2] = left
        return left

    def next_tour(self, date_text, seats_text):
        """Tour đầu tiên từ ngày date còn ít nhất seats chỗ: nhảy thẳng tới ngày date bằng bisect rồi đi tiếp."""
        d = check_date(date_text)
        k = check_seats(seats_text)
        i = bisect_left(self.dates, d)
        while i < len(self.rows):
            row = self.rows[i]
            if row[2] >= k:
                return tuple(row)
            i += 1
        return None

    def count_between(self, start_text, end_text):
        """Số tour từ start đến end (gồm cả hai đầu): hiệu hai vị trí bisect."""
        a = check_date(start_text)
        b = check_date(end_text)
        if a > b:
            raise ValueError("Khoảng ngày không hợp lệ: %s - %s" % (a, b))
        left = bisect_left(self.dates, a)
        right = bisect_right(self.dates, b)
        return right - left

    def listing(self):
        """Toàn bộ lịch: list (ngày, mã, số chỗ còn)."""
        return [tuple(row) for row in self.rows]


def fake_rows(rng, count):
    """Có sẵn. count tour giả trong năm 2027, mỗi tour 0 đến 40 chỗ còn."""
    return [("2027-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28)), "VT%04d" % k, rng.randint(0, 40)) for k in range(count)]


def benchmark(sizes=(2500, 5000, 10000), queries=300):
    """Mỗi n một dòng (n, ms bản cũ, ms bản mới) cho cùng queries lượt (tìm tour, đếm tour, đặt 1 chỗ); hạt giống 20."""
    rng = random.Random(20)
    result = []
    for count in sizes:
        rows = fake_rows(rng, count)
        old = SlowTourBook(rows)
        new = TourBook(rows)
        def old_work():
            for _ in range(queries):
                old.next_tour("2027-01-01", "5")
                old.count_between("2027-01-01", "2027-12-31")
                code = "VT%04d" % rng.randrange(min(count, 9000))
                try:
                    old.book(code, "1")
                except ValueError:
                    pass
        def new_work():
            for _ in range(queries):
                new.next_tour("2027-01-01", "5")
                new.count_between("2027-01-01", "2027-12-31")
                code = "VT%04d" % rng.randrange(min(count, 9000))
                if new.seats.get(code, 0):
                    new.book(code, "1")
        ms_old = timeit.timeit(old_work, number=1) * 1000
        ms_new = timeit.timeit(new_work, number=1) * 1000
        result.append((count, round(ms_old, 1), round(ms_new, 1)))
    return result

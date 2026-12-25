# Phân tích và thiết kế: sổ tour Vietravel

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch | Không nhập | Từng dòng ngày, mã, số chỗ | Không có dữ liệu thì không in dòng |
| 2. Thêm tour | Ngày, mã, chỗ | `Đã thêm <mã>` | Mã trùng trước; mã, ngày, chỗ sai theo thứ tự bản cũ |
| 3. Đặt chỗ | Mã, số chỗ | `Đặt xong, tour còn k chỗ` | Không có tour; không đủ chỗ; dữ liệu sai |
| 4. Tìm tour | Ngày, số chỗ | Tour phù hợp đầu tiên | `Không có tour phù hợp` nếu không tìm thấy |
| 5. Đếm khoảng ngày | Từ, đến | `Có k tour` | Từ > đến thì báo khoảng không hợp lệ |
| 6. Đo | Không nhập | Ba dòng n=2500,5000,10000 | Không có |
| 7. Thoát | Không nhập | `Tạm biệt!` | Không |

## 2. Luồng chương trình

1. Tạo `TourBook` từ lịch mẫu đã sắp thứ tự.
2. Lặp menu; đọc từng dữ liệu và gọi hàm nghiệp vụ.
3. Bắt `ValueError` và in `Lỗi: <thông báo>`.
4. Chức năng không dừng khi nhập sai; quay lại menu.
5. Chức năng 7 thoát.

## 3. Bản cũ: số bước từng thao tác

| Thao tác | Số bước chính |
|---|---|
| `listing` | O(n) |
| `add` | Kiểm tra trùng duyệt O(n), chèn/thêm rồi sort O(n log n) |
| `book` | Kiểm tra dữ liệu O(1), duyệt tìm mã O(n) |
| `next_tour` | Duyệt từ đầu O(n) |
| `count_between` | Duyệt toàn danh sách O(n) |

## 4. Bản mới: cấu trúc lưu, giải thuật, Big-O

`rows` luôn xếp `[ngày, mã, chỗ]`; `dates` chứa ngày tương ứng để nhị phân; `seats` ánh xạ mã tour sang số chỗ; `row_by_code` ánh xạ mã tới dòng hiện tại để cập nhật đặt chỗ.

- `add`: kiểm tra mã/trùng/ngày/chỗ rồi `insort` hai danh sách và cập nhật từ điển. Thêm O(n) do dịch phần tử.
- `book`: kiểm tra rồi tra từ điển O(1), cập nhật dòng O(1).
- `next_tour`: `bisect_left(dates, date)` O(log n), sau đó đi lần lượt chỉ qua các tour ở cuối danh sách cho đến khi đủ chỗ.
- `count_between`: `bisect_left` và `bisect_right` O(log n).
- `listing`: O(n) để tạo danh sách tuple.

## 5. Vì sao cùng kết quả, cùng lỗi

Thứ tự hợp lệ giữ đúng bản cũ: `add` kiểm tra mã, trùng mã, ngày, chỗ; `book` kiểm tra mã rồi chỗ rồi tìm mã. Ngày và mã vẫn dùng cùng khóa `(ngày,mã)`, nên thứ tự cùng ngày không đổi. `next_tour` nhảy tới ngày đầu không nhỏ hơn ngày yêu cầu rồi quét về sau theo thứ tự lịch; bỏ tour hết chỗ hoặc chưa đủ chỗ nên kết quả là tour đầu tiên còn đủ chỗ. `count_between` dùng hai vị trí nhị phân, nên bao gồm cả hai đầu.

## 6. Số đo

Phiên bản Python: 3.14.5. Máy: Windows. Kết quả chạy thực tế:

| n | bản cũ (ms) | bản mới (ms) |
|---:|---:|---:|
| 2500 | 79.6 | 1.7 |
| 5000 | 142.1 | 1.3 |
| 10000 | 288.1 | 1.2 |

## 7. Nghiên cứu mở rộng: danh sách chia khối (nguồn đã đọc)

Ý tưởng SortedList: chia phần tử thành nhiều khối, tìm khối bằng danh sách đệm và tìm nhị phân trong khối. Chèn trong khối vẫn O(s), dịch khối O(n/s), nên chọn kích thước khối cân bằng. Với thao tác xen kẽ chèn, bộ nhớ O(n).

Tệp `nghien_cuu.py` tự cài danh sách chia khối đơn giản và so `insort` với 50.000 phần tử. Chạy `python nghien_cuu.py`.

Nguồn tham khảo: tài liệu sortedcontainers tại https://grantjenks.com/docs/sortedcontainers/ và Python bisect docs https://docs.python.org/3/library/bisect.html

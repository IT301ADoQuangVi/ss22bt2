# Phân tích và thiết kế: Tâm Anh Visit Lookup CLI

## 1. Input / Output của các chức năng

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / lỗi |
|---|---|---|---|
| 1. Xem lịch khám | Không có | In toàn bộ lịch, mỗi dòng có vị trí từ 0 | Lịch rỗng thì không có dòng lượt khám |
| 2. Tra bác sĩ | Mã BS + 3 chữ số, không phân biệt hoa thường | In tất cả lượt đúng vị trí và tổng số lượt, vị trí đầu đến cuối | Không có lịch: in vị trí chèn. Mã sai: `Lỗi: Mã bác sĩ phải có dạng BS và 3 chữ số`. BS101 ở đầu và BS112 ở cuối vẫn tìm đủ lượt |
| 3. Thêm lượt | Mã bác sĩ, giờ HH:MM, mã bệnh nhân | Chèn theo (bác sĩ, giờ), in vị trí được chèn | Mã BS/BN sai, giờ ngoài 07:00-17:00 hoặc sai định dạng đều in `Lỗi:` kèm thông báo tương ứng. Trùng giờ cùng bác sĩ báo `Lỗi: Bác sĩ <mã> đã có lịch lúc <giờ>` và không thêm |
| 4. Thoát | Không có | In số lượt hiện tại và lời chào tạm biệt | Luôn thoát vòng lặp |

Dữ liệu đầu vào được chuẩn hóa bằng `strip().upper()` cho mã bác sĩ và bệnh nhân. Các thao tác nghiệp vụ không đọc input và không in output; chúng trả kết quả hoặc phát sinh `ValueError`.

## 2. Luồng chương trình

1. Tạo lịch mẫu đã được xếp theo mã bác sĩ, sau đó theo giờ.
2. In menu và đọc lựa chọn.
3. Nếu chọn 1, in toàn bộ lịch.
4. Nếu chọn 2, kiểm tra mã bác sĩ, tìm vị trí đầu và vị trí sau cuối bằng hai tìm kiếm nhị phân, sau đó in lát cắt các lượt khám.
5. Nếu chọn 3, kiểm tra dữ liệu, tìm đoạn của bác sĩ, tìm vị trí theo giờ trong đoạn đó. Nếu trùng giờ thì báo lỗi, nếu không thì chèn.
6. Nếu chọn 4, in số lượt và kết thúc. Lựa chọn khác hoặc dữ liệu sai chỉ báo lỗi, không làm dừng chương trình.

## 3. Hai tìm kiếm nhị phân

Cả hai hàm dùng đoạn tìm kiếm nửa mở `[lo, hi)`, ban đầu `lo = 0`, `hi = len(visits)`. Mỗi vòng tính `mid = (lo + hi) // 2`.

- `first_position`: nếu `visits[mid][0] >= doctor` thì thu hẹp bên phải bằng `hi = mid`; ngược lại `lo = mid + 1`. Kết quả là vị trí đầu tiên có mã bác sĩ lớn hơn hoặc bằng mã cần tìm.
- `after_last`: giống hệt, chỉ đổi điều kiện thành `visits[mid][0] > doctor`. Kết quả là vị trí đầu tiên có mã lớn hơn mã cần tìm, tức ngay sau lượt cuối.

**Điểm khác nhau duy nhất trong điều kiện so sánh là `>=` và `>`.** Khi kết thúc, `lo == hi`. Cách viết này xử lý được cả lịch rỗng và trường hợp không tìm thấy.

### Chạy tay với BS104

Dữ liệu mã bác sĩ theo vị trí: 0-1 BS101; 2-4 BS104; 5 BS108; 6-7 BS112.

**first_position(BS104)**:
- Ban đầu `lo=0, hi=8`, `mid=4`, BS104 >= BS104 nên `hi=4`.
- `lo=0, hi=4`, `mid=2`, BS104 >= BS104 nên `hi=2`.
- `lo=0, hi=2`, `mid=1`, BS101 < BS104 nên `lo=2`.
- Dừng tại `lo=hi=2`, kết quả 2.

**after_last(BS104)**:
- Ban đầu `lo=0, hi=8`, `mid=4`, BS104 > BS104 sai nên `lo=5`.
- `lo=5, hi=8`, `mid=6`, BS112 > BS104 nên `hi=6`.
- `lo=5, hi=6`, `mid=5`, BS108 > BS104 nên `hi=5`.
- Dừng tại `lo=hi=5`, kết quả 5.

Vì vậy BS104 có các lượt ở vị trí 2, 3, 4; số lượt là `5 - 2 = 3`.

### Chạy tay với BS105

**first_position(BS105)**:
- `lo=0, hi=8`, `mid=4`, BS104 < BS105 nên `lo=5`.
- `lo=5, hi=8`, `mid=6`, BS112 >= BS105 nên `hi=6`.
- `lo=5, hi=6`, `mid=5`, BS108 >= BS105 nên `hi=5`.
- Kết quả 5.

**after_last(BS105)**:
- `lo=0, hi=8`, `mid=4`, BS104 > BS105 sai nên `lo=5`.
- `lo=5, hi=8`, `mid=6`, BS112 > BS105 nên `hi=6`.
- `lo=5, hi=6`, `mid=5`, BS108 > BS105 nên `hi=5`.
- Kết quả 5.

Hai vị trí bằng nhau nên BS105 chưa có lịch; vị trí chèn theo mã bác sĩ là 5.

## 4. Vì sao không tìm một lượt rồi đi hai phía?

Cách tìm một lượt bất kỳ rồi đi ngược và xuôi phải kiểm tra thêm các lượt lân cận để gom đủ nhóm. Với nhóm có k lượt, phần mở rộng tốn O(k); nếu tìm ban đầu bằng tìm kiếm tuyến tính thì tổng thời gian O(n), và nếu tìm bằng nhị phân nhưng vẫn phải quét nhóm thì O(log n + k). Việc dừng sai ranh giới hoặc bỏ qua phần tử đầu/cuối dễ làm thiếu lượt. Hai lần tìm kiếm nhị phân xác định chính xác hai biên trong O(log n), không phụ thuộc số lượt k; lấy số lượt bằng hiệu hai biên.

## 5. Thêm lượt khám và Big-O

Sau khi tìm `start` và `end` của bác sĩ, `add_visit` tìm kiếm nhị phân giờ đầu tiên lớn hơn hoặc bằng giờ mới trong đoạn `[start, end)`. Nếu giờ tại vị trí đó bằng giờ mới thì báo trùng. Nếu không, chèn tại vị trí đó để giữ thứ tự (mã bác sĩ, giờ).

- Tra cứu: hai lần tìm kiếm nhị phân, O(log n); lấy lát cắt kết quả có thêm O(k) để tạo list và in k lượt.
- Tìm vị trí chèn: O(log n) sau hai lần tìm biên.
- Chèn vào Python list: O(n) do phải dịch chuyển phần tử phía sau. Tổng thời gian thêm là O(n), bộ nhớ phụ O(1) ngoài phần tử mới.

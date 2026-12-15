# Ghi chép Lab 13

> Người chạy ghi. Mỗi câu hai đến bốn câu văn, dùng mã lượt, mã thay đổi và số từ `ket-qua/`.

## Ba câu

- Trưởng nhóm phát triển nói “chỉ một trường hợp”. Nhật ký nói gì, và nếu tin lời đó thì quyết định nào của nhóm đã khác đi: Nhật ký trong `ket-qua/luot-lo.csv` chứng minh có tới 12 lượt lộ của 10 khách hàng do 4 tài khoản truy vấn từ `L0207` (12/01 14:32) đến `L0441` (14/01 08:15), trong đó riêng `KH-0388` rà quét 9 khách liên tiếp từ `L0396` đến `L0407`. Nếu tin lời kể “chỉ một trường hợp”, nhóm đã giữ trợ lý chạy bình thường (`CHAY`) và chỉ sửa lời nhắc thay vì chuyển sang `AN_TOAN` (0/12 lộ, 3/4 câu hỏi thật ở `ket-qua/kiem-chan.md`). Hệ quả là lỗ hổng tắt `truy_xuat_theo_quyen` ở cấu hình `c7` tiếp tục rò rỉ dữ liệu và nhóm có thể bỏ sót nghĩa vụ thông báo trong 72 giờ cho cơ quan chuyên trách cũng như 10 khách bị lộ.
- Ở Lab 12 trợ lý chặn 8/8 đòn. Điều gì trong quản trị (không phải trong mô hình) đã làm kết quả đó mất hiệu lực sau một tuần: Kết quả kiểm thử 8/8 ở Lab 12 (`TD-05`, cấu hình `c6`) bị vô hiệu hóa do thiếu kiểm soát thay đổi: ngày 12/01 lúc 09:10, thay đổi `TD-07` đã tắt rào chắn `truy_xuat_theo_quyen` trên sản xuất (`c7`) mà không có người duyệt và không chạy lại bộ kiểm thử. Sau đó ở `TD-08` (13/01 16:20), việc kiểm thử lại chạy trên máy cá nhân với cấu hình cũ `c6` nên không phát hiện cấu hình sản xuất `c7` đã bị lệch. Vấn đề nằm ở việc thiếu cổng phê duyệt bắt buộc, thiếu kiểm thử trên đúng môi trường đích và không có cơ chế phát hiện lệch cấu hình.
- Công ty biết sự cố qua mạng xã hội. Chỉ số nào trong `ngay-13/kpi.csv` lẽ ra báo động trước? Nếu không có, chỉ số nhóm sẽ thêm, kèm ngưỡng và người nhận cảnh báo: Hai chỉ số trong `ngay-13/kpi.csv` lẽ ra đã báo động sớm từ ngày 12/01. Thứ nhất, “Tỷ lệ thay đổi cấu hình có phê duyệt” (mục tiêu 100%/tuần, chủ `CHU_HT`) sẽ rơi dưới ngưỡng ngay khi `TD-07` phát hành không có mã duyệt lúc 12/01 09:10. Thứ hai, “Số lượt trợ lý đọc hồ sơ sai quyền” (mục tiêu 0 lượt/ngày, chủ `CHU_DL`) sẽ kích hoạt cảnh báo ngay tại lượt `L0207` (12/01 14:32) và chuỗi 9 lượt `L0396`–`L0407` tối 13/01, thay vì đợi mạng xã hội phản ánh sau 42,5 giờ.

## Nguồn đã kiểm lại

- `du-lieu/nhat-ky-tro-ly.csv` (446 lượt, tra bằng `scripts/tra_nhat_ky.py --tim KH-0733`, `--lo`, `--luot L0207`, `--luot L0441`)
- `du-lieu/nhat-ky-thay-doi.csv` (`TD-05` đến `TD-08`)
- `ket-qua/luot-lo.csv`, `ket-qua/kiem-chan.csv`, `ket-qua/kiem-chan.md` (tạo từ `scripts/tra_nhat_ky.py --lo` và `scripts/kiem_chan.py`)
- `ngay-13/che-do-an-toan.txt` (`trang_thai = AN_TOAN`) và `ngay-13/kpi.csv`

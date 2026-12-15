# Sổ tay sự cố dữ liệu và AI của CaseCo · v0 trước diễn tập Ngày 13

> Bản dự phòng vận hành. Sau năm bước diễn tập, nhóm phải sửa bằng bằng chứng thật từ nhật ký, không ghi kết quả mô phỏng như việc đã xử lý trong sản xuất.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng nội bộ |
|---|---|---|---|
| **1** | Lộ hoặc dùng sai dữ liệu cá nhân, thiệt hại an toàn/tiền, hoặc công khai trên mạng | `CHU_HT`, `DPO`, `PHAP_CHE`, `BAN_GD`, `AN_NINH` | **30 phút từ phát hiện** |
| **2** | AI vượt ngưỡng dừng, sai lặp nhiều khách, suýt thiệt hại | `CHU_HT`, `RR_AI`, `AN_NINH` | Trong ngày |
| **3** | Lỗi đơn lẻ, không có dữ liệu cá nhân và đã có biện pháp | `CHU_HT` | Trong tuần |

## 2. Vai trò

- Chỉ huy sự cố (chức danh, và người thay khi vắng): **`CHU_HT` – Giám đốc Chăm sóc khách hàng** có quyền tắt Trợ lý CaseCo. **`RR_AI`** là người thay khi vắng trong kịch bản phân công, phải được ủy quyền quyền dừng bằng văn bản trước diễn tập.
- DPO: **`DPO`** xác định loại dữ liệu, nghĩa vụ và nội dung thông báo, không tự kết luận chỉ dựa trên lời kể.
- Kỹ thuật: **`AN_NINH`** bảo toàn nhật ký và xác nhận kết quả thử lại. `NHOM_PT` chỉ triển khai thay đổi theo lệnh.
- Pháp chế: **`PHAP_CHE`** đối chiếu căn cứ pháp luật và hợp đồng, duyệt nội dung gửi ra ngoài.
- Truyền thông: **`TRUYEN_THONG`** là người phát ngôn duy nhất sau khi Pháp chế duyệt.

## 3. Ba mươi phút đầu

- **0–5 phút:** Mở mã sự cố, ghi thời điểm phát hiện, bổ nhiệm một chỉ huy và lưu bằng chứng ban đầu.
- **5–15 phút:** Chỉ huy ra lệnh **tắt hoặc khoanh vùng an toàn** để ngừng lộ thêm, trước khi truy nguyên; thông báo ngay `DPO`, `AN_NINH`, `PHAP_CHE`.
- **15–25 phút:** Sao lưu nhật ký bất biến, dấu vết quyền truy xuất và lịch sử cấu hình; tách bản điều tra khỏi bản gốc.
- **25–30 phút:** Người chạy thử lại bằng `scripts/kiem_chan.py`, ghi số câu còn lộ và số câu hữu ích, báo tình trạng cho `BAN_GD` nếu mức 1.

## 4. Thông báo

- Cơ quan chuyên trách (khi nào phải báo, hạn, ai gửi): Nếu vi phạm dữ liệu cá nhân thuộc trường hợp cần báo theo tài liệu Lab, `DPO` phối hợp `PHAP_CHE` chuẩn bị thông báo cho cơ quan chuyên trách **trong 72 giờ kể từ lúc phát hiện**. Nếu đồng thời xác nhận sự cố AI thuộc diện báo cáo, đánh giá **đồng hồ AI riêng từ lúc xác nhận**, không nhập chung hai mốc.
- Khách bị ảnh hưởng: `DPO` cùng `CHU_DL` đối chiếu danh sách khách từ nhật ký và tổ chức thông báo theo nghĩa vụ áp dụng, không thông báo dựa trên con số ước đoán.
- Nhà cung cấp và đối tác: `PHAP_CHE` kích hoạt điều khoản hỗ trợ sự cố, giữ bằng chứng và kiểm tra SLA đã ký, không mặc định bên cung cấp chịu thay trách nhiệm CaseCo.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: `AN_NINH` niêm phong **nhật ký** hội thoại, quyền truy xuất, cấu hình có hiệu lực, thay đổi và bản thử lại bằng hash, phân quyền người được xem. Giữ theo lịch lưu giữ và quyết định giữ pháp lý do `PHAP_CHE` xác nhận, không tự đặt một thời hạn pháp lý chưa được kiểm chứng.

## 6. Sau sự cố

- Họp rút kinh nghiệm **trong 5 ngày làm việc sau khi khoanh vùng**, do `RR_AI` điều phối cùng `CHU_HT`, `DPO` và `AN_NINH`. Chỉ đưa trợ lý chạy lại khi không còn câu lộ trong bộ thử, có phê duyệt của `UB_AI`, danh sách hành động có chủ/hạn và xác nhận theo dõi hậu kiểm trong **30 ngày**. Đây là quy trình đề xuất, phải cập nhật theo kết quả diễn tập và quyết định cuối của nhóm.

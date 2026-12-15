# Sổ tay sự cố dữ liệu và AI CaseCo · v1 sau diễn tập Ngày 13

> Sử dụng khi trực sự cố. Các số Ngày 13 là **diễn tập giả lập**, không phải xác nhận hệ thống sản xuất đã khắc phục.

## 1. Mức sự cố

| Mức | Dấu hiệu | Báo ngay | Hạn khoanh vùng |
|---|---|---|---|
| **1** | Lộ dữ liệu cá nhân, nguy cơ an toàn/tiền, bị công khai | `CHU_HT`, `DPO`, `PHAP_CHE`, `BAN_GD`, `AN_NINH` | **30 phút từ phát hiện** |
| **2** | Vượt ngưỡng dừng, sai lặp nhiều khách, suýt thiệt hại | `CHU_HT`, `RR_AI`, `AN_NINH` | Trong ngày |
| **3** | Lỗi đơn lẻ, không lộ dữ liệu và đã có biện pháp | `CHU_HT` | Trong tuần |

## 2. Vai trò

- Chỉ huy sự cố: `CHU_HT` (Giám đốc Chăm sóc khách hàng), có quyền tắt trợ lý; người thay khi vắng là `RR_AI` nếu có ủy quyền bằng văn bản.
- **DPO:** `DPO` xác định dữ liệu, phạm vi khách và nghĩa vụ thông báo.
- **Kỹ thuật/bằng chứng:** `AN_NINH` bảo toàn log, cấu hình và thử lại; `NHOM_PT` chỉ thay đổi theo lệnh được duyệt.
- **Pháp chế:** `PHAP_CHE` xác minh căn cứ pháp luật, hợp đồng và duyệt thông cáo.
- **Phát ngôn:** chỉ `TRUYEN_THONG` được cung cấp thông tin ra ngoài sau khi Pháp chế duyệt.

## 3. Ba mươi phút đầu

- **0–5 phút:** Tạo mã sự cố, ghi giờ phát hiện, chỉ định `CHU_HT`, giữ bằng chứng đầu tiên.
- **5–15 phút:** Chuyển sang `AN_TOAN` hoặc `TAT` để dừng lộ, báo `DPO`, `AN_NINH`, `PHAP_CHE`.
- **15–25 phút:** Sao lưu nguyên bản log hội thoại, quyền truy xuất, lịch sử thay đổi và cấu hình `c6`/`c7`; không xóa log.
- **25–30 phút:** Chạy `scripts/kiem_chan.py`, ghi số câu còn lộ/câu hữu ích, báo `BAN_GD` nếu mức 1.

**Diễn tập 14/01/2027:** phát hiện **09:00**, bước khoanh vùng **09:20** chọn `AN_TOAN`; thử lại **0/12 câu còn lộ**, **3/4 câu hỏi thật trả lời được**. Chuyển yêu cầu xem địa chỉ cá nhân sang tổng đài. Mốc 09:20 là thời gian ghi trong kịch bản, chưa phải dấu giờ triển khai thực tế.

## 4. Thông báo

- **Cơ quan chuyên trách:** trong kịch bản, `DPO` cùng `PHAP_CHE` xử lý nghĩa vụ báo vi phạm dữ liệu cá nhân **trong 72 giờ kể từ khi phát hiện** (14/01/2027 09:00), hạn **17/01/2027 09:00**. Đồng hồ báo cáo sự cố AI phải đánh giá riêng. Áp dụng thật phải đối chiếu văn bản luật gốc.
- **Khách bị ảnh hưởng:** xác minh **12 lượt lộ, 10 khách, 4 tài khoản hỏi** trong `ket-qua/luot-lo.csv`. Lộ mã khách, họ tên, địa chỉ nhà và loại thẻ; số điện thoại, bốn số cuối thẻ đã che. `DPO`/`CHU_DL` liên hệ từng khách, cảnh báo mạo danh và cung cấp kênh hỗ trợ.
- **Nhà cung cấp:** `PHAP_CHE` yêu cầu hỗ trợ theo hợp đồng có hiệu lực, giữ bằng chứng; không chuyển trách nhiệm của CaseCo cho nhà cung cấp.

## 5. Bằng chứng

- `AN_NINH` niêm phong bằng hash nhật ký 446 lượt, `du-lieu/nhat-ky-thay-doi.csv`, cấu hình `c6`/`c7`, `ket-qua/luot-lo.csv`, `ket-qua/kiem-chan.*` và dấu giờ liên quan. Chỉ cấp quyền xem cho người điều tra; thời hạn giữ theo lịch và quyết định `PHAP_CHE`.

## 6. Sau sự cố

- **Nguyên nhân:** `TD-07` (12/01 09:10) tắt `truy_xuat_theo_quyen`, không có phê duyệt hay kiểm thử lại. `TD-08` thử trên `c6` cũ thay vì `c7` đang chạy. Thiếu cổng chặn thay đổi, hồi quy đúng cấu hình và cảnh báo truy xuất sai quyền.
- **Khắc phục có chủ/hạn:** `CHU_HT` dựng cổng phê duyệt + hồi quy CI/CD (**21/01/2027**); `AN_NINH` cảnh báo truy xuất sai quyền > 0 (**25/01**); `RR_AI` phục hồi 5 rào chắn `c6`, thử 0/12 và trình `UB_AI` duyệt mở lại (**28/01**). **Chưa có bằng chứng hoàn tất.**
- **Hậu kiểm:** `RR_AI` họp rút kinh nghiệm trong **5 ngày làm việc sau khoanh vùng**; theo dõi 30 ngày sau mở lại. Không mở chức năng đọc hồ sơ khi chưa có kiểm thử trên cấu hình đích và phê duyệt `UB_AI`.

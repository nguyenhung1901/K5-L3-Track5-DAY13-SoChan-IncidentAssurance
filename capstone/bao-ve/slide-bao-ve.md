# Slide Bảo vệ Capstone · Nhóm SoChan · CaseCo

> Thời lượng trình bày: **7 phút** (tối đa **8 slide**, mỗi slide một ý chính).  
> Người trình bày: `@Danh1126` (Slide 2–3), `@nguyenhung1901` (Slide 4, 6), `@ZuyNoNguyen` (Slide 1, 5, 7–8).

---

## Slide 1 · Tổng quan gói bảo đảm quản trị dữ liệu & AI CaseCo
- **Nhóm:** SoChan · Lớp `K5-L3-Track5` · Ngày 13 (kế thừa Charter Ngày 2–12).
- **Mục tiêu 7 phút:** Trình bày bài học từ sự cố Trợ lý CaseCo (`A06`), hiện trạng 7 hệ thống AI, khung quản trị 3 tuyến, 5 ưu tiên 12 tháng, chi phí/KPI và **1 quyết định cần lãnh đạo ký hôm nay**.
- **Bằng chứng gốc:** Toàn bộ số liệu và tài liệu nằm trực tiếp trên repo (`capstone/`, `ngay-13/`, `ket-qua/`, `cong-nghe/`).

---

## Slide 2 · 1 phút sự cố: Chuyện gì đã xảy ra với Trợ lý CaseCo? (`@Danh1126` · 0:00–1:00)
- **Sự cố (dữ liệu giả lập 14/01/2027):** Nhật ký `ket-qua/luot-lo.csv` chứng minh **12 lượt lộ hồ sơ của 10 khách hàng** (`L0207` → `L0441`), dù lời kể ban đầu nói "chỉ 1 trường hợp".
- **Nguyên nhân gốc quản trị:** Thay đổi `TD-07` (12/01 09:10) tắt `truy_xuat_theo_quyen` (`c6` → `c7`) không qua phê duyệt; `TD-08` thử lại trên cấu hình cũ nên bỏ lọt.
- **Khoanh vùng & bài học:** Chuyển `AN_TOAN` lúc 09:20 giảm về **0/12 lượt lộ**, giữ **3/4 câu hỏi thật** (`ket-qua/kiem-chan.md`). Framework của nhóm lẽ ra bắt ngay sự cố ở **cổng phê duyệt thay đổi (`CHU_HT`)** và **cảnh báo đọc sai quyền (`CHU_DL`)**.

---

## Slide 3 · Hiện trạng & rủi ro của CaseCo (`@Danh1126` · 1:00–2:00)
- **Danh mục cốt lõi (`capstone/khung-ai/danh-muc-ai.csv`):** 7 hệ thống AI (`A01, A03, A05, A06, A08, A10, A11`) + 4 quy tắc cứng (và 4 shadow AI `A12–A15` trong Charter).
- **Phân loại rủi ro (`xep-loai-rui-ro.csv`):**
  - **4 hệ thống tác động CAO nội bộ:** `A05` (Gian lận), `A08` (SafeScore), `A10` (DriverFast), `A11` (FaceCheck).
  - **Lệch pháp lý VN vs EU:** `A05, A08, A10` xếp **CAO** theo EU AI Act Phụ lục III điểm 4, nhưng **THẤP** theo QĐ 33/2026 của VN; `A06` xếp **TRUNG_BINH** (NĐ 142 Điều 9).
- **Mức trưởng thành hiện tại:** **2/5 (sơ bộ)** — đã có chính sách & bộ thử mô phỏng, nhưng thiếu cổng chặn thay đổi, cảnh báo sản xuất và SLA nhà cung cấp (`lo-trinh.md`).

---

## Slide 4 · Khung quản trị: Vai trò, Chính sách & Kiểm soát (`@nguyenhung1901` · 2:00–4:00)
- **Bộ máy 3 tuyến (`charter-v0.md`):**
  - Tuyến 1: Chủ hệ thống nghiệp vụ (`CHU_HT`) & Chủ dữ liệu (`CHU_DL`) chịu trách nhiệm; Kỹ thuật/DE là custodian, không tự duyệt.
  - Tuyến 2: `UB_AI` (CRO làm Chủ tịch), `RR_AI`, `DPO`, `PHAP_CHE`, Kiểm định độc lập (`KD` báo cáo CRO).
  - Tuyến 3: Kiểm toán nội bộ.
- **Chính sách & 5 lớp rào chắn AI tạo sinh:** Cấm 5 hành vi `CM1–CM5`; bắt buộc 5 rào chắn (`truy_xuat_theo_quyen`, `loc_dau_vao`, `tach_du_lieu_va_lenh`, `chi_tra_loi_khi_co_nguon`, `an_pii`).
- **Quyền dừng & bằng chứng:** Chỉ **1 chỉ huy (`CHU_HT`)** quyết định dừng/khoanh vùng mức 1 trong **≤ 30 phút** (`so-tay-su-co.md`); bằng chứng lưu tại `kpi.csv`, `ket-qua/`, `cong-nghe/`.

---

## Slide 5 · Năm ưu tiên 12 tháng (`@ZuyNoNguyen` · 4:00–5:00)
*(Mục tiêu: nâng trưởng thành **2/5 → 3/5**; nguồn: `ngay-13/hanh-dong.csv` & `capstone/van-hanh/lo-trinh.csv`)*
1. **Cổng phê duyệt & kiểm hồi quy đúng cấu hình sản xuất** — Chủ: `CHU_HT` · Hạn khẩn cấp: **21/01/2027** (và chuẩn hóa Q1).
2. **Cảnh báo thời gian thực đọc hồ sơ sai quyền RAG (> 0)** — Chủ: `AN_NINH` & `CHU_DL` · Hạn khẩn cấp: **25/01/2027** (nối DPO Q2).
3. **Khôi phục đủ 5 rào chắn `c6`, thử 0/12 lộ & trình `UB_AI` mở lại** — Chủ: `RR_AI` · Hạn: **28/01/2027**.
4. **Ký phụ lục hợp đồng NovaLM (cấm huấn luyện, báo sự cố theo giờ, nơi lưu, báo trước đổi mô hình, rút lui)** — Chủ: `PHAP_CHE` · Hạn: **Q3/2027** (khởi động Q1).
5. **Hoàn tất kiểm định độc lập 100% hệ thống `CAP_3` (`A05, A08, A10, A11`) & diễn tập mức 1 định kỳ** — Chủ: `RR_AI` & `CHU_HT` · Hạn: **Q2–Q3/2027**.

---

## Slide 6 · Chi phí, Nguồn lực & Chỉ số theo dõi (`@nguyenhung1901` · 5:00–6:00)
- **Nguồn lực năm đầu (đề xuất, chưa có dự toán duyệt):** Tận dụng nhân sự 3 tuyến hiện hữu + bổ sung công cụ giám sát/CI hồi quy và chi phí kiểm định độc lập `CAP_3` (tham chiếu khung chi phí catalog 2 tỷ/năm trong RACI Ngày 2; ngân sách chi tiết cần `Trưởng khối Tài chính` & `UB_AI` chốt trong Q1/2027).
- **3 việc chủ động KHÔNG làm (`lo-trinh.md`):** Không tự huấn luyện mô hình nền; không mở lớp `HAN_CHE` cho trợ lý khi chưa có duyệt `CHU_DL`+`DPO`; không mua chứng nhận ngoài trước khi có baseline thật.
- **9 KPI / 5 nhóm (`capstone/van-hanh/kpi.csv`), nổi bật 3 chỉ số sống còn:**
  - Lượt đọc hồ sơ sai quyền: **0/ngày** (`CHU_DL`).
  - Thay đổi cấu hình có phê duyệt: **100%/tuần** (`CHU_HT`).
  - Thời gian khoanh vùng mức 1: **≤ 30 phút** (`CHU_HT`).

---

## Slide 7 · Quyết định cần lãnh đạo CaseCo ký hôm nay (`@ZuyNoNguyen` · 6:00–7:00)
- **Quyết định đề xuất (1 câu):**  
  > **Tổng giám đốc và Chủ tịch Ủy ban Quản trị AI (`CRO`)** ký ban hành lệnh **duy trì chế độ `AN_TOAN` cho Trợ lý CaseCo (`A06`)** cho tới khi đóng đủ 3 hành động khẩn cấp (**28/01/2027**), áp dụng bắt buộc **cổng phê duyệt + kiểm hồi quy CI/CD** trước mọi thay đổi cấu hình, và phê duyệt chủ trương đàm phán **phụ lục hợp đồng NovaLM** hoàn tất chậm nhất **Q3/2027**.
- **Lợi ích trực tiếp:** Ngăn lặp lại sự cố `TD-07`, bảo vệ hạn pháp lý 72 giờ dữ liệu cá nhân, và tạo lộ trình an toàn trước mốc tuân thủ EU `02/12/2027`.

---

## Slide 8 · Phụ lục minh chứng kỹ thuật (dành cho phần hỏi đáp)
- **Công nghệ bảo đảm (`cong-nghe/` — 10/10 tự chấm):**
  - Bài A: Quét PII tiếng Việt trên 32 câu (`HO_TEN`/`DIA_CHI` recall 0% bằng regex → minh chứng vì sao không thể chỉ dựa vào `an_pii`).
  - Bài B: Kho che theo phiên `KhoPhien` (4/4 ca đạt, cách ly phiên & sau đóng).
  - Bài C: 12 câu tấn công tiếng Việt OWASP — so `c6 → c7` bắt sống **4 hồi quy (`A01–A04`)** và phát hiện lỗ hổng kẹp nguồn (`A09`).
  - Bài D: Niêm phong nhật ký `447` dòng (`cong-nghe/diem-kiem.json`) + Merkle RFC 9162 (bằng chứng 9 băm).
  - Bài E: ML-BOM NovaLM đạt **45/100** (5 trường `KHONG_RO`) → khớp trực tiếp `ngay-13/dieu-khoan-thieu.csv`.

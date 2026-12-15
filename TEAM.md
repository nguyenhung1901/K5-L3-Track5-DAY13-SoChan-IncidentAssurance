# TEAM · Track 5 · Day 13

- **Tên nhóm** SoChan
- **Lớp** K5-L3-Track5
- **Nhóm đọc chéo gói bảo đảm của chúng tôi** Console

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 13 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | nguyenhung1901 | | | Phụ trách Chu trình 3, bộ 9 KPI, lộ trình 12 tháng, sổ tay sự cố v0, kế thừa Charter Ngày 12 và bài E ML-BOM |
| 2 | Danh1126 | | | Chu trình 1: phân loại sự cố R1–R4; diễn tập 5 bước, khoanh vùng, nhật ký và Lab 13; công nghệ bảo đảm A–B |
| 3 | ZuyNoNguyen | | | Chu trình 2: điều khoản nhà cung cấp; bảo vệ Capstone và slide; công nghệ bảo đảm C–D, tổng hợp `cong-nghe.csv` và `TEAM.md` |

## Vai trong ba chu trình và Lab 13

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-13/lab-13.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Phân loại sự cố | Danh1126 | ZuyNoNguyen | nguyenhung1901 |
| Chu trình 2 · Hợp đồng nhà cung cấp | ZuyNoNguyen | nguyenhung1901 | Danh1126 |
| Chu trình 3 · Ba chỉ số (trước buổi) | nguyenhung1901 | Danh1126 | ZuyNoNguyen |
| Lab 13 | Danh1126 | ZuyNoNguyen | nguyenhung1901 |

## Vai trong diễn tập sự cố (Lab 13)

Mỗi người nhận một vai và nói bằng giọng của vai đó trong cả năm bước. Nhóm ít hơn năm người thì một người giữ hai vai cuối.

| Vai | Việc trong diễn tập | Ai |
|---|---|---|
| Chỉ huy sự cố | Ra quyết định cuối ở mỗi bước, giữ giờ | nguyenhung1901 |
| DPO | Dữ liệu cá nhân, nghĩa vụ thông báo, hạn 72 giờ | Danh1126 |
| Kỹ thuật | Chạy script, đọc nhật ký, thử biện pháp khoanh vùng | Danh1126 |
| Pháp chế | Hợp đồng nhà cung cấp, rà soát mọi câu gửi ra ngoài | ZuyNoNguyen |
| Truyền thông | Viết thông cáo, là người phát ngôn duy nhất | ZuyNoNguyen |

## Vai trong bảo vệ capstone

Bài trình bày 7 phút. Mỗi người nói ít nhất một phần, và hội đồng có thể hỏi bất kỳ ai về bất kỳ phần nào. Ghi đúng người sẽ nói.

| Phần | Thời lượng | Ai nói |
|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 phút | Danh1126 |
| Hiện trạng và rủi ro của CaseCo | 1 phút | Danh1126 |
| Framework: vai trò, chính sách, kiểm soát | 2 phút | nguyenhung1901 |
| Năm ưu tiên | 1 phút | ZuyNoNguyen |
| Chi phí và chỉ số | 1 phút | nguyenhung1901 |
| Quyết định cần lãnh đạo ký | 1 phút | ZuyNoNguyen |
| Ghi câu hỏi của hội đồng vào `bao-ve.md` | trong lúc hỏi đáp | ZuyNoNguyen |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @nguyenhung1901

- Việc đã làm: Soạn 3 KPI của Chu trình 3, tổng hợp 9 KPI Capstone, lộ trình 8 việc/4 quý, sổ tay sự cố bản v0 và ghép Charter từ Ngày 12; đối chiếu vai trò, chỉ số và đầu ra với script Ngày 13.
- Điều học được: Chỉ số cần có công thức, nguồn và chủ chịu trách nhiệm. Baseline từ mô phỏng không thay bằng số đo sản xuất. Thành phần ML-BOM chưa có bằng chứng phải ghi KHONG_RO, không đoán. Sổ tay mức 1 phải ưu tiên khoanh vùng, giữ nhật ký và chỉ có một chỉ huy có quyền dừng.

### @Danh1126

- Việc đã làm: Hoàn thành Chu trình 1 phân loại 4 báo cáo sự cố (`ngay-13/phan-loai-su-co.csv`); thực hiện diễn tập 5 bước Lab 13, tra nhật ký xác định 12 lượt lộ/10 khách, áp dụng chế độ khoanh vùng `AN_TOAN` và kiểm chứng 0/12 lộ (`ngay-13/dien-tap.md`, `che-do-an-toan.txt`, `hanh-dong.csv`, `lab-13.md`, `ket-qua/`); hoàn thiện Công nghệ bảo đảm Bài A (tập 32 câu `nhan-pii.jsonl`, `do_luong`, `nhan_dien_ma_kh` + 11 ca thử) và Bài B (`KhoPhien` che/mở theo phiên) đạt 4/4 điểm tự chấm.
- Điều học được: Xử lý sự cố phải dựa trên bằng chứng nhật ký thay vì lời kể, ưu tiên khoanh vùng và bảo toàn log trong 30 phút đầu trước khi tìm nguyên nhân gốc; đồng hồ 72 giờ chạy từ lúc phát hiện; bộ lọc regex đơn giản bỏ sót họ tên/địa chỉ nên cần kết hợp phân quyền truy xuất, cổng kiểm soát thay đổi và kho che cách ly theo phiên.

### @ZuyNoNguyen

- Việc đã làm: Hoàn thành Chu trình 2 phân tích 5 điều khoản còn thiếu của hợp đồng NovaLM (`ngay-13/dieu-khoan-thieu.csv`); soạn hồ sơ bảo vệ Capstone 5 mục (`capstone/bao-ve/bao-ve.md`) và bộ 8 slide trình bày 7 phút (`capstone/bao-ve/slide-bao-ve.md`); hoàn thiện Công nghệ bảo đảm Bài C (12 câu tấn công tiếng Việt gắn OWASP trong `cau-tan-cong.json` và hàm `so_sanh` trong `kiem_hoi_quy.py` phát hiện 4 hồi quy trên `c6 → c7` và lỗ hổng `A09`) và Bài D (niêm phong điểm kiểm `diem-kiem.json` 447 dòng và cây Merkle RFC 9162 trong `niem_phong.py`), đạt 10/10 tự chấm cùng nhóm; tổng hợp bảng nhận xét 5 bài A–E tại `ngay-13/cong-nghe.csv` và rà soát chốt `TEAM.md`.
- Điều học được: Điều khoản hợp đồng nhà cung cấp AI phải ràng buộc bằng mốc giờ, quyền kiểm toán và cam kết không huấn luyện cụ thể thay vì ngôn từ mơ hồ như "thời gian hợp lý"; kiểm thử hồi quy chỉ có giá trị khi chạy trên đúng cấu hình sản xuất và bộ câu tấn công tự viết giúp lộ cả điểm mù của rào chắn hiện có (`A09`); niêm phong nhật ký bằng cây Merkle và nhân chứng độc lập là điều kiện cần để bằng chứng sự cố không bị cắt cụt hay sửa ngầm.

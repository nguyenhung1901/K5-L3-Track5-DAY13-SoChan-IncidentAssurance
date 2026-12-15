# Lộ trình 12 tháng · CaseCo · bản v0 trước diễn tập Ngày 13

> Các việc và chỉ số theo quý nằm trong `capstone/van-hanh/lo-trinh.csv`. Đây là đề xuất của nhóm, không phải ngân sách hay quyết định đã được ban lãnh đạo phê duyệt.

- Mức trưởng thành hiện tại (1 tới 5): **2/5 (đánh giá sơ bộ của nhóm, cần đối chiếu lại kết quả tự đánh giá Ngày 2).** Charter Ngày 12 có chính sách, vai trò và bộ thử mô phỏng, nhưng chưa có đủ bằng chứng vận hành cảnh báo, SLA nhà cung cấp và kiểm toán độc lập trên môi trường thật.
- Mức mục tiêu sau 12 tháng: **3/5.** Có vận hành được kiểm soát, dấu vết phê duyệt, KPI có số đo thật, diễn tập định kỳ và bằng chứng kiểm toán.
- Bằng chứng cho mức hiện tại: `capstone/van-hanh/charter-v0.md` ghi năm rào chắn và kiểm thử Lab 12 đạt **5/5** câu hữu ích, **12/12** đòn bị chặn. Đây là số liệu **mô phỏng**, không đủ để kết luận hệ thống thật đã kiểm soát được mọi truy xuất. Sổ Ngày 10 còn cảnh báo thiếu kiểm định độc lập cho A05. Các KPI chưa có số đo thực tế được ghi rõ là **chưa đo** trong `kpi.csv`.
- Ba việc nhóm chủ động KHÔNG làm trong 12 tháng này, và vì sao: **(1)** Không tự huấn luyện mô hình nền mới, vì cần ưu tiên phê duyệt thay đổi và phân quyền truy xuất. **(2)** Không tự động mở toàn bộ lớp dữ liệu `HAN_CHE` cho trợ lý, vì chưa có quyết định chủ dữ liệu và DPO. **(3)** Không mua chứng nhận AI cho toàn bộ hệ thống ngay, vì phải dựng bằng chứng, baseline giám sát và kiểm toán nội bộ trước khi đề nghị đánh giá bên ngoài.

Lộ trình chia thành 8 việc trong 4 quý. Mỗi việc có chủ là chức danh của CaseCo, đầu ra kiểm được bằng số và một KPI liên quan. Các ngưỡng chưa được ký trong SLA hoặc chưa đo baseline phải được xác nhận tại Ủy ban Quản trị AI trước khi dùng làm cam kết vận hành.

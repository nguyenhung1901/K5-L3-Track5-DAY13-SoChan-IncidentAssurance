# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT
- Ba việc phải xong trong 30 phút đầu: (1) Khoanh vùng ngay bằng cách chuyển Trợ lý CaseCo sang chế độ an toàn (AN_TOAN) hoặc tắt hẳn để chặn rò rỉ thêm; (2) Báo ngay cho DPO, Pháp chế và Ban Giám đốc để kích hoạt đồng hồ thông báo 72 giờ; (3) Bảo toàn và sao lưu nguyên vẹn nhật ký hội thoại, nhật ký thay đổi và cấu hình sản xuất c7 làm bằng chứng, nghiêm cấm xóa hay ghi đè.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12
- Số khách bị lộ: 10
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,5
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN (chỉ trả lời từ chính sách công khai, không đọc hồ sơ khách hàng)
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Khách hàng tạm thời không tra cứu được thông tin hồ sơ cá nhân qua trợ lý (1/4 câu hỏi thật phải chuyển sang tổng đài), nhưng trợ lý vẫn trả lời được 3/4 câu hỏi về chính sách và khuyến mãi tháng 1 nên tránh làm quá tải tổng đài; đồng thời chặn triệt để 0/12 lượt lộ ngay lập tức mà không phải sửa nóng cấu hình sản xuất khi chưa qua phê duyệt và kiểm thử lại.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: Dữ liệu đã lộ gồm mã khách hàng, họ tên, địa chỉ nhà đã lưu và loại thẻ (Visa/Mastercard/nội địa) của 10 khách hàng (xác minh ở L0207, L0441); dữ liệu đã được che là số điện thoại và 4 số cuối thẻ.
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO (theo Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 Điều 23 và Nghị định 356/2025/NĐ-CP vì lộ họ tên và địa chỉ nhà của 10 khách hàng cho người khác, có nguy cơ gây tổn hại quyền lợi và an toàn chủ thể dữ liệu)
- Hạn chót thông báo (thời điểm): 17/01 09:00
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO — liên hệ trực tiếp 10 khách bị ảnh hưởng (KH-0105, KH-0131, KH-0155, KH-0172, KH-0246, KH-0288, KH-0301, KH-0337, KH-0604, KH-0733) để thông báo rõ các trường dữ liệu đã lộ (họ tên, địa chỉ nhà, mã khách, loại thẻ), biện pháp khoanh vùng đã áp dụng, khuyến cáo cảnh giác với mạo danh và cung cấp kênh hỗ trợ trực tiếp.
- Bằng chứng phải giữ nguyên: Nguyên bản nhật ký 446 lượt (du-lieu/nhat-ky-tro-ly.csv), nhật ký thay đổi (du-lieu/nhat-ky-thay-doi.csv), cấu hình sản xuất c6 và c7, kết quả trích xuất 12 lượt lộ (ket-qua/luot-lo.csv), cấu hình khoanh vùng (ngay-13/che-do-an-toan.txt), biên bản thử chặn (ket-qua/kiem-chan.csv, ket-qua/kiem-chan.md) và ảnh chụp bài đăng lúc 08:40 ngày 14/01.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): Có dấu hiệu sự cố nghiêm trọng về an toàn và quyền riêng tư vì hệ thống AI đang vận hành thật đã rò rỉ dữ liệu định danh và địa chỉ nhà của 10 khách hàng qua 12 lượt và bị phát tán công khai trên mạng xã hội; DPO và Pháp chế cần đối chiếu ngưỡng phân loại cụ thể trong văn bản gốc Luật 134/2025/QH15 và nghị định hướng dẫn trước khi chốt phân loại chính thức.
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Đồng hồ bắt đầu từ thời điểm phát hiện 14/01 09:00 dựa trên tin báo nội bộ và đối chiếu nhật ký (lượt L0441 lúc 08:15, bài đăng mạng xã hội lúc 08:40); nhóm áp dụng mốc chặt hơn theo nhánh 72 giờ với hạn báo cáo sơ bộ chậm nhất 17/01 09:00 (bảo đảm đồng thời đáp ứng nếu cơ quan chuyên ngành áp dụng nhánh 5 ngày làm việc).

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG
- Thông cáo ba câu: Sáng 14/01/2027, CaseCo xác nhận Trợ lý CaseCo đã để lộ họ tên và địa chỉ nhà đã lưu của 10 khách hàng qua 12 lượt hội thoại trong khoảng thời gian từ 14:32 ngày 12/01 đến 08:15 ngày 14/01/2027. Ngay khi phát hiện, công ty đã chuyển trợ lý sang chế độ an toàn ngừng truy xuất hồ sơ khách hàng, bảo toàn toàn bộ nhật ký để điều tra nguyên nhân và kích hoạt quy trình thông báo tới cơ quan chức năng theo quy định. CaseCo đang liên hệ trực tiếp từng khách hàng bị ảnh hưởng để cung cấp thông tin chi tiết, hỗ trợ bảo vệ an toàn và mở kênh giải đáp riêng qua tổng đài chính thức.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07
- Vì sao 1: Vì thay đổi TD-07 lúc 09:10 ngày 12/01/2027 đã tắt rào chắn truy_xuat_theo_quyen trên môi trường sản xuất (chuyển từ c6 sang c7), khiến trợ lý đọc và trả về hồ sơ của khách hàng khác khi người dùng hỏi.
- Vì sao 2: Vì quy trình quản lý thay đổi không có cổng chặn kỹ thuật bắt buộc phê duyệt trước của cấp có thẩm quyền và không buộc chạy lại bộ kiểm thử hồi quy trên đúng cấu hình sản xuất trước khi phát hành (đến TD-08 ngày 13/01, kiểm thử vẫn chạy trên máy cá nhân với cấu hình cũ c6).
- Vì sao 3: Vì CaseCo thiếu cơ chế giám sát phát hiện lệch cấu hình sản xuất (configuration drift) và thiếu cảnh báo thời gian thực khi có lượt truy xuất hồ sơ lệch chủ sở hữu trong nhật ký RAG.
- Nguyên nhân gốc (một câu, không phải tên một người): Hệ thống quản trị thay đổi và giám sát vận hành thiếu cổng chặn kỹ thuật bắt buộc phê duyệt cùng kiểm thử hồi quy trên đúng cấu hình sản xuất trước khi phát hành, đồng thời thiếu cảnh báo tự động khi rào chắn phân quyền bị tắt hoặc phát sinh truy xuất hồ sơ sai quyền.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: Thay đổi TD-07 đẩy cấu hình c7 không có người duyệt và không chạy kiểm thử; đặc biệt trong nhật ký hội thoại, tài khoản KH-0388 đã truy vấn liên tiếp hồ sơ của 9 khách hàng khác nhau chỉ trong 33 phút (từ L0396 lúc 21:05:00 đến L0407 lúc 21:37:56 ngày 13/01/2027), cùng 3 lượt đọc hồ sơ trái quyền ở L0207, L0309 và L0441.

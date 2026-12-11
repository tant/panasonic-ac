# Cổng kết nối trên CS-VU9SKH-8, CS-VU12SKH-8, CS-VU18SKH-8

Cập nhật ngày 10/12/2026.

## Kết luận hiện tại

Chưa xác định được dòng này có cổng CN-CNT hay không. Cần sơ đồ điện trong manual gốc hoặc kiểm tra trực tiếp bo mạch.

## Thông tin đã có

| Nội dung | Nguồn | Mức độ tin cậy |
|---|---|---|
| Manual gốc của SKH-8 có số `PAPAMY1602024CE` | Hai phụ lục service manual của Panasonic | Đã đọc trực tiếp |
| CS-VU9SKH-8 không có cổng CN-CNT; tổng đài Panasonic trả lời máy không hỗ trợ Wi-Fi | [Bài của một người dùng, 30/08/2021](https://anhhangxomonline.net/panasonic-cz-tacg1-cai-dat-wifi-cho-may-lanh-panasonic-sky-aero-series/) | Một nguồn, chỉ nói về VU9 |
| CS-VZ9SKE (model khác) có cổng CN-CNT trong service manual | [ManualsLib](https://www.manualslib.com/manual/1175421/Panasonic-Cs-Vz9ske.html) | Mới thấy qua kết quả tìm kiếm, chưa mở được tài liệu |
| Một số đại lý ghi CZ-TACG1 dùng được cho Sky Series CS-VUxxx | [lapdatmaylanh.com](https://lapdatmaylanh.com/bo-dieu-khien-wifi-panasonic-cz-tacg1-cho-dieu-hoa-dong-aero-va-sky-series) | Thông tin bán hàng, không phân biệt đời máy |

## Tài liệu đã đối chiếu

- `PAPAMY1604009SE`: phụ lục service manual.
- `PAPAMY1603004SE`: đính chính thông số kỹ thuật.

Cả hai phải dùng kèm manual gốc, phần chữ không có ký hiệu cổng `CN-…`. Tệp thuộc bản quyền của Panasonic nên không đưa vào repo.

## Việc tiếp theo

1. Ngắt nguồn điện, mở dàn lạnh, chụp toàn bộ bo mạch. Tìm ký hiệu `CN-CNT` và `CN-WLAN`, kể cả vị trí chưa hàn đầu cắm.
2. Hoặc tìm manual gốc `PAPAMY1602024CE` qua đại lý, trung tâm bảo hành Panasonic.

## Manual gốc PAPAMY1602024CE

Chưa có file trong thư mục. Bản đầy đủ phải tải thủ công.

- [Scribd, đúng model SKH-8, 135 trang](https://www.scribd.com/document/1069302251/Panasonic-Cs-Vu9skh-8-Cs-Vu12skh-8-Cs-Vu18skh-8-Cu-Vu9skh-8-Cu-Vu12skh-8-Cu-Vu18skh-8): xem trước được phần đầu, tải về cần tài khoản.
- [Elektrotanya, model cùng họ SKQ](https://elektrotanya.com/panasonic_cs-vu9skq_cs-vu12skq_cs-vu18skq_cu-vu9skq_cu-vu12skq_cu-vu18skq.pdf/download.html): tải miễn phí bằng trình duyệt. Chỉ dùng để tham khảo, không thay được manual SKH-8.

Các trang cần xem, theo số trang ghi trong mục lục:

| Trang | Nội dung |
|---|---|
| 20 | Sơ đồ đấu dây dàn lạnh (Wiring Connection Diagram) |
| 23 | Sơ đồ mạch điện dàn lạnh (Electronic Circuit Diagram) |
| 26 | Bo mạch in dàn lạnh (Printed Circuit Board) |

## Đời UKH (VU9UKH-8, VU12UKH-8)

Nhiều khả năng có cổng CN-CNT. Đây là suy luận, chưa thấy tài liệu nêu trực tiếp tên cổng.

- [Điện máy XANH, CU/CS-VU9UKH-8](https://www.dienmayxanh.com/may-lanh/panasonic-cu-cs-vu9ukh-8): lắp thêm được bộ Wi-Fi mua rời để dùng Comfort Cloud, liên hệ Panasonic để lắp.
- [SGT, VU12UKH-8](https://sgt.com.vn/products/dieu-hoa-panasonic-sky-series-vu12ukh8): nội dung tương tự, kèm tổng đài Panasonic 18001593.

Bộ Wi-Fi mua rời cho máy dân dụng là CZ-TACG1, cắm vào cổng CN-CNT.

## Ảnh bo mạch CS-VU9SKH-8

Nguồn ảnh: [bài tháo máy ngày 30/08/2021](https://anhhangxomonline.net/panasonic-cz-tacg1-cai-dat-wifi-cho-may-lanh-panasonic-sky-aero-series/) trên Anh Hàng Xóm Online. Ảnh thuộc tác giả bài viết nên không đưa vào repo.

Ký hiệu đọc được trong ảnh số 2: `CN-STM5`, `CN-CLN…`, `CN-TH1`, `CN-NAN…`, `CN-FM`. Không thấy `CN-CNT`, nhưng ảnh không bao quát hết bo mạch.

## Tra theo module CZ-TACG1

- Danh sách tương thích châu Âu ([nguồn: đại lý Saturn Sales](https://www.saturnsales.co.uk/images/products/editor/cz-tacg1%20compatibility.pdf)): không có model `CS-VU`. Cuối bảng ghi: model cũ có CN-CNT chưa được nhà máy xác nhận nhưng có thể dùng được.
- Hướng dẫn sử dụng ([nguồn: Circlair](https://www.circlair.nl/wp-content/uploads/2021/01/operating-instructions-195.pdf)): yêu cầu cắm vào CN-CNT, không thấy danh sách model.
- Chưa tìm được danh sách chính thức cho thị trường Việt Nam.

## Đối chiếu mã nước ngoài (10/12/2026)

Hậu tố theo thị trường: `KH-8` Việt Nam, `KT` Thái Lan, `KQ` Philippines và Mỹ Latinh. Chữ cái đứng trước thể hiện đời máy (đối chiếu từ các mã quan sát được, chưa có văn bản của hãng).

| Mã Việt Nam | Mã tương ứng | Thông tin về CZ-TACG1 |
|---|---|---|
| CS-VU..UKH-8 | CS-VU..UKT (Thái Lan) | Đại lý Thái Lan ghi tương thích |
| CS-VU..SKH-8 | CS-VU..SKT, CS-VU..SKQ | Không thấy trong danh sách của đại lý |

Nguồn danh sách (trang đại lý, không phải tài liệu của hãng; lấy qua trích đoạn tìm kiếm, trang gốc chặn truy cập tự động):
https://www.teddyaircond.com/th/products/152791-panasonic-wall-type-fixed-speed-cs-pn9skt/cu-pn9skt

Tài liệu sửa đổi PAPAMY1603004SE xếp SKH, SKT, SKQ cùng dùng tài liệu gốc PAPAMY1602024CE.

Tài liệu gốc đúng mã SKH-8 (135 trang, cần nhập captcha, chưa kiểm tra nội dung), xem trang 20 để biết tên cổng:
https://elektrotanya.com/panasonic_cs-vu9skh-8_cs-vu12skh-8_cs-vu18skh-8_cu-vu9skh-8_cu-vu12skh-8_cu-vu18skh-8.pdf/download.html

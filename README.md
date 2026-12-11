# panasonic-ac

Điều khiển máy lạnh Panasonic qua Wi-Fi bằng XIAO ESP32-S3: bo mạch, firmware ESPHome và vỏ hộp in 3D. Hoạt động trong mạng nội bộ, không phụ thuộc máy chủ của hãng.

**Tình trạng:** chưa chế tạo, chưa biên dịch và chưa thử trên máy thật. Cấu hình firmware đã qua bước kiểm tra của ESPHome.

| Bo mạch | Vỏ hộp |
|---|---|
| ![Bo mạch đã lắp linh kiện](docs/images/board/full-3d.png) | ![Vỏ hộp](docs/images/board/case-exploded.png) |

## Cấu trúc

| Thư mục | Nội dung |
|---|---|
| [`hardware/`](hardware/README.md) | Bo mạch KiCad, linh kiện, tệp gia công (`fab/`) |
| [`enclosure/`](enclosure/README.md) | Vỏ hộp in 3D |
| `firmware/` | Cấu hình ESPHome và thành phần `panasonic_ac` |
| `docs/` | [Ghi chú khảo sát](docs/ghi-chu-cong-ket-noi-VU-SKH-8.md) dòng CU/CS-VU SKH-8, giao thức (`protocol/`), hình ảnh |

## Bắt đầu

1. Đặt gia công và lắp bo theo [`hardware/README.md`](hardware/README.md).
2. Nạp firmware cho XIAO qua USB:

   ```
   git clone https://github.com/tant/panasonic-ac
   cd panasonic-ac/firmware
   cp secrets.yaml.example secrets.yaml   # rồi điền mật khẩu và khóa
   esphome run ac.yaml
   ```

   Chọn `ac_type` trong `ac.yaml`: `cnt` cho cổng `CN-CNT`, `wlan` cho cổng `CN-WLAN`.
3. Ở lần bật đầu, kết nối điện thoại vào mạng `panasonic-ac-xxxxxx` và nhập Wi-Fi của nhà.
4. Điều khiển qua Home Assistant hoặc trang web `http://panasonic-ac-xxxxxx.local`.

**An toàn:** ngắt điện máy lạnh trước khi tháo mặt nạ. Đo điện áp trên cổng trước khi cắm bo.

## Nguồn gốc mã

`firmware/components/` và `docs/protocol/` xuất phát từ [DomiStyle/esphome-panasonic-ac](https://github.com/DomiStyle/esphome-panasonic-ac) (commit `c56eb4f`), được duy trì riêng trong repo này. Giấy phép MIT: [`firmware/components/LICENSE`](firmware/components/LICENSE).

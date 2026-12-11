# PANA-XIAO v1

Bo mạch nối XIAO ESP32-S3 với cổng `CN-CNT` của máy lạnh Panasonic. Kích thước 33,4 × 20,4 mm, 2 lớp.

**Tình trạng:** đã qua kiểm tra quy tắc thiết kế (DRC) của KiCad 10, chưa chế tạo và chưa đo thử.

## Bố trí

- Mặt trên: XIAO (hàn áp sát qua chân bán nguyệt, cổng USB hướng ra cạnh ngoài) và giắc `J1`.
- Mặt dưới: toàn bộ linh kiện dán.

## Linh kiện

| Ký hiệu | Linh kiện | Vỏ | Số lượng |
|---|---|---|---|
| U1 | Seeed XIAO ESP32-S3 | hàn tay | 1 |
| J1 | JST PA `S05B-PASK-2` (5 chân, bước 2,0 mm, nằm ngang), LCSC C489718 | xuyên lỗ | 1 |
| Q1, Q2 | MOSFET BSS138 | SOT-23 | 2 |
| R1–R4 | Điện trở 10 kΩ | 0603 | 4 |
| D1 | Diode Schottky 1N5819W | SOD-123 | 1 |
| C1 | Tụ hóa 100 µF / 16 V | 6,3 × 5,4 mm | 1 |
| SW1 | Nút nhấn Omron `B3U-1000P` (nối `D10` / GPIO9 với GND) | 3 × 2,5 mm | 1 |

## Dây nối tới máy lạnh

Hai đầu dây cùng dùng vỏ JST `PAP-05V-S`, nối thẳng theo thứ tự chân (1–1 đến 5–5). Có thể đặt làm sẵn; khi đặt cần ghi rõ "nối thẳng" và đo lại thứ tự trước khi dùng, vì nhiều dây làm sẵn đảo chiều.

Chân linh kiện của J1 lấy từ thư viện của LCSC, chưa đối chiếu với bản vẽ của JST (`lib.pretty/`).

| Chân | `CN-CNT` | Trên bo |
|---|---|---|
| 1 | 5V | nguồn vào, qua D1 |
| 2 | TX (máy lạnh phát) | `D5` / GPIO6 |
| 3 | RX (máy lạnh nhận) | `D4` / GPIO5 |
| 4 | **12V** | không nối |
| 5 | GND | GND |

Sơ đồ chân `CN-CNT` lấy từ tài liệu của các dự án mã nguồn mở, không phải tài liệu của Panasonic. **Cần đo bằng đồng hồ trên máy thật trước khi cắm.** Nếu không đo được khoảng 5V ở chân 1 và khoảng 12V ở chân 4 so với chân 5, không cắm bo.

Máy dùng cổng `CN-WLAN` cần dây nối khác (5V, TX, RX, GND), bo không thay đổi.

## Nút reset

`SW1` ở mặt dưới. Khi thiết bị đang chạy, giữ nút ít nhất 5 giây rồi thả: cấu hình đã lưu (gồm Wi-Fi) bị xóa, thiết bị khởi động lại và phát mạng riêng. Cần dùng firmware `../firmware/ac.yaml`.

## Vỏ hộp in 3D

Hộp hai mảnh, kích thước ngoài 39,2 × 25,0 × 17,5 mm (chốt nhấn nhô thêm 1 mm). Tệp trong `case/`: `base.stl` (đế), `lid.stl` (nắp), `plunger.stl` (chốt nhấn), đã xoay sẵn theo hướng in; `case.step` để chỉnh trong phần mềm CAD.

- In FDM, đầu phun 0,4 mm, lớp 0,2 mm, 3 đường viền, không cần chống đỡ.
- Vật liệu: nhựa chịu nhiệt có phụ gia chống cháy (ABS hoặc PC-ABS đạt UL94 V-0). Không dùng PLA trong dàn lạnh.
- Chốt nhấn: thả vào ống dẫn trong đế **trước khi đặt bo**, đầu nhỏ ló ra ngoài đáy. Giữ ít nhất 5 giây rồi thả để reset. In đứng, nên thêm viền bám bàn (brim).
- Khe bên hông gần giắc `J1` để luồn dây ăng-ten.
- Cố định bằng **mặt nắp** (phẳng) với băng dính hai mặt chịu nhiệt hoặc dán nhám, để chốt nhấn quay ra ngoài và không bị đè.

Dựng lại: `python case.py` (cần gói `build123d`). Cần tệp `asm.step` (mô hình bo đã lắp linh kiện, không đưa vào repo vì chứa mô hình của hãng linh kiện): chạy `render.py` với mô hình STEP của XIAO (Seeed) và JST PA (thư viện LCSC), rồi `kicad-cli pcb export step --subst-models -o case/asm.step <thư mục ra>/full.kicad_pcb`.

## Đặt gia công

- Tệp mạch in: `fab/gerbers.zip`. Thông số: 2 lớp, dày 1,6 mm, đồng 1 oz.
- Hàn linh kiện dán: chọn lắp **một mặt, mặt dưới (bottom)**, dùng `fab/bom.csv` và `fab/positions.csv`.
- Trên trang xem trước của nhà máy, kiểm tra mã linh kiện SW1 và hướng của D1, C1, Q1 và Q2. Quy ước góc xoay giữa KiCad và nhà máy có thể lệch nhau.
- Trước khi đặt, in `fab/print-1to1.pdf` ở tỷ lệ 100% và đặt XIAO, giắc J1 (kể cả hai chốt nhựa) lên bản in để đối chiếu.

## Lắp ráp

1. Hàn XIAO vào mặt trên. Dán một lớp băng Kapton giữa XIAO và bo để cách điện với các điểm hàn dưới đáy XIAO.
2. Hàn giắc J1.
3. Gắn ăng-ten rời cho XIAO.
4. Nạp firmware qua USB. Diode D1 ngăn nguồn USB cấp ngược vào máy lạnh.
5. Bọc co nhiệt trước khi đặt vào dàn lạnh.

## Cấu hình ESPHome

```yaml
esp32:
  board: seeed_xiao_esp32s3

logger:
  hardware_uart: USB_SERIAL_JTAG

uart:
  tx_pin: GPIO5
  rx_pin: GPIO6
  baud_rate: 9600
  parity: EVEN
```

Các mục còn lại theo `ac.yaml.example` của dự án, chọn `type: cnt`.

## Dựng lại tệp mạch

`generate.py` tạo `pana-xiao.kicad_pcb` và tự kiểm tra bảng nối dây. Chạy bằng Python đi kèm KiCad:

```
python3 generate.py <thư mục footprint của KiCad> <thư mục "Seeed Studio XIAO Series Library">
```

Thư viện XIAO: <https://github.com/Seeed-Studio/OPL_Kicad_Library>

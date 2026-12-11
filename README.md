# panasonic-ac

Điều khiển máy lạnh Panasonic qua Wi-Fi bằng XIAO ESP32-S3: bo mạch, firmware ESPHome và vỏ hộp in 3D.

**Tình trạng:** chưa chế tạo, chưa biên dịch và chưa thử trên máy thật. Cấu hình firmware đã qua bước kiểm tra của ESPHome.

| Thư mục | Nội dung |
|---|---|
| `board/` | Bo mạch KiCad, tệp gia công (`fab/`), vỏ hộp (`case/`), hình dựng (`render/`) |
| `firmware/` | Cấu hình ESPHome |
| `docs/` | Ghi chú khảo sát dòng máy CU/CS-VU SKH-8 |
| `esphome-panasonic-ac/` | Submodule [DomiStyle/esphome-panasonic-ac](https://github.com/DomiStyle/esphome-panasonic-ac) |

## Bắt đầu

```
git clone --recurse-submodules https://github.com/tant/panasonic-ac
cd panasonic-ac/firmware
cp secrets.yaml.example secrets.yaml   # rồi điền mật khẩu và khóa
esphome run ac.yaml
```

Chọn `ac_type` trong `ac.yaml`: `cnt` cho cổng `CN-CNT`, `wlan` cho cổng `CN-WLAN`.

**An toàn:** ngắt điện máy lạnh trước khi tháo mặt nạ. Đo điện áp trên cổng trước khi cắm bo, theo `board/README.md`.

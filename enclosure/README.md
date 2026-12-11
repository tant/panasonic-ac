# Vỏ hộp in 3D

![Các phần của hộp](../docs/images/board/case-exploded.png)

Hộp hai mảnh, kích thước ngoài 39,2 × 25,0 × 17,5 mm (chốt nhấn nhô thêm 1 mm). Tệp: `base.stl` (đế), `lid.stl` (nắp), `plunger.stl` (chốt nhấn), đã xoay sẵn theo hướng in; `case.step` để chỉnh trong phần mềm CAD.

- In FDM, đầu phun 0,4 mm, lớp 0,2 mm, 3 đường viền, không cần chống đỡ.
- Vật liệu: nhựa chịu nhiệt có phụ gia chống cháy (ABS hoặc PC-ABS đạt UL94 V-0). Không dùng PLA trong dàn lạnh.
- Chốt nhấn: thả vào ống dẫn trong đế **trước khi đặt bo**, đầu nhỏ ló ra ngoài đáy. Giữ ít nhất 5 giây rồi thả để reset. In đứng, nên thêm viền bám bàn (brim).
- Khe bên hông gần giắc `J1` để luồn dây ăng-ten.
- Cố định bằng **mặt nắp** (phẳng) với băng dính hai mặt chịu nhiệt hoặc dán nhám, để chốt nhấn quay ra ngoài và không bị đè.

Dựng lại: `python case.py` (cần gói `build123d`). Cần tệp `asm.step` (mô hình bo đã lắp linh kiện, không đưa vào repo vì chứa mô hình của hãng linh kiện): chạy `../hardware/render.py` với mô hình STEP của XIAO (Seeed) và JST PA (thư viện LCSC), rồi `kicad-cli pcb export step --subst-models -o asm.step <thư mục ra>/full.kicad_pcb`.

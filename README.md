# Tâm Linh AI — MVP

Ứng dụng Streamlit cho phép nhập thông tin cá nhân và ngày muốn xem để tính:
- Thần số học Pythagoras cơ bản: đường đời, năm/tháng/ngày cá nhân.
- Can Chi năm sinh, ngũ hành nạp âm (bộ bảng 60 năm đơn giản).
- Can Chi ngày theo mốc công thức trong mã.
- Điểm ngày tham khảo.
- Màu nên ưu tiên / hạn chế.
- Số tham khảo.
- Khung giờ tham khảo.
- Nên / không nên theo mục đích.

## Chạy trên Windows
```powershell
cd tamlinh_ai
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Trình duyệt sẽ mở ứng dụng.

## Quan trọng
Đây là **MVP bộ quy tắc**, không phải hệ thống phong thủy chuẩn duy nhất. Cần thay thế/chuẩn hóa rule theo trường phái bạn chọn trước khi dùng cho sản phẩm thương mại.

## Bước tiếp theo để thành AI thật
1. Thêm database lịch âm / Can Chi / hoàng đạo / giờ.
2. Tách Rule Engine thành JSON/YAML để chỉnh luật mà không sửa code.
3. Thêm AI LLM để hiểu ngôn ngữ tự nhiên và diễn giải.
4. Thêm lịch nhiều ngày để tìm ngày phù hợp nhất theo mục tiêu.
5. Thêm tài khoản, lưu hồ sơ, xuất PDF.

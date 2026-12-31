# Quy ước cho các app của Ada Chinese U30+

- Địa chỉ thương hiệu: https://u30-chinese-app.pages.dev/. App mới mặc định là một thư mục con có link `u30-chinese-app.pages.dev/<ten-app>/` (tên không dấu, nối bằng gạch ngang). Không gửi học viên link claude.ai nếu đã có link này.
- Mỗi app là một thư mục riêng có `index.html`, dùng đường dẫn tương đối để chạy được ở mọi địa chỉ.
- Mỗi app có thanh trên cùng với `ada-logo.png`, tên Ada Chinese U30+ và nút về web Ada, cùng phần cuối trang có nút sao chép lời mời. Làm theo mẫu trong `hsk4/index.html`.
- Link về web Ada gắn `utm_source=<ten_app>&utm_medium=share`.
- Màu: #101A30, #E51F3A, #FF7817, #FFE45E. Giao diện tiếng Việt.
- Khi thêm app: cập nhật `index.html` ở thư mục gốc và README.
- Web Ada được quản lý ở dự án khác. Khi đưa app vào đó, chỉ thêm thư mục mới và triển khai lại toàn bộ web. Không triển khai riêng thư mục app lên dự án đó, vì sẽ thay mất web Ada.

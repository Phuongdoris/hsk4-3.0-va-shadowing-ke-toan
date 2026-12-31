# HSK4 3.0 và shadowing kế toán

Hai trang web tĩnh học tiếng Trung cho người đi làm, trình độ HSK3 lên HSK4.

- `shadowing/`: hội thoại nghề kế toán, 28 câu, có audio nghe, shadowing và đóng vai.
- `hsk4/`: đề thi thử HSK4 theo cấu trúc 3.0, 70 câu, có audio, chấm điểm và lời giải tiếng Việt. Đề tự soạn, không phải đề chính thức.

Mở `shadowing/index.html` hoặc `hsk4/index.html` bằng trình duyệt, hoặc đưa cả thư mục lên một dịch vụ web tĩnh như Cloudflare Pages. Nút Thu âm cần địa chỉ https.

## Logo và liên kết Ada

Logo là `ada-logo.png` trong từng thư mục. Địa chỉ web Ada nằm trong `index.html` của mỗi trang, tìm `u30-chinese-app.pages.dev` để đổi. Liên kết có gắn `utm_source=de_thi_hsk4` hoặc `utm_source=shadowing_ke_toan` để biết học viên đến từ trang nào.

## Sửa nội dung

Nội dung nằm trong `tools/lesson.py` (hội thoại) và `tools/exam.py` (đề thi). Sau khi sửa, tạo lại audio và `data.js`:

```
pip install edge-tts numpy
cd tools
python3 tao_shadowing.py
python3 tao_hsk4.py
```

Máy cần có `ffmpeg` và mạng. Giọng đọc là giọng AI của Microsoft Edge. Thời lượng audio ghi trong `shadowing/index.html` và tranh trong `hsk4/pics.js` phải sửa tay.

## Xuất file HTML đơn

`python3 tools/tao_html_don.py THU_MUC_XUAT` gộp mỗi trang thành một file HTML có sẵn audio bên trong để gửi trực tiếp.

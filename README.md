# Web App Quản lý điểm sinh viên

## Cài đặt và chạy ở máy tính
1. Cài Python 3.10 trở lên.
2. Mở Terminal/CMD tại thư mục dự án.
3. Cài thư viện:
   ```bash
   pip install -r requirements.txt
   ```
4. Chạy ứng dụng:
   ```bash
   streamlit run app.py
   ```

## Đưa lên Streamlit Community Cloud
1. Tạo repository trên GitHub và tải `app.py`, `requirements.txt` lên.
2. Truy cập https://share.streamlit.io/ và đăng nhập bằng GitHub.
3. Chọn **Create app**, chọn repository, branch (thường là `main`) và file chính `app.py`.
4. Nhấn **Deploy**. Sau khi deploy, sao chép link ứng dụng để nộp bài.

## Lưu ý
Điểm số trong ứng dụng là dữ liệu minh họa để đáp ứng yêu cầu 10 sinh viên. Có thể chỉnh sửa danh sách `data` trong `app.py` theo dữ liệu lớp thực tế.

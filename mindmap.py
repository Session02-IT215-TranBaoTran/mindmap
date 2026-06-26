# MINDMAP: FASTAPI BASIC SETUP & ENDPOINTS
# 1. Tổng quan kiến trúc Web & FastAPI
# Mô hình Client - Server

# Client (Frontend): Gửi HTTP Request (Browser, Postman, Mobile App).

# Server (Backend): Tiếp nhận, xử lý logic, tương tác Database và trả về HTTP Response.

# FastAPI là gì?

# Một Python Web Framework hiện đại, hiệu năng cao (sánh ngang NodeJS và Go).

# Dựa trên nền tảng Starlette (xử lý routing/web) và Pydantic (validate dữ liệu).

# Tính năng nổi bật: Hỗ trợ Asynchronous (Async/Await), tự động sinh tài liệu API (Swagger UI).

# 2. Thiết lập môi trường (Virtual Environment)
# Khái niệm Môi trường ảo (venv)

# Cô lập các thư viện (dependencies) của từng dự án riêng biệt.

# Tránh xung đột phiên bản giữa các dự án trên cùng một máy tính.

# Các lệnh cơ bản (Terminal/Command Prompt)

# Khởi tạo: python -m venv venv

# Kích hoạt (Windows): .\venv\Scripts\activate

# Kích hoạt (macOS/Linux): source venv/bin/activate

# Cài đặt thư viện: pip install fastapi uvicorn

# 3. Khởi tạo ứng dụng FastAPI đầu tiên
# Cấu trúc mã nguồn cơ bản

# Import thư viện: from fastapi import FastAPI

# Khởi tạo đối tượng: app = FastAPI()

# Chạy Server với Uvicorn

# Cú pháp: uvicorn main:app --reload

# main: Tên file Python (main.py).

# app: Biến chứa đối tượng FastAPI inside file.

# --reload: Tự động khởi động lại server khi code thay đổi (chỉ dùng khi code/dev).

# 4. API Endpoint (Routing)
# HTTP Methods (Các phương thức giao tiếp chính)

# GET: Lấy thông tin/dữ liệu từ Server về.

# POST: Gửi dữ liệu mới lên Server để tạo mới.

# PUT: Cập nhật toàn bộ thông tin của dữ liệu đã có.

# DELETE: Xóa dữ liệu khỏi hệ thống.

# Decorator Routing trong FastAPI

# Cấu trúc: @app.get("/duong-dan"), @app.post("/duong-dan")

# Quy chuẩn RESTful API:

# Tên đường dẫn nên là Danh từ số nhiều (Ví dụ: /students, /books).

# Không đưa động từ hành động vào đường dẫn (Tránh dùng /getStudents, /deleteBook).

# 5. Swagger UI (Tài liệu API tự động)
# Đường dẫn truy cập mặc định

# Interactive Docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) (Sử dụng Swagger UI).

# Alternative Docs: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc) (Sử dụng ReDoc).

# Lợi ích

# Tự động cập nhật trực tiếp theo code mã nguồn.

# Cho phép kiểm thử (Test) trực tiếp các API endpoint (Try it out) mà không cần cài thêm công cụ như Postman.

# 💡 Gợi ý cách vẽ trên Xmind:








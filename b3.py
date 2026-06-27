# endpoint hiện tại đang được cấu hình trong source code là:GET /student
# Lý do: Trong FastAPI, một request chỉ được xử lý nếu đường dẫn (URI) truyền vào khớp chính xác từng ký tự với đường dẫn khai báo trong @app.get()
# Việc đặt tên là /student (số ít) thường khiến người lập trình hoặc Frontend ngầm hiểu đây là API dùng để tương tác với một sinh viên cụ thể (ví dụ: lấy chi tiết, cập nhật hoặc xóa một sinh viên theo ID), chứ không phải lấy toàn bộ danh sách.
# Lý do: Cú pháp students[0] trong Python nghĩa là chỉ truy cập và lấy ra phần tử đầu tiên (vị trí index 0) trong danh sách students.

# Theo đúng yêu cầu và chuẩn RESTful, API phải có phương thức và đường dẫn chính xác là:GET /students
#  code
from fastapi import FastAPI
from typing import List

app = FastAPI()

students = ["An", "Binh", "Cuong", "Dung"]

@app.get("/students", response_model=List[str])
def get_all_students():
    """
    Hàm lấy toàn bộ danh sách sinh viên.
    Tên hàm rõ nghĩa (get_all_students) thay vì các tên chung chung.
    """
    return students
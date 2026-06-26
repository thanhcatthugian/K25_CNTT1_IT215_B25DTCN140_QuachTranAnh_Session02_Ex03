from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1,"name": "An","status": "Active"},
    {"id": 2,"name": "Binh","status": "Inactive"},
    {"id": 3,"name": "Cuong","status": "Active"},
    {"id": 4,"name": "Dung","status": "Pending"},
]


@app.get("/get-students")

def get_students():
    list = []
    found = False
    for i in students:
        if i["status"] == "Active":
            found = True
            list.append( {
                "id": i["id"],
                "name":i["name"],
                "status": i["status"]
            })
    if not found:
        return {
    "message": "Không có sinh viên đang học\n",
    "data": []
}    
    elif found:
        return {
    "message": "Danh sách sinh viên đang học",
    "data": list
}

get_students()


'''
Phần 1: Báo cáo phân tích
Trình bày ngắn gọn các nội dung sau:

Input của bài toán là gì?
input của bài toán là danh sách sinh viên 
Output mong muốn là gì?
danh sách sinh viên có trạng thái active
Điều kiện nào dùng để xác định sinh viên đang học?
status =="Active"
Các bước xử lý API GET /students/active.
đặt một list rỗng, sử dụng vòng lặp kiểm tra điều kiện status của sinh viên 
nếu như tìm thấy thêm thông tin của sinh viên đó vào list rỗng được tạo trước đó
và return ra danh sách sinh viên có trạng thái active sau khi kết thúc vòng lặp
nếu như danh sách rỗng thì cho ra một thông báo không tìm thấy 
'''
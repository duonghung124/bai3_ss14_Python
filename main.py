
students = [
    {"student_id": "RA001", "name": "Nguyễn Văn A", "math_score": 8.5, "english_score": 7.0},
    {"student_id": "RA002", "name": "Trần Thị B", "math_score": 9.0, "english_score": 9.5}
]

def validate_score(score_input):
    """Kiểm tra điểm là số và trong khoảng 0-10."""
    try:
        score = float(score_input)
        if 0 <= score <= 10:
            return True, score
        return False, None
    except ValueError:
        return False, None

def find_student_by_id(student_list, student_id):
    """Tìm index của học viên theo ID, trả về -1 nếu không thấy."""
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
    return -1

def get_rank(average_score):
    """Xếp loại học lực dựa trên điểm trung bình."""
    if average_score >= 8.0: return "Giỏi"
    if average_score >= 6.5: return "Khá"
    if average_score >= 5.0: return "Trung bình"
    return "Yếu"

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang trống.")
        return
    for s in student_list:
        print(f"Mã: {s['student_id']} | Tên: {s['name']} | Toán: {s['math_score']} | Anh: {s['english_score']}")

def add_student(student_list):
    sid = input("Nhập mã học viên: ").strip().upper()
    if find_student_by_id(student_list, sid) != -1:
        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        return
    
    name = input("Nhập tên học viên: ").strip().title()
    if not name:
        print("Tên không được để trống!")
        return

    m = e = None
    while m is None:
        val, score = validate_score(input("Nhập điểm Toán: "))
        if val: m = score
        else: print("Điểm không hợp lệ, phải là số từ 0 đến 10")
    
    while e is None:
        val, score = validate_score(input("Nhập điểm Anh: "))
        if val: e = score
        else: print("Điểm không hợp lệ, phải là số từ 0 đến 10")
        
    student_list.append({"student_id": sid, "name": name, "math_score": m, "english_score": e})
    print("Thêm học viên thành công!")

def update_score(student_list):
    sid = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    idx = find_student_by_id(student_list, sid)
    if idx == -1:
        print(f"Không tìm thấy học viên mang mã {sid}!")
        return
    
    m = e = None
    while m is None:
        val, score = validate_score(input("Nhập điểm Toán mới: "))
        if val: m = score
    while e is None:
        val, score = validate_score(input("Nhập điểm Anh mới: "))
        if val: e = score
        
    student_list[idx]["math_score"] = m
    student_list[idx]["english_score"] = e
    print("Cập nhật thành công!")

def evaluate_students(student_list):
    for s in student_list:
        avg = (s["math_score"] + s["english_score"]) / 2
        rank = get_rank(avg)
        print(f"Mã: {s['student_id']} | Tên: {s['name']} | ĐTB: {avg:.2f} | Xếp loại: {rank}")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên\n2. Thêm học viên mới\n3. Cập nhật điểm thi\n4. Đánh giá học lực\n5. Thoát")
    choice = input("Chọn chức năng (1-5): ")
    
    if choice == '1': display_students(students)
    elif choice == '2': add_student(students)
    elif choice == '3': update_score(students)
    elif choice == '4': evaluate_students(students)
    elif choice == '5':
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break
    else: print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
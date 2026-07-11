from tabulate import tabulate

class Student():
    def __init__(self, id, name, theory_score, practice_score, assignment_score):
        self.id = id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score
        self.average_score = 0
        self.academic_type = ""

        self.calculate_average()
        self.classify_academic()

    def calculate_average(self):
        self.average_score = self.theory_score*0.4 + self.practice_score*0.4 + self.assignment_score*0.2

    def classify_academic(self):
        if self.average_score < 5:
            self.academic_type = "Yếu"
        elif self.average_score < 6.5:
            self.academic_type = "Trung bình"
        elif self.average_score < 8:
            self.academic_type = "Khá"
        else:
            self.academic_type = "Giỏi"

class StudentManager:
    def __init__(self):
        self.students = []

    def input_float(self, message, min = 0, max = 10):
        while True:
            try:
                self.input_float = float(input(message).strip())
                if 0 <= self.input_float <= 10:
                    break
                else:
                    print("Giá trị không hợp lệ, phải là số từ 0 đến 10.")
            except:
                print("Phải là số, vui lòng nhập lại.")

    def input_not_empty(self, message):
        while True:
            self.input_not_empty = input(message).strip()
            if self.input_not_empty == "":
                print("Dữ liệu không được rỗng.")
            else:
                break

    def add_student(self):
        while True:
            id = input("Nhập Mã sinh viên: ").strip()
            
            if id == "":
                print("Mã sinh viên không được rỗng.")
            else:
                break

            for student in self.students:
                if student.id == id:
                    print("Mã sinh viên không được trùng")
                else:
                    break


        name = self.input_not_empty("Nhập Họ tên sinh viên: ")
        theory_score = self.input_float("Nhập Điểm lý thuyết: ")
        practice_score = self.input_float("Nhập Điểm thực hành: ")
        assignment_score = self.input_float("Nhập Điểm bài tập: ")

        new_student = Student(id, name, theory_score, practice_score, assignment_score)
        self.students.append(new_student)

        print("Thêm sinh viên thành công!")

    def show_all(self):
        if not self.students:
            print("Danh sách sinh viên đang rỗng!")
            return
        
        print("--- DANH SÁCH SINH VIÊN ---")

        list_student = []
        for student in self.students:
            list_student.append([
                student.id,
                student.name,
                student.theory_score,
                student.practice_score,
                student.assignment_score,
                student.average_score,
                student.academic_type
            ])

        headers = [
            "Mã sinh viên", 
            "Họ tên sinh viên", 
            "Điểm lý thuyết", 
            "Điểm thực hành", 
            "Điểm bài tập", 
            "Điểm tổng kết", 
            "Học lực"
        ]

        print(tabulate(list_student, headers=headers, tablefmt="grid"))



    def update_student(self):
        found = False

        id = input("Nhập mã sinh viên cần cập nhật: ")

        for student in self.students:
            if student.id == id:
                found = True

                new_theory_score = self.input_float("Nhập Điểm lý thuyết mới: ")
                new_practice_score = self.input_float("Nhập Điểm thực hành mới: ")
                new_assignment_score = self.input_float("Nhập Điểm bài tập mới: ")

                student.theory_score = new_theory_score
                student.practice_score = new_practice_score
                student.assignment_score = new_assignment_score
                student.calculate_average()
                student.classify_academic()
                
                print("Cập nhật điểm sinh viên thành công!")

        if not found:
            print("Không tìm thấy sinh viên cần cập nhật!")

    def delete_student(self):
        found = False

        id = input("Nhập mã sinh viên cần xóa: ")

        for student in self.students:
            if student.id == id:
                found = True
                confirm = self.input_not_empty("Bạn có chắc muốn xóa sinh viên này không? (Y/N): ").upper()
                if confirm == "Y":
                    self.students.remove(student)
                    print("Xóa sinh viên thành công!")
                elif confirm == "N":
                    print("Đã hủy thao tác xóa!")
                else:
                    print("Lựa chọn không hợp lệ!")
                    return
        if not found:
            print("Không tìm thấy sinh viên cần xóa!")

    def search_student(self):
        search_by_name = self.input_not_empty("Nhập từ khóa tìm kiếm: ")
        for student in self.students:
            if search_by_name in student.name:
                print(student.name)
        if search_by_name not in student.name:
            print("Không tìm thấy sinh viên phù hợp!")

def main():
    manager = StudentManager()
    while True:
        choice = input(""" ================ MENU ================
1. Hiển thị danh sách sinh viên
2. Thêm sinh viên mới
3. Cập nhật điểm sinh viên
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thoát
=====================================
Nhập lựa chọn của bạn: """).strip()

        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_student()
            case '3':
                manager.update_student()
            case '4':
                manager.delete_student()
            case '5':
                manager.search_student()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sinh viên!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
main()
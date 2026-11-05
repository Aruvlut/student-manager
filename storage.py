import json
from student import Student
filename = "student.json"
def save_students(students, filename = filename):
    students_list = [s.__dict__ for s in students]
    with open(filename, "w", encoding= "utf-8") as f:
        json.dump(students_list, f, indent=2, ensure_ascii=False)
def load_students():
    students_list = []
    with open(filename, "r", encoding= "utf-8") as f:
        data = json.load(f)
        for s in data:
            students_list.append(Student(**s))
    return students_list
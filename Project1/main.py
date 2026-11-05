from Project1.storage import load_students, save_students
from Project1.student import Student

students = load_students()
def add_user():
    name = input("请输入你需要创建的用户名:")
    try:
        age = int(input("请输入您的年龄:"))
        score = int(input("请输入您的成绩:"))
    except ValueError:
        print("请输入数字,麻烦您重新输入:")
    students.append(Student(name=name, age=age, score=score))
    save_students(students)
add_user()
for s in students:
    print(s)
from Project1.storage import load_students, save_students
from Project1.student import Student

students = load_students()
def ask_int(prompt):
    while True:
        s = input(prompt)
        try:
            return int(s)
        except ValueError:
            print("请重新输入数字")


def add_user():
    while True:
        name = input("请输入你需要创建的用户名:").strip()
        if name:
            break
        print("用户名不能为空,请重新输入")
    age = ask_int("请输入您的年龄:")
    score = ask_int("请输入您的成绩:")
    students.append(Student(name=name, age=age, score=score))
    save_students(students)
    print("添加成功")


def show_menu():
    print("1.添加学生\n2.查看全部学生\n3.删除学生\n0.退出")


def main():
    while True:
        show_menu()
        i = input()
        if i == "1":
            add_user()
        elif i == "2":
            for student in students:
                print(student)
        elif i == "3":
            pass
        elif i == "0":
            break
        else:
            print("没有这个选项，请重新选择")


def delete_user(index):
    while True:
        index = ask_int("请输入你需要删除的序号")-1
        if index <= 0 or index > len(students):
            print("请输出正确的学号")
        for i,s in enumerate(students,1):
            print(i,s)



if __name__ == '__main__':
    main()
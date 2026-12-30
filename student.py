class Student:
    def __init__(self,student_id,name,age,course,marks):
        self.student_id=student_id
        self.name=name
        self.age=age
        self.course=course
        self.marks=marks

    def display_details(self):
        print("\nStudent ID:",self.student_id)
        print("Name:",self.name)
        print("Age:",self.age)
        print("Course:",self.course)
        print("Marks:",self.marks)

    def update_details(self,name,age,course,marks):
        self.name=name
        self.age=age
        self.course=course
        self.marks=marks

    def to_dict(self):
        return {
            "student_id":self.student_id,
            "name":self.name,
            "age":self.age,
            "course":self.course,
            "marks":self.marks
        }

class Teacher(Student):
    def __init__(self,teacher_id,name,age,course,subject,salary):
        super().__init__(teacher_id,name,age,course,0)
        self.subject=subject
        self.salary=salary

    def display_details(self):
        print("\nTeacher ID:",self.student_id)
        print("Name:",self.name)
        print("Age:",self.age)
        print("Course:",self.course)
        print("Subject:",self.subject)
        print("Salary:",self.salary)
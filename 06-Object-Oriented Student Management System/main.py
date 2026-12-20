class Student:
    def __init__(self,name,marks):  #Initialize variable name and marks
        self.name = name
        self.marks = marks
    def display(self):  #create method name display, self points to the current object
        print(f"Name: {self.name}\nMarks: {self.marks}\n")
    def is_pass(self):
        return self.marks >= 40
    def update_marks(self,new_marks):
        if 0 <= new_marks <= 100:
            self.marks = new_marks
        else:
            print("Invalid marks")

class StudentManager:
    def __init__(self):
        self.students = []
    def add_student(self,student):
        self.students.append(student)
    def display_all(self):
        if self.students:
            for student in self.students:
                student.display()
        else:
            print("No students available")

    def search_student(self,search_name):
        if self.students:
            found = False
            for student in self.students: 
                if student.name == search_name:
                    found = True
                    student.display()
                    return student
            if not found:
                print("Student not found")
                return None
        else:
            print("No student available")

    def average_marks(self):
        if self.students:
            total = 0
            for student in self.students:
                total = total + student.marks

            avg = total / len(self.students)
            print("Average: ",avg)
        else:
            print("No student available")

    def count_passed(self):
        if self.students:
            count = 0
            for student in self.students:
                if student.is_pass():
                    count += 1
            print("Passed students: ",count)
        else:
            print("No student available")

    def top_student(self):
        if self.students:
            current_top = self.students[0]
            for student in self.students:
                if student.marks > current_top.marks:
                    current_top = student
            print("\nStudent scored highest marks:")
            current_top.display()

        else:
            print("No student available")

manager = StudentManager()

while True:
    print("===== OOP STUDENT MANAGEMENT SYSTEM =====\n1. Add Student\n2. Display All Students\n3. Search Student\n4. Update Marks\n5. Calculate Average Marks\n6. Count Passed Students\n7. Find Top Student\n8. Exit")

    try:
        choice = int(input("Enter your choice: "))
        if choice == 1:
            try: 
                name = input("Enter name: ")
                marks = float(input("Enter marks: "))
            except ValueError:
                print("Invalid input")
                continue
            if 0 <= marks <= 100:
                details = Student(name,marks)
                manager.add_student(details)
            else:
                print("Invalid marks")
        elif choice == 2:
            manager.display_all()
        elif choice == 3:
                srch_name = input("Enter the name of student to search: ")
                manager.search_student(srch_name)
        elif choice == 4:
            n_up = input("Enter the name who's marks to be updated: ")
            student = manager.search_student(n_up)
            if student is not None:
                try:
                    up_marks = float(input("Enter the marks to update: "))
                    student.update_marks(up_marks)
                except ValueError:
                    print("Invalid marks input")
        elif choice == 5:
            manager.average_marks()
        elif choice == 6:
            manager.count_passed()
        elif choice == 7:
            manager.top_student()
        elif choice == 8:
            print("Exiting.....")
            break
        else:
            print("Invalid input number")

    except ValueError:
        print("Invalid input")
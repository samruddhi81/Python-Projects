import csv

def calculate_statistics(students):
    marks_list = []
    if students:
        for student in students:
            marks_list.append(student["marks"])
        avg = sum(marks_list)/len(students)
        lowest = min(marks_list)
        highest = max(marks_list)
        return avg,lowest,highest
    else:
        print("No student records available.")
        return None

def display_students(students):
    if students:
        for student in students:
            print("Name: ",student["name"])
            print("Roll no.: ",student["roll_no"])
            print("Marks: ",student["marks"])
            
    else:
        print("No student records available.")

def add_student(students):

    try:
        name = input("Enter name: ")
        roll_no = int(input("Enter roll no: "))
        marks = float(input("Enter marks: "))
        if not (0 <= marks <= 100):
            print("Invalid marks")
            return False

    except ValueError:
        print("Invalid input")
        return False
                
    student = {
        "name" : name,
        "roll_no" : roll_no,
        "marks" : marks
    }
    duplicate = False
    for existing in students:
        if existing["roll_no"] == roll_no:
            duplicate = True
            break
    if duplicate == False:
        students.append(student)
        with open("students.csv","a",newline="") as file:
            writer = csv.writer(file)
            writer.writerow(student.values())
        print("Student added successfully.")
        return True
    else:
        print("Record already exsist")
        return False
    
def search_student(students):
    if students:
        found = False
        try:
            roll = int(input("Enter the roll no. to find: "))
            for student in students:
                if student["roll_no"] == roll:
                    found = True
                    print("\nName: ",student["name"])
                    print("Roll no.: ",student["roll_no"])
                    print("Marks: ",student["marks"])
                    break
            if not found:
                print("Student not found.")
        except ValueError:
            print("Invalid roll no.")
    else:
        print("No student records available.")

def main():
    students = []
    try:
        with open("students.csv","r",newline="") as file:
            reader = csv.reader(file)
            
            for row in reader:
                if len(row) != 3:
                    continue
                try:
                    student = {
                                "name" : row[0],
                                "roll_no" : int(row[1]),
                                "marks" : float(row[2])
                            }
                    students.append(student)
                except ValueError:
                    print("Invalid value")
                    continue
    except FileNotFoundError:
        print("File not found")

    while True:
        print(" ====== STUDENT PERFORMANCE MANAGEMENT ====== ")
        print("1.Add Student\n2.Display All Students\n3.Search Student\n4.Calculate Statistics\n5.Exit")
        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student(students)
                
            elif choice == 2:
                display_students(students)

            elif choice == 3:
                search_student(students)
            elif choice == 4:
                results = calculate_statistics(students)
                if results is not None:
                    avg,lowest,highest = results
                    print("Average: ",avg,"\nLowest Score: ",lowest,"\nHighest Score: ",highest)
                    print("Students Scored Highest Marks")
                    for student in students:
                        if student["marks"] == highest:
                            print("\nName: ",student["name"])
                
            elif choice == 5:
                print("Exiting...")
                break
            else:
                print("Please enter valid choice")
        except ValueError:
            print("Please enter valid number choice")

if __name__ == "__main__":
    main()
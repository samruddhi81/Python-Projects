import csv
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
            try:
                name = input("Enter name: ")
                roll_no = int(input("Enter roll no: "))
                marks = float(input("Enter marks: "))
                if not (0 <= marks <= 100):
                    print("Invalid marks")
                    continue
            except ValueError:
                print("Invalid input")
                continue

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
            else:
                print("Record already exsist")

        elif choice == 2:
            try:
                with open("students.csv","r",newline="") as file:
                    reader = csv.reader(file)
                    for row in reader:
                        print(row)
            except FileNotFoundError:
                print("File not found")

        elif choice == 3:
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
        elif choice == 4:
            marks_list = []
            if students:
                for student in students:
                    marks_list.append(student["marks"])

                avg = sum(marks_list)/len(students)
                lowest = min(marks_list)
                highest = max(marks_list)

                print("Average: ",avg,"\nLowest Score: ",lowest,"\nHighest Score: ",highest)
                print("Students Scored Highest Marks")
                for student in students:
                    if student["marks"] == highest:
                        print("\nName: ",student["name"])
            else:
                print("No student records available.")
        elif choice == 5:
            print("Exiting...")
            break
        else:
            print("Please enter valid choice")
    except ValueError:
        print("Please enter valid number choice")

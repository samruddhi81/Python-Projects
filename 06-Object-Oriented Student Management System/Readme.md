# 🎓 Mini Project 06 — OOP Student Management System

An Object-Oriented Student Management System developed using Python. This project allows users to add, display, and search student records, update marks, calculate academic statistics, identify passed students, and find the top-performing student.

It demonstrates the practical application of Python classes, objects, constructors, instance attributes, methods, lists of objects, loops, conditional statements, input validation, exception handling, and object-oriented programming.

## 📌 Project Overview

The OOP Student Management System allows users to manage student records through an interactive command-line menu.

The application is developed using Object-Oriented Programming (OOP), with separate classes responsible for student information and student record management.

The `Student` class stores individual student details such as name and marks, and provides methods to display student information, check pass status, and update marks.

The `StudentManager` class manages multiple Student objects using a list. It provides methods to add students, display all records, search for students, calculate average marks, count passed students, and identify the top-performing student.

This project builds upon the concepts learned in Mini Project 05 — Modular Student Management System by introducing classes and objects to organize program data and functionality.

## ✨ Features

- **Add Student** – Adds a new student with name and marks.
- **Display All Students** – Displays all student records stored in the application.
- **Search Student** – Searches for a student using their name.
- **Update Marks** – Updates the marks of an existing student.
- **Calculate Average Marks** – Calculates the average marks of all students.
- **Count Passed Students** – Counts students who have scored 40 marks or above.
- **Find Top Student** – Identifies and displays the student with the highest marks.
- **Input Validation** – Validates numerical inputs and restricts marks to the range of 0–100.
- **Exception Handling** – Handles invalid numerical inputs using `try-except`.
- **Object-Oriented Design** – Organizes student information and management operations into separate classes.
- **List of Objects** – Stores multiple Student objects in a list for record management.
- **Object Attribute Modification** – Updates student marks directly through object methods.
- **Menu-driven Interface** – Allows users to perform multiple operations until they choose to exit.

## 🛠️ Technologies Used

| **Technology** | **Purpose** |
| -------------- | ----------- |
| Python 3 | Programming language |
| Classes and Objects | Organizing student data and application functionality |
| Lists | Storing multiple Student objects |
| VS Code | Development environment |
| Command Line | Running and interacting with the application |

## 📂 Project Structure

```text
06-OOP-Student-Management-System/
│
├── main.py
└── README.md
```

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/samruddhi81/Python-Projects.git
```

### 2. Navigate to the project folder

```bash
cd Python-Projects/06-OOP-Student-Management-System
```

### 3. Run the program

```bash
python main.py
```

No external Python packages are required.

## 🖥️ Program Menu

```text
===== OOP STUDENT MANAGEMENT SYSTEM =====

1. Add Student
2. Display All Students
3. Search Student
4. Update Marks
5. Calculate Average Marks
6. Count Passed Students
7. Find Top Student
8. Exit

Enter your choice:
```

## 🧪 Sample Input and Output

### Example 1: Add Student

**Input**

```text
Enter your choice: 1
Enter name: Rahul
Enter marks: 85
```

**Output**

```text
Student added successfully.
```

### Example 2: Display All Students

**Input**

```text
Enter your choice: 2
```

**Output**

```text
Name: Rahul
Marks: 85.0

Name: Priya
Marks: 92.0

Name: Amit
Marks: 78.0
```

### Example 3: Search Student

**Input**

```text
Enter your choice: 3
Enter the name of student to search: Rahul
```

**Output**

```text
Name: Rahul
Marks: 85.0
```

### Example 4: Update Marks

**Input**

```text
Enter your choice: 4
Enter the name who's marks to be updated: Rahul
Enter the marks to update: 95
```

**Output**

```text
Name: Rahul
Marks: 95.0
```

### Example 5: Calculate Average Marks

**Input**

```text
Enter your choice: 5
```

**Output**

```text
Average: 88.33333333333333
```

### Example 6: Count Passed Students

**Input**

```text
Enter your choice: 6
```

**Output**

```text
Passed students: 3
```

### Example 7: Find Top Student

**Input**

```text
Enter your choice: 7
```

**Output**

```text
Student scored highest marks:

Name: Rahul
Marks: 95.0
```

### Example 8: Invalid Marks

**Input**

```text
Enter your choice: 1
Enter name: Rohan
Enter marks: 120
```

**Output**

```text
Invalid marks
```

*Note: Sample outputs illustrate the intended program behaviour. The exact messages may differ slightly from the current implementation.*

## 🧠 Python Concepts Practiced

Through this project, I practised:

- **Object-Oriented Programming:** Organizing program data and functionality using classes.
- **Classes:** Creating `Student` and `StudentManager` classes.
- **Objects:** Creating individual Student objects to represent student records.
- **Constructors:** Using `__init__()` to initialize object attributes.
- **Instance Attributes:** Storing student name and marks using `self.name` and `self.marks`.
- **Instance Methods:** Defining methods to display student details, check pass status, and update marks.
- **The `self` Keyword:** Accessing the current object's attributes and methods.
- **Lists:** Managing multiple student records using a list.
- **Lists of Objects:** Storing Student objects inside the StudentManager class.
- **Object Creation:** Creating Student objects and passing them to the manager.
- **Method Calling:** Calling object methods to perform student-related operations.
- **Return Values:** Returning Boolean values and Student objects from methods.
- **Object References:** Returning a searched Student object and modifying its attributes directly.
- **Loops:** Using `for` and `while` loops for record processing and menu operations.
- **Conditional Statements:** Handling menu selections, pass criteria, and marks validation.
- **Input Validation:** Restricting student marks to the range of 0–100.
- **Exception Handling:** Handling `ValueError` using `try-except`.
- **Searching:** Finding student records using names.
- **Statistical Analysis:** Calculating average marks and counting passed students.
- **Comparison Logic:** Finding the student with the highest marks.
- **Menu-Driven Application Development:** Integrating class methods into an interactive application.
- **Basic OOP Application Design:** Separating student data from student management functionality.

## ⚠️ Limitations

- The application uses a command-line interface.
- Student records are stored in memory and are not saved permanently.
- Student information is limited to name and marks.
- Searching is based on student names and is case-sensitive.
- The application does not support updating names or deleting student records.
- The program does not prevent duplicate student names.
- The application does not support multiple users or authentication.
- The application uses basic OOP concepts and does not yet include inheritance or advanced object-oriented design.

## 🚀 Future Improvements

- Add unique roll numbers or student IDs for reliable record identification.
- Introduce CSV file handling or SQLite database integration for persistent storage.
- Add options to update student details and delete student records.
- Prevent duplicate student IDs and validate student names.
- Implement subject-wise marks and grading systems.
- Generate detailed student performance reports.
- Add inheritance and other advanced OOP concepts.
- Develop a graphical user interface.
- Improve the application with a more advanced class-based architecture.

## 📚 Learning Outcome

This project helped me understand how Object-Oriented Programming can be used to organize a practical Python application.

I learned how to create classes and objects, initialize object attributes using constructors, define instance methods, and manage multiple objects using lists.

It also strengthened my understanding of how objects can be returned from methods and modified directly, allowing different parts of an application to work with the same student records.

This project represents my progression from function-based modular programming to object-oriented application development in Python.

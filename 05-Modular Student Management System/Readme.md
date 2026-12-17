# 🎓 Mini Project 05 — Modular Student Management System

A modular Student Management System developed using Python. This project allows users to add, display, and search student records, calculate academic statistics, and maintain student information using CSV file storage.

It demonstrates the practical application of Python functions, modular programming, lists, dictionaries, loops, conditional statements, CSV handling, exception handling, data validation, and persistent data storage.

## 📌 Project Overview

The Modular Student Management System allows users to manage student records through an interactive command-line menu.

The application is organized into separate functions, with each function responsible for a specific task. Users can add student details such as name, roll number, and marks. The application stores records in a CSV file, retrieves existing records when restarted, searches students using their roll numbers, and calculates performance statistics.

This project is an improved and modular version of the Student Performance Management System developed in Mini Project 04.

## ✨ Features

- **Add Student** – Adds a new student with name, roll number, and marks.
- **Duplicate Roll Number Prevention** – Prevents adding students with an already existing roll number.
- **Display All Students** – Displays all student records stored in the CSV file.
- **Search Student** – Searches for a student using their roll number.
- **Calculate Average Marks** – Calculates the average marks of all students.
- **Find Lowest Marks** – Identifies the lowest marks among all students.
- **Find Highest Marks** – Identifies the highest marks among all students.
- **Highest Scorer Identification** – Displays the names of students who scored the highest marks.
- **Input Validation** – Validates numerical inputs and restricts marks to the range of 0–100.
- **CSV Data Storage** – Stores student records permanently using CSV files.
- **Load Existing Records** – Automatically loads previously saved student records when the program starts.
- **Exception Handling** – Handles invalid inputs, invalid CSV values, and missing files.
- **Modular Programming** – Organizes different operations into separate functions for better readability and maintainability.
- **Function Return Values** – Uses return values to communicate operation results and calculated statistics.
- **Menu-driven Interface** – Allows users to perform multiple operations until they choose to exit.

## 🛠️ Technologies Used

| **Technology** | **Purpose** |
| -------------- | ----------- |
| Python 3 | Programming language |
| csv module | Reading and writing student records |
| VS Code | Development environment |
| CSV | Persistent data storage |

## 📂 Project Structure

```text
05-Modular-Student-Management-System/
│
├── main.py
├── students.csv
└── README.md
```

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/samruddhi81/Python-Projects.git
```

### 2. Navigate to the project folder

```bash
cd Python-Projects/05-Modular-Student-Management-System
```

### 3. Run the program

```bash
python main.py
```

No external Python packages are required.

## 🖥️ Program Menu

```text
====== STUDENT PERFORMANCE MANAGEMENT ======

1. Add Student
2. Display All Students
3. Search Student
4. Calculate Statistics
5. Exit

Enter your choice:
```

## 🧪 Sample Input and Output

### Example 1: Add Student

**Input**

```text
Enter your choice: 1
Enter name: Rahul
Enter roll no: 101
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
Roll no.: 101
Marks: 85.0

Name: Priya
Roll no.: 102
Marks: 92.0

Name: Amit
Roll no.: 103
Marks: 78.0
```

### Example 3: Search Student

**Input**

```text
Enter your choice: 3
Enter the roll no. to find: 101
```

**Output**

```text
Name: Rahul
Roll no.: 101
Marks: 85.0
```

### Example 4: Calculate Statistics

**Input**

```text
Enter your choice: 4
```

**Output**

```text
Average: 85.0
Lowest Score: 78.0
Highest Score: 92.0

Students Scored Highest Marks

Name: Priya
```

### Example 5: Duplicate Roll Number

**Input**

```text
Enter your choice: 1
Enter name: Rohan
Enter roll no: 101
Enter marks: 88
```

**Output**

```text
Record already exists
```

### Example 6: Invalid Marks

**Input**

```text
Enter your choice: 1
Enter name: Rohan
Enter roll no: 104
Enter marks: 120
```

**Output**

```text
Invalid marks
```

*Note: Sample outputs illustrate the intended program behaviour. The exact messages may differ slightly from the current implementation.*

## 🧠 Python Concepts Practiced

Through this project, I practised:

- **Functions:** Organizing program operations into reusable functions.
- **Function Parameters:** Passing student records to functions for processing.
- **Return Values:** Returning operation results and calculated statistics.
- **Multiple Return Values:** Returning average, lowest, and highest marks from a single function.
- **Tuple Unpacking:** Assigning multiple returned values to separate variables.
- **Lists:** Storing and managing multiple student records.
- **Dictionaries:** Organizing student information using key-value pairs.
- **Loops:** Using `for` and `while` loops for record processing and menu operations.
- **Conditional Statements:** Handling menu selections and validating student information.
- **Exception Handling:** Handling `ValueError` and `FileNotFoundError`.
- **File Handling:** Reading and appending student records using file operations.
- **CSV Processing:** Using `csv.reader()` and `csv.writer()` to manage structured data.
- **Data Conversion:** Converting CSV string values into integers and floating-point numbers.
- **Input Validation:** Checking marks ranges and preventing invalid records.
- **Duplicate Record Prevention:** Using Boolean flags and loops to prevent duplicate roll numbers.
- **Searching:** Finding student records using roll numbers.
- **Statistical Analysis:** Using `sum()`, `min()`, `max()`, and `len()` to calculate performance statistics.
- **Persistent Data Storage:** Loading previously saved student records when the program starts.
- **Modular Programming:** Separating program logic into independent functions.
- **Variable Scope:** Using local variables and passing data between functions.
- **Main Function:** Organizing the main program flow using a `main()` function.
- **Entry Point:** Using `if __name__ == "__main__":` to control program execution.

## ⚠️ Limitations

- The application uses a command-line interface.
- Student records are stored in a CSV file rather than a database.
- There is no option to update or delete existing student records.
- Student information is limited to name, roll number, and marks.
- Statistical analysis is limited to basic calculations.
- The application does not support multiple users or authentication.
- The program is organized using functions but does not yet use object-oriented programming.

## 🚀 Future Improvements

- Introduce classes and objects using object-oriented programming.
- Add options to update and delete student records.
- Integrate SQLite for database management.
- Generate detailed student performance reports.
- Add subject-wise marks and grading systems.
- Develop a graphical user interface.
- Add data visualization for student performance analysis.
- Improve the application with a class-based architecture.

## 📚 Learning Outcome

This project helped me understand how functions and modular programming can be used to organize a practical Python application.

I learned how to divide a program into smaller reusable functions, pass data between functions, return multiple values, and organize the main program flow using a `main()` function.

It also strengthened my understanding of how Python collections, CSV file handling, exception handling, input validation, and persistent data storage can be combined to develop a modular record management application.

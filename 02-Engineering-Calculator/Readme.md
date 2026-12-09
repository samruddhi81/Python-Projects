# 🧮 Mini Project 02 -- Engineering Calculator

A menu-driven Engineering Calculator developed using Python. This project performs seven mathematical operations and maintains a calculation history during program execution.

It demonstrates the practical application of Python fundamentals, including functions, dictionaries, lists, loops, exception handling, and dynamic function execution.

---

## 📌 Project Overview

The Engineering Calculator allows users to perform basic and advanced mathematical operations through an interactive command-line menu.

Users can select an operation, enter the required numbers, view the result, and access their previous calculations through the history feature.

## ✨ Features

- **Addition** – Adds two numbers.
- **Subtraction** – Calculates the difference between two numbers.
- **Multiplication** – Multiplies two numbers.
- **Division** – Divides one number by another with zero-division handling.
- **Modulus** – Calculates the remainder.
- **Power** – Calculates a number raised to another number.
- **Square Root** – Calculates the square root of a number with negative-value validation.
- **Calculation History** – Stores and displays previous calculations during the current program session.
- **Input Validation** – Handles invalid numerical input.
- **Menu-driven Interface** – Allows users to perform multiple operations until they choose to exit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| `math` module | Square root calculation |
| VS Code | Development environment |

## 📂 Project Structure

```text
02-Engineering-Calculator/
│
├── main.py
└── README.md
```

## ▶️ How to Run

**1. Clone the repository**

```bash
git clone https://github.com/samruddhi81/Python-Projects.git
```

**2. Navigate to the project folder**

```bash
cd Python-Projects/02-Engineering-Calculator
```

**3. Run the program**

```bash
python main.py
```

No external Python packages are required.

## 🖥️ Program Menu

```text
===== Engineering Calculator =====

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Modulus
6. Power
7. Square Root
8. View History
9. Exit

Enter your choice:
```

## 🧪 Sample Input and Output

### Example 1: Addition

**Input**
```text
Enter your choice: 1
Enter 1 number: 5
Enter 2 number: 4
```

**Output**
```text
You selected Addition
Result: 9.0
```

### Example 2: Multiplication

**Input**
```text
Enter your choice: 3
Enter 1 number: 6
Enter 2 number: 3
```

**Output**
```text
You selected Multiplication
Result: 18.0
```

### Example 3: Square Root

**Input**
```text
Enter your choice: 7
Enter 1 number: 9
```

**Output**
```text
You selected Square_root
Result: 3.0
```

### Example 4: Division by Zero

**Input**
```text
Enter your choice: 4
Enter 1 number: 10
Enter 2 number: 0
```

**Output**
```text
Division by zero is not possible
```

### Example 5: Calculation History

**Input**
```text
Enter your choice: 8
```

**Output**
```text
==== History ====

{'Calculation: ': 1, 'Operation: ': 'Addition',
 'Numbers': [5.0, 4.0], 'Result': 9.0}

{'Calculation: ': 2, 'Operation: ': 'Multiplication',
 'Numbers': [6.0, 3.0], 'Result': 18.0}
```

*Note: History is stored in memory and is cleared when the program exits.*

## 🧠 Python Concepts Practiced

Through this project, I practised:

- **Functions:** Creating reusable functions for mathematical operations.
- **Lists:** Collecting numbers and maintaining calculation history.
- **Dictionaries:** Mapping menu choices to functions and storing calculation records.
- **Loops:** Using `while` and `for` loops for repeated operations and input collection.
- **Conditional Statements:** Handling menu selections and validating conditions.
- **Exception Handling:** Handling `ValueError` and `ZeroDivisionError`.
- **Function References:** Storing functions inside dictionaries.
- **Argument Unpacking:** Using `*numbers` to pass a variable number of arguments.
- **Dynamic Function Execution:** Calling functions based on user selection.

## ⚠️ Limitations

- Calculation history is not permanently saved.
- The program runs through a command-line interface.
- History is available only during the current execution.

## 🚀 Future Improvements

- Save calculation history to a file using Python file handling.
- Add permanent history storage.
- Improve the user interface.
- Add more advanced mathematical operations.

## 📚 Learning Outcome

This project helped me understand how individual Python concepts can be combined to develop a functional application.

Instead of writing separate logic for every menu selection, I used dictionaries and function references to make the calculator more organized and easier to extend.

---

**Project:** Mini Project 02 – Engineering Calculator  
**Version:** 1.0  
**Status:** Completed  
**Language:** Python 3

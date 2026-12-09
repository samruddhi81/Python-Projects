# 📊 Mini Project 01 — Sensor Reading Analyzer

A Python-based console application that collects, validates, and analyzes sensor readings. The program performs basic statistical calculations and identifies readings that exceed a predefined threshold.

This project was developed to practise Python fundamentals through a practical engineering-oriented application.

---

## 📌 Project Overview

The Sensor Reading Analyzer simulates a basic sensor data analysis system.

It accepts five numerical readings from the user, validates the input, and processes the collected data to calculate statistical values.

The application also compares each reading against a configurable threshold to identify values that exceed the specified limit.

## ✨ Features

- **Sensor Data Collection:** Accepts five numerical readings from the user.
- **Input Validation:** Rejects invalid inputs using exception handling.
- **Total Calculation:** Calculates the sum of all sensor readings.
- **Average Calculation:** Determines the average sensor reading.
- **Minimum Value:** Identifies the lowest recorded reading.
- **Maximum Value:** Identifies the highest recorded reading.
- **Threshold Monitoring:** Counts readings greater than the predefined threshold.
- **Modular Design:** Uses separate functions for data collection, statistical calculations, and threshold analysis.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Source code hosting |

## 📂 Project Structure

```text
01-Sensor-Reading-Analyzer/
│
├── main.py
└── README.md
```

## ⚙️ Configuration

The application uses a predefined threshold to identify readings that exceed a specified value.

| Parameter | Value |
|---|---:|
| Number of readings | 5 |
| Threshold | 30 |
| Comparison condition | Reading > 30 |

**Note:** The threshold is currently configured directly in the Python program and can be modified as required.

## ▶️ How to Run

### Prerequisites

- Python 3 installed on your system.
- A code editor such as Visual Studio Code.

### Execution Steps

**1. Clone the repository**

```bash
git clone https://github.com/samruddhi81/Python-Projects.git
```

**2. Navigate to the project directory**

```bash
cd Python-Projects/01-Sensor-Reading-Analyzer
```

**3. Run the Python program**

```bash
python main.py
```

No external Python libraries are required.

## 🧪 Sample Input and Output

### Example 1: Valid Sensor Readings

**Input**

```text
Enter five sensor readings:

Enter the 1 sensor readings: 25
Enter the 2 sensor readings: 32
Enter the 3 sensor readings: 28
Enter the 4 sensor readings: 40
Enter the 5 sensor readings: 35
```

**Output**

```text
Sensor readings: [25.0, 32.0, 28.0, 40.0, 35.0]

Total: 160.0
Average: 32.0
Minimum: 25.0
Maximum: 40.0

The number of readings crossing threshold: 3
```

### Example 2: Invalid Input Handling

**Input**

```text
Enter the 1 sensor readings: 25
Enter the 2 sensor readings: abc
```

**Output**

```text
Invalid input! Please enter a number.
```

The program rejects the invalid input and asks the user to enter a valid numerical reading again.

### Example 3: Threshold Boundary Testing

**Input**

```text
30
30
30
30
30
```

**Output**

```text
Total: 150.0
Average: 30.0
Minimum: 30.0
Maximum: 30.0

The number of readings crossing threshold: 0
```

Since the program uses the condition `reading > threshold`, readings equal to 30 are not counted.

## 🧠 Python Concepts Practised

This project helped me apply the following Python concepts:

- **Variables and Data Types:** Storing numerical readings and threshold values.
- **Lists:** Collecting and managing multiple sensor readings.
- **Loops:** Using `while` and `for` loops for repeated input collection and processing.
- **Conditional Statements:** Comparing readings against a predefined threshold.
- **Exception Handling:** Using `try-except` to handle invalid numerical input.
- **Built-in Functions:** Using `sum()`, `len()`, `min()`, and `max()`.
- **User-defined Functions:** Dividing the program into reusable functions.
- **Function Arguments:** Passing sensor readings and threshold values between functions.
- **Return Values:** Returning calculated results from functions.
- **Multiple Return Values:** Returning multiple statistical values and unpacking them into variables.

## ⚠️ Current Limitations

- Accepts exactly five sensor readings.
- Readings are entered manually by the user.
- Data is not permanently stored after program execution.
- Threshold monitoring uses a fixed value.
- The application currently operates through a command-line interface.

## 🚀 Future Improvements

- Implement file handling to save sensor readings.
- Support a variable number of sensor readings.
- Store readings in a database.
- Add graphical visualization of sensor data.
- Develop a dashboard for monitoring sensor readings.
- Explore integration with actual embedded sensor systems.

## 📚 Learning Outcomes

Through this project, I learned how to:

- Organize a Python program using functions.
- Collect and validate user input.
- Process numerical data using lists and loops.
- Perform statistical calculations.
- Implement threshold-based monitoring.
- Handle invalid input without terminating the program.

This project was my first practical step towards applying Python programming to engineering-related problems.

---

**Project:** Mini Project 01 — Sensor Reading Analyzer  
**Version:** 1.0  
**Status:** Completed  
**Programming Language:** Python 3  
**Project Type:** Console-based Application

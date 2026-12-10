# Mini Project 03 — Sensor Data Logger

A menu-driven Sensor Data Logger developed using Python. This project collects temperature, humidity, and pressure readings, stores them permanently in a CSV file, and performs basic statistical analysis.

It demonstrates the practical application of Python fundamentals, including file handling, lists, loops, exception handling, data conversion, and built-in statistical functions.

## 📌 Project Overview

The Sensor Data Logger allows users to record and manage sensor readings through an interactive command-line menu.

Each reading is stored along with its timestamp in a CSV file. Users can display previously saved records, view the total number of valid records, and calculate statistical information for temperature, humidity, and pressure.

Unlike the previous projects, this application uses file handling to maintain data even after the program exits.

## ✨ Features

- **Add Sensor Readings** – Collects temperature, humidity, and pressure values from the user.
- **Timestamp Generation** – Automatically records the date and time of each sensor reading.
- **CSV File Storage** – Saves sensor readings permanently in a CSV file.
- **Display Records** – Reads and displays previously saved sensor readings.
- **Record Counting** – Counts the total number of valid sensor records.
- **Average Calculation** – Calculates the average temperature, humidity, and pressure.
- **Minimum and Maximum** – Identifies the minimum and maximum values for each sensor parameter.
- **Input Validation** – Handles invalid numerical input using exception handling.
- **File Handling** – Handles missing files, empty files, blank lines, and invalid records.
- **Menu-driven Interface** – Allows users to add readings, display records, view statistics, and exit the application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| datetime module | Timestamp generation |
| os module | Checking CSV file size |
| CSV file | Persistent sensor data storage |
| VS Code | Development environment |

## 📂 Project Structure

```text
03-Sensor-Data-Logger/
│
├── main.py
├── sensor_data.csv
└── README.md
```

Note: `sensor_data.csv` is generated automatically when the first sensor reading is saved. You can include a sample CSV file in the repository or exclude it and let the application create it.

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/samruddhi81/Python-Projects.git
```

### 2. Navigate to the project folder

```bash
cd Python-Projects/03-Sensor-Data-Logger
```

### 3. Run the program

```bash
python main.py
```

No external Python packages are required.

## 🖥️ Program Menu

```text
1. Entry
2. Display
3. Sensor Statistics
4. Exit

Enter your choice:
```

## 🧪 Sample Input and Output

### Example 1: Add Sensor Reading

**Input**

```text
Enter your choice: 1

Enter temperature: 28.5
Enter humidity: 65
Enter pressure: 1013
```

**Output**

```text
Sensor data saved successfully!
```

### Example 2: Display Sensor Records

**Output**

```text
----------------------------
Date: 2026-12-10 18:00:00
Temperature: 28.5
Humidity: 65.0
Pressure: 1013.0
----------------------------

Total number of records: 1
```

### Example 3: Sensor Statistics

**Sample readings**

| Parameter | Reading 1 | Reading 2 | Reading 3 |
|---|---:|---:|---:|
| Temperature | 25 | 28 | 30 |
| Humidity | 50 | 60 | 70 |
| Pressure | 1000 | 1010 | 1020 |

**Output**

```text
----------- SENSOR STATISTICS -----------

Temperature
Average: 27.67
Minimum: 25.0
Maximum: 30.0

Humidity
Average: 60.0
Minimum: 50.0
Maximum: 70.0

Pressure
Average: 1010.0
Minimum: 1000.0
Maximum: 1020.0

-----------------------------------------
```

### Example 4: Invalid Numerical Input

**Input**

```text
Enter your choice: 1
Enter temperature: abc
```

**Output**

```text
Invalid sensor data. Please enter numbers.
```

### Example 5: Missing CSV File

**Input**

```text
Enter your choice: 2
```

**Output**

```text
File doesn't exist. Please enter sensor data first.
```

## 🧠 Python Concepts Practiced

Through this project, I practised:

- **File Handling:** Using `open()` and `with open()` to read and write persistent data.
- **File Modes:** Using append (`"a"`) and read (`"r"`) modes.
- **Lists:** Storing sensor readings for statistical calculations.
- **String Operations:** Using `split()` and `join()` to process CSV records.
- **Data Conversion:** Converting string values into floating-point numbers using `float()`.
- **Loops:** Using `while` and `for` loops for menu operations and record processing.
- **Conditional Statements:** Handling menu selections and validating records.
- **Exception Handling:** Handling `ValueError` and `FileNotFoundError`.
- **Datetime:** Generating timestamps using the `datetime` module.
- **Built-in Functions:** Using `sum()`, `min()`, `max()`, and `len()` for statistical analysis.
- **Boolean Variables:** Using a `found` flag to identify whether valid records exist.
- **Persistent Storage:** Maintaining sensor readings across multiple program executions.

## ⚠️ Limitations

- The application uses a command-line interface.
- Sensor readings are entered manually rather than collected from physical sensors.
- Data is stored in a CSV file without a database.
- Statistical analysis is limited to average, minimum, and maximum values.
- The application does not provide graphical data visualization.

## 🚀 Future Improvements

- Integrate real sensors using ESP32 or other microcontrollers.
- Use Python's built-in `csv` module for structured CSV processing.
- Add graphical visualization of sensor readings.
- Integrate SQLite for database storage.
- Develop a web-based sensor monitoring dashboard.
- Add threshold-based alerts for abnormal sensor readings.

## 📚 Learning Outcome

This project helped me understand how Python file handling can be used to build applications that maintain data beyond a single program execution.

I learned how to collect timestamped sensor readings, store them in CSV files, retrieve historical records, validate data, and perform statistical analysis.

It also provided practical experience in combining Python fundamentals to develop a small data management application, which can serve as a foundation for future IoT and embedded systems projects.
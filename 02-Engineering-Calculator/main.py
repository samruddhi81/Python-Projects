import math
def add(val1,val2):
    return val1 + val2
def sub(val1,val2):
    return val1 - val2
def mul(val1,val2):
    return val1*val2
def div(val1,val2):
    try:
        return val1/val2
    except ZeroDivisionError:
        return "Division by zero is not possible"
def mod(val1,val2):
    try:
        return val1%val2
    except ZeroDivisionError:
        return "Cannot perform modulus by zero"
def power(val1,val2):
    return val1**val2
def square_root(num):
    if num < 0:
        return "Cannot calculate square root of a negative number"
    return math.sqrt(num)
        
def calculator():
    operations = {
                1 : add,
                2 : sub,
                3 : mul,
                4 : div,
                5 : mod,
                6 : power,
                7 : square_root
            }
    op = {
        1:"Addition",
        2:"Subtraction",
        3:"Multiplication",
        4:"Division",
        5:"Modulus",
        6:"Power",
        7:"Square_root"
    }
    argument_count = {
        1: 2,
        2: 2,
        3: 2,
        4: 2,
        5: 2,
        6: 2,
        7: 1
    }
    calculation_count = 0
    history = []

    while True:
        numbers = []
        print("\n ===== Engineering Calculator ===== ")
        print("\n1.Addition \n2.Subtraction \n3.Multiplication \n4.Division \n5.Modulus \n6.Power \n7.Square root \n8.View history \n9.Exit")
        try:
            choice = int(input("Enter your choice: "))
            if choice in (1,2,3,4,5,6,7):
                print(f"You selected {op.get(choice,' invalid choice')}")
                count = argument_count[choice]
                for i in range(count):
                    num = float(input(f"Enter {i+1} number: "))
                    numbers.append(num)
            if choice in (1,2,3,4,5,6,7):
                
                result = operations[choice](*numbers)
                print("Result: ",result)
                calculation_count += 1
                records = {
                    "Calculation: ":calculation_count,
                    "Operation: ":op[choice],
                    "Numbers":numbers,
                    "Result":result
                    }
                history.append(records)
                
            elif choice == 8:
                if history:
                    print(f"\n ====== History ====== ")
                    for i in history:
                        print(i)
                else:
                    print("No operation performed yet")

            elif choice == 9:
                print("Exiting calculator...")
                break
            else:
                print("Invalid numerical choice!")
        except ValueError: 
                print("Invalid input! Please enter a valid number.")
        
    


calculator()


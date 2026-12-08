threshold=30
def get_readings():
    readings=[]
    print("Enter five sensor readings: ")
    while len(readings) < 5:
        try:
            num = float(input(f"Enter the {len(readings)+1} sensor readings: "))
            readings.append(num)
        except ValueError:
            print("Invalid input! Please enter a number.")
    print("Sensor readings: ",readings)
    return readings

def calculate_stats(readings):
    total = sum(readings)
    average = total/len(readings)
    minimum = min(readings)
    maximum = max(readings)
    return total,average,minimum,maximum

def count_above_threshold(readings,threshold):
    count = 0
    for i in readings:
        if i > threshold:
            count += 1
    return count
    

data = get_readings()
total,average,minimum,maximum = calculate_stats(data)
print("Total: ",total,"\nAverage: ",average,"\nMinimum: ",minimum,"\nMaximum: ",maximum)
print("The number of reading crossing threshold: ",count_above_threshold(data,threshold))
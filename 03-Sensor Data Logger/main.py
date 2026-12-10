
from datetime import datetime
import os

while True:
    try:
        print("\n1. Entry\n2. Display\n3. Sensor Statistics\n4. Exit\n")
        choice = int(input("Enter your choice: "))

        # Entry
        if choice == 1:
            try:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                temp = float(input("Enter temperature: "))
                humi = float(input("Enter humidity: "))
                presr = float(input("Enter pressure: "))

                data = [
                    timestamp,
                    str(temp),
                    str(humi),
                    str(presr)
                ]

                records = ",".join(data)

                with open("sensor_data.csv", "a") as csv_file:
                    csv_file.write(records + "\n")

                print("Sensor data saved successfully!")

            except ValueError:
                print("Invalid sensor data. Please enter numbers.")

        # Display
        elif choice == 2:
            try:
                found = False
                count = 0

                with open("sensor_data.csv", "r") as csv_file:
                    for line in csv_file:
                        if not line.strip():
                            continue

                        rec = line.strip().split(",")

                        if len(rec) != 4:
                            continue

                        try:
                            temp = float(rec[1])
                            humi = float(rec[2])
                            presr = float(rec[3])
                        except ValueError:
                            continue

                        found = True
                        count += 1

                        print("----------------------------")
                        print("Date:", rec[0])
                        print("Temperature:", temp)
                        print("Humidity:", humi)
                        print("Pressure:", presr)
                        print("----------------------------")

                if found:
                    print("Total number of records:", count)
                else:
                    print("No valid records found.")

            except FileNotFoundError:
                print("File doesn't exist. Please enter sensor data first.")

        # Sensor Statistics
        elif choice == 3:
            try:
                temperatures = []
                humidities = []
                pressures = []

                with open("sensor_data.csv", "r") as csv_file:
                    for line in csv_file:
                        if not line.strip():
                            continue

                        rec = line.strip().split(",")

                        if len(rec) != 4:
                            continue

                        try:
                            temp = float(rec[1])
                            humi = float(rec[2])
                            presr = float(rec[3])
                        except ValueError:
                            continue

                        temperatures.append(temp)
                        humidities.append(humi)
                        pressures.append(presr)

                if temperatures:
                    print("\n----------- SENSOR STATISTICS -----------")

                    print("\nTemperature")
                    print("Average:", sum(temperatures) / len(temperatures))
                    print("Minimum:", min(temperatures))
                    print("Maximum:", max(temperatures))

                    print("\nHumidity")
                    print("Average:", sum(humidities) / len(humidities))
                    print("Minimum:", min(humidities))
                    print("Maximum:", max(humidities))

                    print("\nPressure")
                    print("Average:", sum(pressures) / len(pressures))
                    print("Minimum:", min(pressures))
                    print("Maximum:", max(pressures))

                    print("\n-----------------------------------------")

                else:
                    print("No valid sensor records available.")

            except FileNotFoundError:
                print("File doesn't exist. Please enter sensor data first.")

        # Exit
        elif choice == 4:
            print("Exiting...")
            break

        else:
            print("Invalid choice. Select between 1 and 4.")

    except ValueError:
        print("Invalid choice. Please enter a number.")

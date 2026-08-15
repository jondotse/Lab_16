"""
Program Name: Lab16_jondotse-1.py
Author: Jonathan Dotse
Purpose: Read Ohio unemployment data from CSV file and create a 
time-series line plot showing the rate of umemployment over time.
Starter code: None
Date: August 13, 2026
"""

import matplotlib.pyplot as plt 
import csv
from datetime import datetime

# Lists to store the dates and unemployment rates
dates = []
unemployment = []

try:
    with open("OHUR.csv", "r") as file:
        csv_reader = csv.reader(file)

        
        header = next(csv_reader)
        for index, item in enumerate(header):
            print(index, item)

        # Read the data
        for row in csv_reader:
            try:
                date = datetime.strptime(row[0], "%Y-%m-%d")
                rate = float(row[1])

                dates.append(date)
                unemployment.append(rate)

            except ValueError:
                print("There was an error converting the data.")

except FileNotFoundError:
    print("OHUR.csv was not found.")

# Create the graph
plt.plot(dates, unemployment)

plt.title("Ohio Unemployment (by Month): 1976 - 2022")
plt.xlabel("Date")
plt.ylabel("Unemp")

plt.grid()
plt.tight_layout()

# Save the graph
plt.savefig("ohio_unemployment.png")

plt.show()
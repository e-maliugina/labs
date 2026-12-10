"""Program Name: Lab16-emaliugina-1.py
   Author: Elizaveta Maliugina
   Purpose: Reads the OHRU.csv file and creates a graph
   Starter Code: None
   Date: 12/09/2026"""

import csv
from datetime import datetime
import matplotlib.pyplot as plt

filename = 'OHUR.csv'
dates, rates = [], []

with open(filename, mode='r', newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    header_row = next(reader)

    for index, column_header in enumerate(header_row):
        print(f"Column {index}: {column_header}")

    for row in reader:
        if not row:
            continue
        try:
            current_date = datetime.strptime(row[0].strip(), '%Y-%m-%d')
            unemp_rate = float(row[1].strip())
        except ValueError:
            print(f"Skipping invalid data row: {row}")
        else:
            dates.append(current_date)
            rates.append(unemp_rate)

plt.style.use('seaborn-v0_8')
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(dates, rates, color='tab:blue', linewidth=1.5)

start_year = dates[0].year if dates else 1976
end_year = dates[-1].year if dates else 2022
ax.set_title(f"Ohio Unemployment (by Month): {start_year} - {end_year}", fontsize=16)
ax.set_xlabel("Date", fontsize=12)
ax.set_ylabel("Unemp Rate", fontsize=12)
fig.autofmt_xdate()

plt.savefig('ohio_unemployment.png', bbox_inches='tight')

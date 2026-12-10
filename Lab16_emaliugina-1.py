"""Program Name: Lab16-emaliugina-1.py
   Author: Elizaveta Maliugina
   Purpose: Reads the OHRU.csv file and creates a graph
   Date: 12/09/2026"""

import csv
from datetime import datetime
import matplotlib.pyplot as plt

filename = 'OHUR.csv'

with open(filename, mode='r', newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    header_row = next(reader)

    for index, column_header in enumerate(header_row):
        print(f"Column {index}: {column_header}")
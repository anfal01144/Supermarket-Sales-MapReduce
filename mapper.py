#!/usr/bin/env python

import sys
import csv

reader = csv.reader(sys.stdin)

for data in reader:
    if len(data) >= 10:
        product_line = data[5].strip()

        if product_line.lower() == "product line":
            continue

        try:
            total = float(data[9].strip())
            print("%s\t%.2f" % (product_line, total))
        except ValueError:
            continue

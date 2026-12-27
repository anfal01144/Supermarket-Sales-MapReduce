#!/usr/bin/env python
import sys

current_product = None
current_total = 0.0

for line in sys.stdin:
    line = line.strip()
    data = line.split("\t")

    if len(data) != 2:
        continue
    product_line = data[0]

    try:
        total = float(data[1])
    except ValueError:
        continue

    if current_product == product_line:
        current_total += total
    else:
        if current_product is not None:
            print("%s\t%.2f" % (current_product, current_total))

        current_product = product_line
        current_total = total
      
if current_product is not None:
    print("%s\t%.2f" % (current_product, current_total))

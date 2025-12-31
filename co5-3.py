import csv
with open("stude.csv") as f:
	csvr=csv.reader(f)
	next(csvr)
	for row in csvr:
		print(list(row))

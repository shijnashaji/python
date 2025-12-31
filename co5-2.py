filename ="text.txt"
lines_list =[]
with open(filename,"r") as file:
	for line in file:
		lines_list.append(line.strip())
print("Contents of list:")
print(lines_list)

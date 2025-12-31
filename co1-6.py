a=list(map(int,input("Enter numbers:").split()))
b=list(map(int,input("Enter numbers:").split()))
if len(a)==len(b):	
	print("list are of same length")
else:
	print("list are not of same length")
if sum(a)==sum(b):
	print("list sum are same")
else:
	print("list sum are different")
for i in a:
	if i in b:
		print(i,"is present both")
	
	

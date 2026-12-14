exp = input("Expression: ")

parts=exp.split(" ")

x=int(parts[0])
y=parts[1]
z=int(parts[2])

if y=="+":
    result = x+z
if y=="-":
    result = x-z
if y=="*":
    result = x*z
if y=="/":
    result = x/z
print(float(result))


original = list(input("Input: "))
result=[]
for i in original:
    if i not in ['a','e','i','o','u','A','E','I','O','U']:
        result.append(i)

print("Output:", "".join(result))

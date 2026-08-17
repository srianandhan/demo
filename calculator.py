def add(a, b): return a+b
def sub(a, b): return a-b
def multiply(a,b): return a*b
def divide(a, b): return a/b

print("1.add 2. subtract 3.multiply 4.divide")
chioce = int(input("enter choice: "))
x = int(input("enter the number: "))
y = int(input("enter the number: "))

if chioce == 1: 
    print(add(x, y))
elif chioce == 2: 
    print(sub(x, y))
elif chioce ==3:
    print(multiply(x, y))
elif chioce == 4:
    print(divide(x, y))
else:print('invalid chioce')
'''n=int(input("enter a number"))
s=0
i=1
while(i<=n):
    s=s+i
    i+=1
print("sum of",n,"is",s)
n=int(input("enter a number"))
s=0
i=1
while(i<=n):
    s=s+i
    i+=1
print("sum of",n,"is",s)
'''


'''n = int(input("enter a number"))
i = 1
while (i <= n):
    j = 1
print("table of {i}")
while (j <= 10):
    print("{i}*{j}={i*j}")
j = j + 1
print()
i += 1
'''

'''n = int(input("Enter the number up to n "))

i = 1

while (i <= n):
    print(f"\nMultiplication Table for {i}:")

    j = 1
    while(j <= 10):
        print(f"{i} x {j} = {i * j}")
        j += 1

    i += 1
'''

'''n=int(input("enter a value"))
s=0
while(n>=0):
    d=n%10
    s=s+d
    n=n//10
print("sum of digits",n,"is",s)
'''



'''i = 1
while i <= 10:
    if i == 3:
        i += 1
        continue
    print(i)
    i += 1
'''

'''def print_numbers():
    i = 1
    while i <= 10:
        if i == 3:
            return
        print(i)
        i += 1
print_numbers()
'''

'''num = int(input("Enter a number: "))
print("Sum is:", num + 2)
'''




'''def skip_three():
    print("=== Skip 3 using continue ===")
    i = 1
    while i <= 10:
        if i == 3:
            i += 1
            continue
        print(i)
        i += 1

def stop_at_three():
    print("\n=== Stop at 3 using return ===")
    i = 1
    while i <= 10:
        if i == 3:
            return
        print(i)
        i +=1
skip_three()
stop_at_three()
'''

'''n = int(input("Enter a number: "))

print("Even numbers in descending order:")
i = n
while i >= 1:
    if i % 2 == 0:
        print(i)
    i -= 1

print("Odd numbers in descending order:")
i = n
while i >= 1:
    if i % 2 != 0:
        print(i)
    i -= 1
'''


'''i = 1
while i <= 3:
    j = 1
    while j <= 3:
        print(i, end="")
        j += 1
    print()
    i += 1
'''


'''for i in range(1, 4):
    for j in range(3):
        print(i, end="")
    print()

'''

'''for row in range(3):
    for col in range(3):
        print(3, end="")
    print()
'''

for row in range(1, 4, +1):
    for col in range(1, row + 1):
        print(row, end="")
    print() 
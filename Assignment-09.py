'''def prime(n):
    if n < 2:
        print("Not Prime")
        return
    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            return
    print("Prime")
for i in range(5):
    num = int(input("Enter a number: "))
    prime(num)

#fibonacci numbers
def fib(n):
    a = 0
    b = 1
    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c
n = int(input("Enter number of terms: "))
fib(n)

#palindrome
def palindrome(x):
    if str(x) == str(x)[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")

x = input("Enter a number or string: ")
palindrome(x)

#Armstrong
def armstrong(n):
    s = 0
    for i in str(n):
        s += int(i) ** 3
    if s == n:
        print("Armstrong")
    else:
        print("Not Armstrong")
n = int(input("Enter a number: "))
armstrong(n)'''

#Lambda
square = lambda x: x * x
cube = lambda x: x * x * x
maxi = lambda a, b: a if a > b else b
eo = lambda x: "Even" if x % 2 == 0 else "Odd"
cf = lambda c: c * 9 / 5 + 32

x = int(input("Enter a number for square: "))
print(square(x))

x = int(input("Enter a number for cube: "))
print(cube(x))

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(maxi(a, b))

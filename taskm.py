# ===============================
# PYTHON BASIC PROGRAMS (1–50)
# Uncomment ONE section at a time to run
# ===============================

# # 1. Get user name and age
# name = input("Enter name: ")
# age = int(input("Enter age: "))
# print(name, age)

# # 2. Sum of two numbers
# a = int(input("A: "))
# b = int(input("B: "))
# print("Sum:", a + b)

# # 3. Integer to float
# n = int(input("Enter integer: "))
# print(float(n))

# # 4. Concatenate string and number
# age = 20
# print("Age is " + str(age))

# # 5. Datatypes
# a, b, c, d = 10, 2.5, "Python", True
# print(type(a), type(b), type(c), type(d))

# # 6. Arithmetic operations
# a = int(input())
# b = int(input())
# print(a+b, a-b, a*b, a/b)

# # 7. Even or Odd
# n = int(input())
# print("Even" if n % 2 == 0 else "Odd")

# # 8. Larger of two numbers
# a = int(input())
# b = int(input())
# print(a if a > b else b)

# # 9. Divisible by 3 and 5
# n = int(input())
# print("Yes" if n % 3 == 0 and n % 5 == 0 else "No")

# # 10. Increment & Decrement
# x = 5
# x += 1
# print("Increment:", x)
# x -= 1
# print("Decrement:", x)

# 11. Pass or Fail
# m = int(input())
# print("Pass" if m >= 35 else "Fail")

# # 12. Voting eligibility
# age = int(input())
# print("Eligible" if age >= 18 else "Not Eligible")

# # 13. Temperature check
# t = int(input())
# if t > 30:
#     print("Hot")
# elif t >= 15:
#     print("Normal")
# else:
#     print("Cold")

# # 14. Positive / Negative / Zero
# n = int(input())
# if n > 0:
#     print("Positive")
# elif n < 0:
#     print("Negative")
# else:
#     print("Zero")

# # 15. Simple calculator
# a = int(input())
# b = int(input())
# op = input()
# if op == "+":
#     print(a+b)
# elif op == "-":
#     print(a-b)
# elif op == "*":
#     print(a*b)
# elif op == "/":
#     print(a/b)

# # 16. Print 1 to 10
# for i in range(1, 11):
#     print(i)

# # 17. Print 10 to 1
# for i in range(10, 0, -1):
#     print(i)

# # 18. Multiplication table
# n = int(input())
# for i in range(1, 11):
#     print(n, "x", i, "=", n*i)

# # 19. Sum of first n natural numbers
# n = int(input())
# print(n * (n + 1) // 2)

# # 20. Count even numbers (1–50)
# count = 0
# for i in range(1, 51):
#     if i % 2 == 0:
#         count += 1
# print(count)

# # 21. Length of string
# s = input()
# print(len(s))

# # 22. Upper & Lower case
# s = input()
# print(s.upper())
# print(s.lower())

# # 23. Count vowels
# s = input()
# count = 0
# for ch in s.lower():
#     if ch in "aeiou":
#         count += 1
# print(count)

# # 24. Palindrome string
# s = input()
# print("Palindrome" if s == s[::-1] else "Not Palindrome")

# # 25. Tax calculator
# salary = int(input())
# if salary <= 250000:
#     tax = 0
# elif salary <= 500000:
#     tax = salary * 0.05
# else:
#     tax = salary * 0.1
# print(tax)

# # 26. Electricity bill
# units = int(input())
# if units <= 100:
#     bill = units * 1
# elif units <= 200:
#     bill = units * 2
# else:
#     bill = units * 3
# print(bill)

# # 27. Leap year
# y = int(input())
# print("Leap Year" if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0 else "Not Leap")

# # 28. Largest of three numbers
# a = int(input())
# b = int(input())
# c = int(input())
# print(max(a, b, c))

# # 29. Grade system
# m = int(input())
# if m >= 80:
#     print("A")
# elif m >= 60:
#     print("B")
# elif m >= 35:
#     print("C")
# else:
#     print("Fail")

# # 30. Factorial

# n = int(input())
# fact = 1
# for i in range(1, n+1):
#     fact *= i
# print(fact)

# 31. Fibonacci series
n = int(input())
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a+b

# 32. Prime check
n = int(input())
for i in range(2, n):
    if n % i == 0:
        print("Not Prime")
        break
else:
    print("Prime")

# 33. Prime numbers 1–100
for n in range(2, 101):
    for i in range(2, n):
        if n % i == 0:
            break
    else:
        print(n)

# 34. Count digits
n = input()
print(len(n))

# 35. Count words
s = input()
print(len(s.split()))

# 36. Character frequency
s = input()
for ch in set(s):
    print(ch, s.count(ch))

# 37. Remove spaces
# s = input()
print(s.replace(" ", ""))

# 38. Replace vowels with *
s = input()
for v in "aeiouAEIOU":
    s = s.replace(v, "*")
print(s)

# 39. Longest word
s = input()
words = s.split()
print(max(words, key=len))

# 40. Add two numbers (function)
def add(a, b):
    return a + b
print(add(3, 5))

# 41. Factorial using function
def fact(n):
    f = 1
    for i in range(1, n+1):
        f *= i
    return f
print(fact(5))

# 42. Reverse string function
def reverse(s):
    return s[::-1]
print(reverse("Python"))

# 43. Prime function
def is_prime(n):
    for i in range(2, n):
        if n % i == 0:
            return False
    return n > 1
print(is_prime(7))

# 44. Count vowels function
def count_vowels(s):
    return sum(1 for ch in s if ch in "aeiouAEIOU")
print(count_vowels("Python"))

# 45. ATM simulation
balance = 10000
while True:
    c = input("d/w/q: ")
    if c == "d":
        balance += int(input())
    elif c == "w":
        balance -= int(input())
    elif c == "q":
        break
    print(balance)

# 46. Login system
if input() == "admin" and input() == "1234":
    print("Login Success")
else:
    print("Invalid")

# 47. Menu calculator using functions
def add(a,b): return a+b
def sub(a,b): return a-b
a = int(input())
b = int(input())
ch = int(input("1.Add 2.Sub: "))
print(add(a,b) if ch == 1 else sub(a,b))

# 48. Student marks function
def result(m):
    return sum(m), sum(m)/len(m)
print(result([80, 70, 60]))

# 49. Password strength checker
pwd = input()
if len(pwd) >= 8 and any(c.isdigit() for c in pwd) and any(c in "!@#$" for c in pwd):
    print("Strong")
else:
    print("Weak")

# 50. Reverse string
s = input()
print(s[::-1])

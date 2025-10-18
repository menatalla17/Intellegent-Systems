# 4
n = int(input("Enter a number: "))
for i in range(n, 0, -1):
    if i % 2 != 0:
        print(i, end=" ")

# 5
string = input("Enter a string: ")
if string == string[::-1]:
    print("it is a palindrome")
else:
    print("it is not a palindrome")

# 6
def first_last_2_chars(s):
    if len(s) < 2:
        return ""
    return s[:2] + s[-2:]

string = "Hello World"
print(first_last_2_chars(string))

# 7
def remove_char(s, n):
    return s[:n] + s[n+1:]

string = input("Enter a string: ")
n = int(input("Enter index to remove: "))

if 0 <= n < len(string):
    print("result:", remove_char(string, n))
else:
    print("invalid index!")

# 8
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

n = int(input("Enter a number: "))
if is_prime(n):
    print(n, "is a prime number")
else:
    print(n, "is not a prime number!")
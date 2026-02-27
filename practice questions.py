# _____________________________
i = 0 
while i<10:
    print(i)
    i+=1
    # ___________________________
    i = 2
while i <= 20:
    print(i)
    i += 2
    # _________________________________
    password = input("Enter password: ")

while password != "python123":
    password = input("Wrong! Enter again: ")

print("Access Granted")
# __________________________________
num = int(input("Enter number: "))
original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")




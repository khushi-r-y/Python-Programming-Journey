n = int(input("Enter an integer: "))
# Multiple independent if statements — more than one can run.
if n > 0:
    print("Positive")
if n == 0:
    print("Zero")
if n < 0:
    print("Negative")

if n % 2 == 0:
    print("Even")
if n % 2 != 0:
    print("Odd")

if n % 3 == 0:
    print("Divisible by 3")
if n % 5 == 0:
    print("Divisible by 5")

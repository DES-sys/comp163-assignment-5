### Assignment 5.1 Number Sequence Generator ###
print("=== Challenge 1: Collatz Conjecture ===")

#Get starting number from user
current_number = int(input("Enter starting number: "))
step_count = 0 #Counter to keep track of steps

print(f"Sequence:", end=" ")
while current_number != 1:
    print(int(current_number), end=" ") #Print number in loop
    #Collatz rule:
    if current_number % 2 == 0:
        current_number /= 2
    else:
        current_number = (current_number * 3) + 1
    #Adds one to keep track of steps
    step_count += 1
#If number is one
print(1)
print(f"\nSteps: {step_count}")

### Assignment 5.2 Prime Number Checker ###
print("\n=== Challenge 2: Prime Number Checker ===")

#Gets initial value  from user
current_number = int(input("Enter a number: "))

#Prime numbers  greater  or equal   to  2
if current_number >= 2:
    print(f"Testing divisors from 2 to {current_number - 1}...")
    #Test numbers from 2 to number-1
    for prime in range(2, current_number):
        #Checks to see if number is not prime
        if current_number % prime == 0:
            print(f"{current_number} is not prime (divisible by {prime})")
            break
    #If  no  divisors is found then  the number  is prime
    else:
        print(f"{current_number} is prime!")
#Incase invalid  input
else:
    print("Input must be greater than 1")

### Assignment 5.3 Multiplication Table Grid ###
print("\n=== Challenge 3: Multiplication Table ===")

#Creates Header and  top  row
print("Multiplication Table:")
print("  ", end="") #Spacing
for product in range(1, 11):
    print(f"{product:4}", end="") #Format for alignment
print() #New  Line

#Prints Table
for row in range(1, 11):
    print(f"{row:2}", end="")
    for col in range(1, 11):
        product = row * col #Multiplys the row by column
        print(f"{product:4}", end="")  #Prints  the product
    print()  #New Line
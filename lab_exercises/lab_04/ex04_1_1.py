""" my code:
partial_sum = 0
max_value = 0
nim_value = 0
num_even = 0
num_odd = 0
num = None

while num:
    num = int(input("Write an integer:"))
    sequence = sequence + ", " + num
    print("The sum is: " + sum)
    if num > _max = 

    if num % 2 == 0:
        even += 1
    else:
        odd *= 1
    print("Even numbers count: " + even)
    print("Odd numbers count: " + odd) """



partial_sum = 0
num_odd  = 0
num_even = 0
max_value = 0
min_value = 0
number = None

number = input("Enter your first number: ")

while True:

    if number == " ":

        print("Exiting the code...")
        break

    number = int(number)
    partial_sum += number
    print("Partial sum is: " + partial_sum)

    if number > max_value:
        max_value = number
    if number < nin_value:
        min_value = number

    if number % 2 == 0:
        num_even += 1
    else:
        num_odd += 1

    print("Mximum value is: " + max_value)
    print("Minimum value is: " + min_value)
    print("Number of even numbers is: " + num_even)
    print("Number of odd numbers is: " + num_odd)
    number = input("Enter the next number: ")
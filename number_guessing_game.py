secret_number = 8
count = 0
count_limit = 3

while count < count_limit:
    number = int(input("enter a number: "))
    if number > secret_number:
        print("number is higher than the correct number!")
        count += 1
    elif number < secret_number:
        print("number is lower than the correct number!")
        count += 1
    else:
        print("correct!!")
        break



correct_pin = "1234"
balance = 10000   
attempts = 0

while attempts < 3:
    pin = input("Enter your PIN: ")

    if pin == correct_pin:
        print("PIN accepted!")

        amount = float(input("Enter withdrawal amount: Rs. "))

        if amount > balance:
            print("Insufficient balance!")

        elif (balance - amount) < 500:
            print("Minimum remaining balance should be Rs. 500")

        else:
            balance = balance - amount
            print("Withdrawal successful!")
            print("Remaining balance: Rs.", balance

    else:
        attempts += 1
        print("Incorrect PIN!")

        if attempts == 3:
            print("Maximum attempts reached. Account blocked.")

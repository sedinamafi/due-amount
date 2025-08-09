def calculate_due_amount():
    try:
        total_bill = float(input("Enter the total bill amount: "))
        paid_amount = float(input("Enter the amount paid by the customer: "))

        if paid_amount >= total_bill:
            change = paid_amount - total_bill
            print(f"The customer paid enough. Change due: ${change:.2f}")
        else:
            due_amount = total_bill - paid_amount
            print(f"The customer still owes: ${due_amount:.2f}")

    except ValueError:
        print("Invalid input. Please enter numeric values for amounts.")

calculate_due_amount()
# ATM Withdrawal System

print("------ Welcome to ATM ------")

# Step 1: Enter withdrawal amount
amount = int(input("Enter amount to withdraw: ₹"))

# Step 2: Check if amount is valid
if amount <= 0:
    print("Invalid amount!")
else:
    print("\nSelect number of notes:")

    # Step 3: User selects notes
    notes_500 = int(input("How many ₹500 notes: "))
    notes_200 = int(input("How many ₹200 notes: "))
    notes_100 = int(input("How many ₹100 notes: "))

    # Step 4: Calculate total from selected notes
    total = (notes_500 * 500) + (notes_200 * 200) + (notes_100 * 100)

    # Step 5: Validation
    if notes_500 < 0 or notes_200 < 0 or notes_100 < 0:
        print("Invalid note count! Cannot be negative.")

    elif total == amount:
        print("\nTransaction Successful ✅")
        print("You received:")
        print("₹500 notes:", notes_500)
        print("₹200 notes:", notes_200)
        print("₹100 notes:", notes_100)

    else:
        print("\nError ❌")
        print("Selected notes total ₹", total)
        print("But withdrawal amount is ₹", amount)
sender_balance = 1000
receiver_exists = False
amount = 200

initial_balance = sender_balance

try:
    sender_balance -= amount
    
    if not receiver_exists:
        raise ValueError("Target account missing")
    
    receiver_balance += amount
    print("Success")

except Exception as e:
    sender_balance = initial_balance
    print(f"Error: {e}")
    print(f"Notification: Transfer failed. Your balance is restored to {sender_balance}")
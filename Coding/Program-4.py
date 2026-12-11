print("SOCIAL ENGINEERING SIMULATION")

message = "Your bank account will be blocked. Verify your details immediately!"
print("\nSample Message:")
print(message)
print("\n1. Genuine")
print("2. Suspicious")
choice = input("Identify the message (1 or 2): ")
if choice == "2":
    print("\nCorrect! This is a suspicious message.")
    print("Never click unknown links or share passwords.")
elif choice == "1":
    print("\nIncorrect! This is a suspicious message.")
    print("Always verify the sender before responding.")
else:
    print("\nInvalid choice!")
print("\nStay Alert! Stay Safe Online!")


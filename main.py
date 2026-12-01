print("================================")
print("     EMAIL SPAM DETECTION")
print("================================")

email = input("Enter your email message: ")

if "win" in email.lower() or "prize" in email.lower():
    print("Result: SPAM EMAIL")
else:
    print("Result: NOT SPAM EMAIL")


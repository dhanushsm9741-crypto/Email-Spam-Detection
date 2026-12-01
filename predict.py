import joblib

# Load saved model
model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Get email from user
email = input("Enter your Email message: ")

# Convert email into numbers
email_data = vectorizer.transform([email])

# Predict result
prediction = model.predict(email_data)

if prediction[0] == "spam":
    print("Result: SPAM EMAIL")
else:
    print("Result: NOT SPAM (HAM)")
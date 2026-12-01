from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        email = request.form["email"]

        email_data = vectorizer.transform([email])
        prediction = model.predict(email_data)

        if prediction[0] == "spam":
            result = "SPAM EMAIL"
        else:
            result = "NOT SPAM (HAM)"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)

from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model and vectorizer
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    email = request.form["email"]
    email_vector = vectorizer.transform([email])
    result = model.predict(email_vector)[0]

    return render_template("index.html", prediction=result)

if __name__ == "__main__":
    app.run(debug=True)
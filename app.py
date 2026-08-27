from flask import Flask, render_template, request

app = Flask(__name__)


def check_password(password):

    score = 0
    suggestions = []

    # Check length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check 12 characters
    if len(password) >= 12:
        score += 1
    else:
        suggestions.append("Use 12 or more characters.")

    # Check uppercase
    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    # Check lowercase
    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    # Check number
    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add a number.")

    # Check special character
    if any(not c.isalnum() for c in password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    # Decide strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, score, suggestions


# Home page
@app.route("/", methods=["GET", "POST"])
def home():

    strength = ""
    score = 0
    suggestions = []

    if request.method == "POST":

        password = request.form.get("password", "")

        strength, score, suggestions = check_password(password)

    return render_template(
        "index.html",
        strength=strength,
        score=score,
        suggestions=suggestions
    )


# Also accept POST requests at /analyze
# This prevents the 405 error if the old HTML sends the form here.
@app.route("/analyze", methods=["POST"])
def analyze():

    password = request.form.get("password", "")

    strength, score, suggestions = check_password(password)

    return render_template(
        "index.html",
        strength=strength,
        score=score,
        suggestions=suggestions
    )


if __name__ == "__main__":
    app.run(debug=True)
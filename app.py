from flask import Flask, render_template, request

app = Flask(__name__)

weather_data = {
    "karachi": {"temp": "32°C", "condition": "Sunny"},
    "lahore": {"temp": "28°C", "condition": "Cloudy"},
    "islamabad": {"temp": "26°C", "condition": "Rainy"},
    "quetta": {"temp": "22°C", "condition": "Windy"},
}

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    if request.method == "POST":
        city = request.form["city"].lower()
        weather = weather_data.get(city, {"temp": "N/A", "condition": "City not found"})
    return render_template("index.html", weather=weather)

if __name__ == "__main__":
    app.run(debug=True)


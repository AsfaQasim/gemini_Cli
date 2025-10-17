⚙️ Installation & Setup

Follow these steps to run the project locally 👇

1️⃣ Clone the project (optional)
git clone https://github.com/your-username/weather_app.git
cd weather_app

2️⃣ Create a virtual environment (recommended)
python -m venv venv


Activate it:

Windows:

venv\Scripts\activate


Mac/Linux:

source venv/bin/activate

3️⃣ Install dependencies
pip install flask

4️⃣ Run the app
python app.py

5️⃣ Open in browser
http://127.0.0.1:5000

🧠 How It Works

1️⃣ The user enters a city name in the form.
2️⃣ Flask takes the input, checks it in a dictionary (mock weather data).
3️⃣ It returns temperature + condition if the city is found.
4️⃣ If not found, it shows “City not found.”

Example:

weather_data = {
    "karachi": {"temp": "32°C", "condition": "Sunny"},
    "lahore": {"temp": "28°C", "condition": "Cloudy"},
}

🎨 UI Design

The app uses a simple HTML form styled with CSS.

Background gradient and soft shadows for modern look.

Responsive and lightweight for browsers.

🧾 Example Usage

🧍 User input:

City: Lahore


💬 Output:

Temperature: 28°C  
Condition: Cloudy

🔮 Future Improvements

✨ Add real-time weather using OpenWeatherMap API
✨ Add error handling for invalid input
✨ Add a city image background dynamically
✨ Add “Last Updated” time display
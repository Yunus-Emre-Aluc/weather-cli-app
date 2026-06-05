# 🌤️ Weather CLI App

A simple but functional Python command-line weather application. It uses the OpenWeather API to fetch real-time weather data and stores search history in a JSON file.

---

## 🚀 Features

- 🌍 City-based weather search
- 🌡️ Current temperature (Celsius)
- 🤖 Feels-like temperature
- 💧 Humidity level
- 🌤️ Weather description (translated or raw API text)
- 💾 Saves search history to a JSON file
- 🔁 Continuous CLI menu system

---

## 🧠 Technologies Used

- Python 3
- Requests library
- OpenWeather API
- JSON data handling
- dotenv (for environment variables)

---

## 📦 Installation

### 1. Clone the project

```bash
git clone https://github.com/your-username/weather-cli-app.git
cd weather-cli-app
2. Install dependencies
pip install -r requirements.txt

🔑 API Key Setup

This project requires an OpenWeather API key.

👉 Get a free API key here:
https://openweathermap.org/api

Create a .env file in the project root:

API_KEY=your_api_key_here

▶️ Running the App

python main.py

🖥️ Usage

After starting the program:

1 - Continue
2 - Exit

If you choose 1:

Enter city name
Fetch weather data
Display results
Save data to JSON file

If you choose 2:

Exit the program

📊 Example Output

City: Istanbul
Temperature: 25.30°C
Feels Like: 26.10°C
Humidity: 60%
Condition: Clear sky

⚠️ Notes
Internet connection is required
OpenWeather API rate limits apply
Do NOT share your API key publicly
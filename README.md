# Weather realtime_info agent, Assignment 4: Weather Info Agent (Tool Calling)

Assignment 4: Weather Info Agent (Tool Calling), This project is a CLI Based **weather realtime_info agent** built with the **OpenAI Agent SDK** and **Google Gemini API** in python with [weatherapihttps://www.weatherapi.com/](https://www.weatherapi.com/) api key.

The agent is designed to answer a set of predefined math questions such as:

- " what is the weather of seoul?"
- " what is the weather of riyadh?"
- " what is the weather of karachi?"

---

## 🚀 Setup Instructions

1. **Clone the repository** (or copy the Python file into your project folder).

2. **Install dependencies:**
   ```bash
   pip install openai-agents python-dotenv

Create a .env file in your project directory:
```
GEMINI_API_KEY=your_api_key_here
WEATHER_API_KEY=your_api_key_here
```

You can obtain your API key from Google AI Studio
.

2. **Run the chatbot:**
   ```bash
   uv run main.py

## 📝 Example Interaction

Below is a test run of the chatbot

welcome i am weather info agent, what can i help you, Note:please specify city: what is the weather of seoul

You: what is the weather of seoul
Bot: Seoul, , South Korea, lastUpdated:2025-08-21 19:30: 29.2°C, 84.6°f, Sunny Cloud:0, humidity:84, wind_speed:10.4
# 🏋️ FitCoach AI — Indian Fitness & Diet Coach

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
  <img src="https://img.shields.io/badge/Groq_API-F55036?style=for-the-badge&logo=groq&logoColor=white"/>
  <img src="https://img.shields.io/badge/Llama_3.3_70B-6B57FF?style=for-the-badge&logo=meta&logoColor=white"/>
  <img src="https://img.shields.io/badge/Deployed-Live-28a745?style=for-the-badge"/>
</p>

<p align="center">
  An AI-powered conversational fitness and diet coach, specialized for Indian users — featuring personalized meal plans, workout routines, BMI/TDEE tracking, and real-time streaming chat.
</p>

<p align="center">
  <a href="https://prabalgautam05-fitness-coach.streamlit.app"><strong>🚀 Live Demo →</strong></a>
  &nbsp;&nbsp;|&nbsp;&nbsp;
  <a href="https://github.com/prabalgautam05/fitness-coach"><strong>📂 GitHub Repo →</strong></a>
</p>

---

## 📸 Preview

> Fill in your profile → Ask anything → Get personalized Indian fitness advice instantly.

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 Streaming Chat | Responses appear word-by-word, like ChatGPT |
| 🍱 Indian Meal Plans | Dal, roti, sabzi, paneer, rice & more with calorie counts |
| 🏋️ Workout Plans | Home & gym alternatives with sets/reps guidance |
| 📊 BMI + TDEE Calculator | Live health stats in the sidebar |
| 🎭 3 Coaching Tones | Strict Coach / Friendly Motivator / Balanced |
| ⚙️ Settings Modal | Switch model, temperature, and response length on the fly |
| 🗑️ Clear Chat | With confirmation dialog to avoid accidental resets |
| 📤 Export Chat | Download your full conversation as a `.txt` file |
| 👤 User Profile | Personalized advice based on your stats and fitness goals |

---

## 🧠 Tech Stack

| Layer | Technology |
|---|---|
| Language Model | Llama 3.3 70B (via Groq API) |
| Inference Engine | Groq — ~394 tokens/sec |
| Frontend / UI | Streamlit |
| Backend | Python 3.10+ |
| Deployment | Streamlit Community Cloud |
| Version Control | GitHub |

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/prabalgautam05/fitness-coach.git
cd fitness-coach
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set your Groq API key

```bash
cp .env.example .env
# Open .env and replace with your actual key:
# GROQ_API_KEY=your_actual_key_here
```

> 🔑 Get your **free** API key at: [console.groq.com/keys](https://console.groq.com/keys)

### 5. Run the app

```bash
streamlit run app.py
```

Open your browser at: **http://localhost:8501**

---

## 📁 Project Structure

```
fitness-coach/
├── app.py                  # Streamlit UI & main chat loop
├── chatbot.py              # Groq API integration + conversation history
├── config.py               # Settings, models, tone prompts
├── utils.py                # BMI, TDEE, export helpers
├── prompts/
│   └── system_prompt.txt   # FitCoach AI persona & instructions
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## ☁️ Deployment (Streamlit Cloud)

This app is deployed for free on **Streamlit Community Cloud**.

To deploy your own fork:
1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your repo
3. Set `GROQ_API_KEY` under **App Settings → Secrets**
4. Done — your live URL is ready instantly

---

## 💡 Usage Tips

1. **Fill your profile** in the left sidebar first — the bot uses your age, weight, goal, and activity level to personalize all responses
2. **Try asking:**
   - *"Give me a 7-day vegetarian meal plan for weight loss"*
   - *"I want to build muscle at home with no gym equipment"*
   - *"What should I eat post-workout? I'm non-vegetarian"*
   - *"Create a beginner workout plan for 30 minutes daily"*
3. **Switch coaching tones** anytime from the sidebar — no restart needed
4. **Export your chat** after a session to save your personalised plan

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<p align="center">Made with ❤️ by <a href="https://github.com/prabalgautam05">Prabal Gautam</a></p>
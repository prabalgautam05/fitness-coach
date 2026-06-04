# 🏋️ FitCoach AI — Indian Fitness & Diet Coach

A conversational AI-powered fitness and diet coach built with **Groq API (Llama 3.3 70B)** and **Streamlit**.
Specialized in Indian meal plans, home/gym workouts, and personalized health advice.

---

## ✨ Features

- 💬 **Streaming chat** — responses appear word-by-word like ChatGPT
- 🍱 **Indian meal plans** — dal, roti, sabzi, paneer, rice, and more with calorie counts
- 🏋️ **Workout plans** — home & gym alternatives with sets/reps
- 📊 **BMI + TDEE calculator** — live stats in the sidebar
- 🎭 **3 coaching tones** — Strict Coach, Friendly Motivator, Balanced
- ⚙️ **Settings modal** — switch model, temperature, response length
- 🗑️ **Clear chat** — with confirmation dialog
- 📤 **Export chat** — download full conversation as .txt
- 👤 **User profile** — personalized advice based on your stats & goals

---

## 🚀 Setup & Run

### 1. Clone / Download the project
```bash
cd fitness_coach
```

### 2. Create virtual environment (recommended)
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
# Edit .env and replace: GROQ_API_KEY=your_actual_key_here
```
Get your free API key at: https://console.groq.com/keys

### 5. Run the app
```bash
streamlit run app.py
```

Open your browser at: **http://localhost:8501**

---

## 📁 Project Structure

```
fitness_coach/
├── app.py                  # Streamlit UI & main chat loop
├── chatbot.py              # Groq API + conversation history
├── config.py               # Settings, models, tone prompts
├── utils.py                # BMI, TDEE, export helpers
├── prompts/
│   └── system_prompt.txt   # FitCoach AI persona & instructions
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## 🧠 Model Used

**`llama-3.3-70b-versatile`** — Groq's recommended flagship model
- 70B parameters | 128K context | RLHF fine-tuned
- ~394 tokens/second on Groq hardware
- Best balance of speed, cost, and quality

---

## 💡 Usage Tips

1. **Fill your profile** in the left sidebar first — the bot uses it to personalize all advice
2. **Try asking:**
   - *"Give me a 7-day vegetarian meal plan for weight loss"*
   - *"I want to build muscle at home, no gym equipment"*
   - *"What should I eat after a workout? I'm non-vegetarian"*
   - *"Create a beginner workout plan for 30 minutes daily"*
3. **Switch tones** anytime from the sidebar — no need to restart
4. **Export your chat** after a good session to save your plan
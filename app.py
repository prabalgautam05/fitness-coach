import streamlit as st
from chatbot import FitCoachBot
from config import (
    APP_TITLE, APP_SUBTITLE,
    AVAILABLE_MODELS, DEFAULT_MODEL,
    TONE_OPTIONS, DEFAULT_TEMPERATURE, DEFAULT_MAX_TOKENS,
)
from utils import (
    calculate_bmi, calculate_bmr, calculate_tdee,
    build_user_profile_summary, export_chat_to_text,
)

# ─────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FitCoach AI",
    page_icon="🏋️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    /* Main background */
    .stApp {
        background: linear-gradient(135deg, #0d1117 0%, #111827 50%, #0d1f0f 100%);
        color: #e2e8f0;
    }

    /* Header */
    .fitcoach-header {
        background: linear-gradient(90deg, #16a34a, #15803d);
        border-radius: 16px;
        padding: 20px 28px;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 4px 24px rgba(22, 163, 74, 0.3);
    }
    .fitcoach-header h1 {
        font-family: 'Syne', sans-serif;
        font-weight: 800;
        font-size: 2rem;
        margin: 0;
        color: white;
        letter-spacing: -0.5px;
    }
    .fitcoach-header p {
        margin: 4px 0 0;
        font-size: 0.9rem;
        color: rgba(255,255,255,0.8);
    }

    /* Chat messages */
    .user-msg {
        background: linear-gradient(135deg, #1d4ed8, #1e40af);
        color: white;
        padding: 14px 18px;
        border-radius: 18px 18px 4px 18px;
        margin: 8px 0 8px 20%;
        font-size: 0.95rem;
        line-height: 1.6;
        box-shadow: 0 2px 12px rgba(29, 78, 216, 0.3);
    }
    .bot-msg {
        background: #1e2d1e;
        border: 1px solid #166534;
        color: #d1fae5;
        padding: 14px 18px;
        border-radius: 18px 18px 18px 4px;
        margin: 8px 20% 8px 0;
        font-size: 0.95rem;
        line-height: 1.6;
        box-shadow: 0 2px 12px rgba(0,0,0,0.3);
    }
    .msg-label {
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-bottom: 6px;
        opacity: 0.65;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: #111827 !important;
        border-right: 1px solid #1f2937;
    }
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #16a34a;
        font-family: 'Syne', sans-serif;
        font-size: 0.85rem;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-top: 20px;
    }

    /* BMI display */
    .bmi-card {
        background: #1a2e1a;
        border: 1px solid #166534;
        border-radius: 12px;
        padding: 14px;
        text-align: center;
        margin: 10px 0;
    }
    .bmi-value {
        font-family: 'Syne', sans-serif;
        font-size: 2.2rem;
        font-weight: 800;
        color: #4ade80;
    }
    .bmi-category {
        font-size: 0.85rem;
        color: #86efac;
        margin-top: 2px;
    }
    .tdee-card {
        background: #1a2435;
        border: 1px solid #1d4ed8;
        border-radius: 12px;
        padding: 14px;
        text-align: center;
        margin: 10px 0;
    }
    .tdee-value {
        font-family: 'Syne', sans-serif;
        font-size: 1.8rem;
        font-weight: 800;
        color: #60a5fa;
    }
    .tdee-label {
        font-size: 0.78rem;
        color: #93c5fd;
        margin-top: 2px;
    }

    /* Input area */
    .stChatInput > div {
        background: #1f2937 !important;
        border: 1px solid #374151 !important;
        border-radius: 12px !important;
    }
    .stChatInput input {
        color: #e2e8f0 !important;
    }

    /* Buttons */
    .stButton > button {
        background: #16a34a !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        font-family: 'DM Sans', sans-serif !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
    }
    .stButton > button:hover {
        background: #15803d !important;
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(22,163,74,0.4) !important;
    }

    /* Selectbox & inputs dark */
    .stSelectbox > div > div,
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: #1f2937 !important;
        color: #e2e8f0 !important;
        border-color: #374151 !important;
    }

    /* Dividers */
    hr { border-color: #1f2937 !important; }

    /* Expander */
    .streamlit-expanderHeader {
        background: #1f2937 !important;
        color: #e2e8f0 !important;
        border-radius: 8px !important;
    }

    /* Welcome box */
    .welcome-box {
        background: linear-gradient(135deg, #1a2e1a, #0d2010);
        border: 1px solid #16a34a;
        border-radius: 16px;
        padding: 24px 28px;
        margin: 16px 0;
    }
    .welcome-box h3 {
        font-family: 'Syne', sans-serif;
        color: #4ade80;
        font-size: 1.1rem;
        margin-bottom: 12px;
    }
    .welcome-box ul {
        color: #86efac;
        font-size: 0.92rem;
        line-height: 2;
    }

    /* Tone badge */
    .tone-badge {
        display: inline-block;
        padding: 3px 10px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 600;
        background: #16a34a22;
        border: 1px solid #16a34a;
        color: #4ade80;
    }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────────────────────
def init_session():
    if "bot" not in st.session_state:
        st.session_state.bot = None
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []
    if "tone_key" not in st.session_state:
        st.session_state.tone_key = "balanced"
    if "model_key" not in st.session_state:
        st.session_state.model_key = DEFAULT_MODEL
    if "confirm_clear" not in st.session_state:
        st.session_state.confirm_clear = False
    if "show_settings" not in st.session_state:
        st.session_state.show_settings = False
    if "profile" not in st.session_state:
        st.session_state.profile = {}


init_session()


def get_or_create_bot() -> FitCoachBot:
    if st.session_state.bot is None:
        st.session_state.bot = FitCoachBot(
            model=st.session_state.model_key,
            tone=st.session_state.tone_key,
        )
    return st.session_state.bot


# ─────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 10px 0 20px;">
        <div style="font-size:2.5rem;">🏋️</div>
        <div style="font-family:'Syne',sans-serif; font-weight:800;
                    color:#4ade80; font-size:1.2rem;">FitCoach AI</div>
        <div style="color:#6b7280; font-size:0.78rem;">Powered by Groq + Llama 3.3</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Coaching Tone ──────────────────────────────────────
    st.markdown("### 🎭 Coaching Tone")
    tone_label = st.selectbox(
        "Choose your coach style",
        options=list(TONE_OPTIONS.keys()),
        label_visibility="collapsed",
    )
    selected_tone = TONE_OPTIONS[tone_label]
    if selected_tone != st.session_state.tone_key:
        st.session_state.tone_key = selected_tone
        if st.session_state.bot:
            st.session_state.bot.update_settings(tone=selected_tone)

    st.divider()

    # ── User Profile ───────────────────────────────────────
    st.markdown("### 👤 Your Profile")

    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Name", placeholder="Rahul", key="inp_name")
        age = st.number_input("Age", min_value=10,
                              max_value=100, value=25, key="inp_age")
    with col2:
        gender = st.selectbox(
            "Gender", ["Male", "Female", "Other"], key="inp_gender")
        weight = st.number_input("Weight (kg)", min_value=20.0,
                                 max_value=300.0, value=70.0, step=0.5, key="inp_weight")

    height = st.number_input("Height (cm)", min_value=100.0,
                             max_value=250.0, value=170.0, step=0.5, key="inp_height")

    goal = st.selectbox(
        "Fitness Goal",
        ["Weight Loss", "Muscle Gain", "Maintain Weight", "Improve Endurance",
         "Improve Flexibility", "General Fitness"],
        key="inp_goal",
    )

    diet = st.selectbox(
        "Diet Preference",
        ["Vegetarian", "Non-Vegetarian", "Vegan", "Eggetarian",
         "Jain", "Keto", "No restriction"],
        key="inp_diet",
    )

    activity = st.selectbox(
        "Activity Level",
        ["Sedentary (desk job, no exercise)",
         "Lightly active (1–3 days/week)",
         "Moderately active (3–5 days/week)",
         "Very active (6–7 days/week)",
         "Extra active (athlete / physical job)"],
        key="inp_activity",
    )

    allergies = st.text_input(
        "Allergies / Restrictions",
        placeholder="e.g. lactose intolerant, no nuts",
        key="inp_allergies",
    )

    st.divider()

    # ── BMI & TDEE Calculator ──────────────────────────────
    st.markdown("### 📊 Your Stats")

    bmi_val, bmi_cat, bmi_emoji = calculate_bmi(weight, height)
    if bmi_val > 0:
        st.markdown(f"""
        <div class="bmi-card">
            <div class="bmi-value">{bmi_val} {bmi_emoji}</div>
            <div class="bmi-category">BMI · {bmi_cat}</div>
        </div>
        """, unsafe_allow_html=True)

    if age and weight and height and gender:
        bmr = calculate_bmr(weight, height, int(age), gender)
        tdee = calculate_tdee(bmr, activity)
        st.markdown(f"""
        <div class="tdee-card">
            <div class="tdee-value">{tdee} kcal</div>
            <div class="tdee-label">Daily Calorie Needs (TDEE)</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        tdee = None

    # Save profile to session
    st.session_state.profile = {
        "name":      name,
        "age":       age,
        "gender":    gender,
        "weight":    weight,
        "height":    height,
        "goal":      goal,
        "diet":      diet,
        "activity":  activity,
        "allergies": allergies,
        "tdee":      tdee,
    }

    st.divider()

    # ── Action Buttons ─────────────────────────────────────
    st.markdown("### ⚙️ Controls")

    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("⚙️ Settings", use_container_width=True):
            st.session_state.show_settings = not st.session_state.show_settings
    with col_b:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.confirm_clear = True

    # Export button
    if st.session_state.chat_messages:
        export_text = export_chat_to_text(st.session_state.chat_messages)
        st.download_button(
            label="📤 Export Chat",
            data=export_text,
            file_name="fitcoach_chat.txt",
            mime="text/plain",
            use_container_width=True,
        )


# ─────────────────────────────────────────────────────────────
# SETTINGS MODAL (expander style)
# ─────────────────────────────────────────────────────────────
if st.session_state.show_settings:
    with st.expander("⚙️ Settings", expanded=True):
        st.markdown("**Model Selection**")
        model_choice = st.selectbox(
            "Groq Model",
            options=list(AVAILABLE_MODELS.keys()),
            format_func=lambda k: AVAILABLE_MODELS[k],
            index=list(AVAILABLE_MODELS.keys()).index(
                st.session_state.model_key),
        )

        col_t, col_m = st.columns(2)
        with col_t:
            temperature = st.slider(
                "Temperature (creativity)",
                min_value=0.0, max_value=1.0,
                value=DEFAULT_TEMPERATURE, step=0.05,
            )
        with col_m:
            max_tokens = st.slider(
                "Max Tokens (response length)",
                min_value=256, max_value=2048,
                value=DEFAULT_MAX_TOKENS, step=128,
            )

        col_s1, col_s2 = st.columns(2)
        with col_s1:
            if st.button("✅ Apply Settings"):
                st.session_state.model_key = model_choice
                st.session_state["temperature"] = temperature
                st.session_state["max_tokens"] = max_tokens
                if st.session_state.bot:
                    st.session_state.bot.update_settings(model=model_choice)
                st.session_state.show_settings = False
                st.success("Settings applied!")
                st.rerun()
        with col_s2:
            if st.button("❌ Cancel"):
                st.session_state.show_settings = False
                st.rerun()


# ─────────────────────────────────────────────────────────────
# CLEAR CHAT CONFIRMATION MODAL
# ─────────────────────────────────────────────────────────────
if st.session_state.confirm_clear:
    with st.container():
        st.warning(
            "⚠️ **Are you sure?** This will clear your entire conversation history.")
        col_y, col_n = st.columns(2)
        with col_y:
            if st.button("✅ Yes, Clear"):
                st.session_state.chat_messages = []
                if st.session_state.bot:
                    st.session_state.bot.reset()
                st.session_state.confirm_clear = False
                st.rerun()
        with col_n:
            if st.button("❌ No, Keep It"):
                st.session_state.confirm_clear = False
                st.rerun()


# ─────────────────────────────────────────────────────────────
# MAIN HEADER
# ─────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="fitcoach-header">
    <div>
        <h1>🏋️ FitCoach AI</h1>
        <p>Your Personal Indian Fitness & Diet Coach &nbsp;·&nbsp;
           Powered by Groq + Llama 3.3 70B</p>
    </div>
    <div style="text-align:right;">
        <div style="font-size:0.75rem; color:rgba(255,255,255,0.6);">Current tone</div>
        <div class="tone-badge">{tone_label}</div>
    </div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# WELCOME MESSAGE (shown when chat is empty)
# ─────────────────────────────────────────────────────────────
if not st.session_state.chat_messages:
    user_name = st.session_state.profile.get("name", "")
    greeting = f"Hey {user_name}! 👋" if user_name else "Hey there! 👋"

    st.markdown(f"""
    <div class="welcome-box">
        <h3>{greeting} I'm FitCoach AI 💪</h3>
        <p style="color:#86efac; font-size:0.9rem; margin-bottom:12px;">
            I'm your personal Indian fitness and diet coach. Here's what I can help you with:
        </p>
        <ul>
            <li>🎯 Personalized workout plans (home & gym)</li>
            <li>🍱 Indian meal plans with calorie counts (dal, roti, sabzi & more)</li>
            <li>📉 Weight loss & 💪 muscle gain strategies</li>
            <li>💧 Hydration, sleep & recovery tips</li>
            <li>🧘 Yoga & flexibility routines</li>
            <li>📊 Progress tracking & motivation</li>
        </ul>
        <p style="color:#6b7280; font-size:0.82rem; margin-top:12px;">
            💡 <em>Tip: Fill in your profile on the left sidebar for fully personalized advice.</em>
        </p>
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# CHAT HISTORY DISPLAY
# ─────────────────────────────────────────────────────────────
for msg in st.session_state.chat_messages:
    if msg["role"] == "user":
        st.markdown(f"""
        <div class="user-msg">
            <div class="msg-label">You</div>
            {msg["content"]}
        </div>
        """, unsafe_allow_html=True)
    else:
        # Use st.markdown inside container for proper markdown rendering
        with st.container():
            st.markdown(f'<div class="msg-label" style="color:#6b7280; font-size:0.72rem; '
                        f'letter-spacing:1px; text-transform:uppercase; margin-bottom:4px;">'
                        f'FitCoach AI</div>', unsafe_allow_html=True)
            st.markdown(
                f'<div class="bot-msg">{msg["content"]}</div>',
                unsafe_allow_html=True
            )


# ─────────────────────────────────────────────────────────────
# CHAT INPUT
# ─────────────────────────────────────────────────────────────
user_input = st.chat_input(
    "Ask me anything about fitness, workouts, or Indian diet...")

if user_input and user_input.strip():
    # Append user message to display
    st.session_state.chat_messages.append({
        "role": "user",
        "content": user_input.strip(),
    })

    # Show user message immediately
    st.markdown(f"""
    <div class="user-msg">
        <div class="msg-label">You</div>
        {user_input.strip()}
    </div>
    """, unsafe_allow_html=True)

    # Build user profile context
    profile_summary = build_user_profile_summary(st.session_state.profile)

    # Get bot and stream response
    bot = get_or_create_bot()
    bot.update_settings(
        model=st.session_state.model_key,
        tone=st.session_state.tone_key,
    )

    temp = st.session_state.get("temperature", 0.7)
    max_tok = st.session_state.get("max_tokens",  DEFAULT_MAX_TOKENS)

    st.markdown(
        '<div class="msg-label" style="color:#6b7280; font-size:0.72rem; '
        'letter-spacing:1px; text-transform:uppercase; margin-bottom:4px;">'
        'FitCoach AI</div>',
        unsafe_allow_html=True,
    )

    # Stream the response
    with st.chat_message("assistant", avatar="🏋️"):
        response_text = st.write_stream(
            bot.chat(
                user_message=user_input.strip(),
                user_profile_summary=profile_summary,
                max_tokens=max_tok,
                temperature=temp,
                stream=True,
            )
        )

    # Save bot response to display history
    st.session_state.chat_messages.append({
        "role": "assistant",
        "content": response_text,
    })

    st.rerun()

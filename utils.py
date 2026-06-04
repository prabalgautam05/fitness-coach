def calculate_bmi(weight_kg: float, height_cm: float) -> tuple[float, str, str]:
    """
    Returns (bmi_value, category, emoji)
    """
    if height_cm <= 0 or weight_kg <= 0:
        return 0.0, "Invalid input", "❓"

    height_m = height_cm / 100
    bmi = round(weight_kg / (height_m ** 2), 1)

    if bmi < 18.5:
        return bmi, "Underweight", "⚠️"
    elif 18.5 <= bmi < 25.0:
        return bmi, "Normal weight", "✅"
    elif 25.0 <= bmi < 30.0:
        return bmi, "Overweight", "🟡"
    else:
        return bmi, "Obese", "🔴"


def calculate_bmr(weight_kg: float, height_cm: float, age: int, gender: str) -> int:
    """
    Mifflin-St Jeor BMR formula.
    Returns estimated Basal Metabolic Rate in kcal/day.
    """
    if gender.lower() == "male":
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    return int(bmr)


def calculate_tdee(bmr: int, activity_level: str) -> int:
    """
    Total Daily Energy Expenditure based on activity level.
    """
    multipliers = {
        "Sedentary (desk job, no exercise)":       1.2,
        "Lightly active (1–3 days/week)":          1.375,
        "Moderately active (3–5 days/week)":       1.55,
        "Very active (6–7 days/week)":             1.725,
        "Extra active (athlete / physical job)":   1.9,
    }
    multiplier = multipliers.get(activity_level, 1.2)
    return int(bmr * multiplier)


def build_user_profile_summary(profile: dict) -> str:
    """
    Converts sidebar profile dict into a readable string
    to inject into the system prompt.
    """
    lines = ["## User Profile (use this to personalize all advice):"]

    if profile.get("name"):
        lines.append(f"- Name: {profile['name']}")
    if profile.get("age"):
        lines.append(f"- Age: {profile['age']} years")
    if profile.get("gender"):
        lines.append(f"- Gender: {profile['gender']}")
    if profile.get("weight"):
        lines.append(f"- Weight: {profile['weight']} kg")
    if profile.get("height"):
        lines.append(f"- Height: {profile['height']} cm")
    if profile.get("goal"):
        lines.append(f"- Fitness Goal: {profile['goal']}")
    if profile.get("diet"):
        lines.append(f"- Diet Preference: {profile['diet']}")
    if profile.get("activity"):
        lines.append(f"- Activity Level: {profile['activity']}")
    if profile.get("allergies"):
        lines.append(f"- Allergies / Restrictions: {profile['allergies']}")
    if profile.get("tdee"):
        lines.append(
            f"- Estimated Daily Calorie Needs (TDEE): {profile['tdee']} kcal")

    return "\n".join(lines)


def export_chat_to_text(messages: list) -> str:
    """
    Converts chat history list into a plain text export string.
    """
    lines = ["=" * 50, "FitCoach AI — Chat Export", "=" * 50, ""]
    for msg in messages:
        role = "You" if msg["role"] == "user" else "FitCoach AI"
        lines.append(f"[{role}]")
        lines.append(msg["content"])
        lines.append("")
    return "\n".join(lines)

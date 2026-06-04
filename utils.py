from typing import Tuple


def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    height_m = height_cm / 100
    return weight_kg / (height_m * height_m)


def estimate_tdee(weight_kg: float, height_cm: float, age: int, activity_factor: float) -> float:
    bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    return bmr * activity_factor


def export_conversation(conversation: list, file_path: str) -> None:
    with open(file_path, "w", encoding="utf-8") as file:
        for turn in conversation:
            file.write(f"You: {turn['user']}\n")
            file.write(f"Coach: {turn['assistant']}\n\n")

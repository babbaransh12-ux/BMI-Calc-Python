"""
calculator.py
Calculates BMI, BMR, TDEE, Body Fat %, Ideal Weight range, and handles unit conversions.
"""

def lbs_to_kg(lbs: float) -> float:
    return lbs * 0.45359237

def kg_to_lbs(kg: float) -> float:
    return kg / 0.45359237

def inches_to_cm(inches: float) -> float:
    return inches * 2.54

def cm_to_inches(cm: float) -> float:
    return cm / 2.54

def feet_inches_to_cm(feet: int, inches: float) -> float:
    total_inches = (feet * 12) + inches
    return inches_to_cm(total_inches)

def cm_to_feet_inches(cm: float) -> tuple[int, float]:
    total_inches = cm_to_inches(cm)
    feet = int(total_inches // 12)
    inches = total_inches % 12
    return feet, round(inches, 1)

def calculate_bmi(weight_kg: float, height_cm: float) -> float:
    if height_cm <= 0 or weight_kg <= 0:
        return 0.0
    height_m = height_cm / 100.0
    return weight_kg / (height_m ** 2)

def get_bmi_category(bmi: float) -> dict:
    if bmi < 18.5:
        return {
            "name": "Underweight",
            "color": "#38bdf8",  # Light blue
            "advice": [
                "Focus on nutrient-dense foods (nuts, seeds, lean meats, whole grains).",
                "Try eating smaller, more frequent meals throughout the day.",
                "Incorporate strength training to build muscle mass safely.",
                "Consult a nutritionist or doctor to rule out underlying health issues."
            ],
            "index": 0
        }
    elif bmi < 25.0:
        return {
            "name": "Normal Weight",
            "color": "#4ade80",  # Green
            "advice": [
                "Great job! Maintain your current balanced diet and exercise routine.",
                "Aim for at least 150 minutes of moderate aerobic activity weekly.",
                "Incorporate strength training exercises at least twice a week.",
                "Stay hydrated and ensure you get 7-9 hours of quality sleep nightly."
            ],
            "index": 1
        }
    elif bmi < 30.0:
        return {
            "name": "Overweight",
            "color": "#facc15",  # Yellow
            "advice": [
                "Consider moderate portion control and tracking your daily caloric intake.",
                "Increase daily physical activity (brisk walking, cycling, or swimming).",
                "Limit processed foods, sugars, and high-calorie beverages.",
                "Focus on high-fiber foods to stay full longer and support digestion."
            ],
            "index": 2
        }
    elif bmi < 35.0:
        return {
            "name": "Obese Class I",
            "color": "#fb923c",  # Light orange
            "advice": [
                "Create a sustainable caloric deficit by reducing portion sizes.",
                "Start with low-impact exercises (walking, water aerobics) to protect joints.",
                "Consult with a healthcare provider for a structured weight loss plan.",
                "Track physical activity and dietary habits to build long-term consistency."
            ],
            "index": 3
        }
    elif bmi < 40.0:
        return {
            "name": "Obese Class II",
            "color": "#f97316",  # Dark orange
            "advice": [
                "Seek guidance from a physician or registered dietitian for specialized care.",
                "Focus on cardiovascular exercises combined with calorie tracking.",
                "Evaluate and manage stress levels, which heavily impact weight.",
                "Set realistic, small weekly goals (e.g., losing 1-2 lbs per week)."
            ],
            "index": 4
        }
    else:
        return {
            "name": "Obese Class III",
            "color": "#f87171",  # Red
            "advice": [
                "Consult medical professionals to evaluate potential therapeutic interventions.",
                "Engage in medically supervised lifestyle and nutrition changes.",
                "Monitor for related health conditions like high blood pressure or diabetes.",
                "Prioritize joint-safe movements and physical therapy if needed."
            ],
            "index": 5
        }

def calculate_ideal_weight(height_cm: float) -> tuple[float, float]:
    if height_cm <= 0:
        return 0.0, 0.0
    height_m = height_cm / 100.0
    min_weight = 18.5 * (height_m ** 2)
    max_weight = 24.9 * (height_m ** 2)
    return round(min_weight, 1), round(max_weight, 1)

def calculate_body_fat(bmi: float, age: int, gender: str) -> float:
    """
    Estimates Body Fat percentage using the Adult Body Fat formula (Deurenberg et al.):
    Body Fat % = (1.20 * BMI) + (0.23 * Age) - (10.8 * gender_factor) - 5.4
    where gender_factor is 1 for male and 0 for female.
    """
    if bmi <= 0 or age <= 0:
        return 0.0
    
    gender_factor = 1.0 if gender.lower() == "male" else 0.0
    body_fat = (1.20 * bmi) + (0.23 * age) - (10.8 * gender_factor) - 5.4
    return max(2.0, round(body_fat, 1))

def calculate_bmr(weight_kg: float, height_cm: float, age: int, gender: str) -> float:
    """
    Calculates BMR using the Mifflin-St Jeor Equation:
    Men: BMR = 10 * weight (kg) + 6.25 * height (cm) - 5 * age (y) + 5
    Women: BMR = 10 * weight (kg) + 6.25 * height (cm) - 5 * age (y) - 161
    """
    if weight_kg <= 0 or height_cm <= 0 or age <= 0:
        return 0.0
    
    gender_offset = 5.0 if gender.lower() == "male" else -161.0
    bmr = (10.0 * weight_kg) + (6.25 * height_cm) - (5.0 * age) + gender_offset
    return max(0.0, round(bmr, 1))

def calculate_tdee(bmr: float, activity_level: str) -> float:
    """
    Activity Levels:
    - Sedentary: BMR * 1.2
    - Lightly Active: BMR * 1.375
    - Moderately Active: BMR * 1.55
    - Very Active: BMR * 1.725
    - Extremely Active: BMR * 1.9
    """
    factors = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725,
        "extreme": 1.9
    }
    factor = factors.get(activity_level.lower(), 1.2)
    return round(bmr * factor, 1)

from django.shortcuts import render
from django.contrib.auth.models import User
from .models import HealthRecord

def calculate_bmi(weight, height):
    height_m = height / 100
    bmi = weight / (height_m ** 2)
    return round(bmi, 2)

def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def get_diet_plan(category):
    if category == "Underweight":
        return "High-calorie diet with proteins, milk, nuts, rice."
    elif category == "Normal":
        return "Balanced diet with fruits, vegetables, and proteins."
    elif category == "Overweight":
        return "Low-calorie, high-fiber diet with fruits and vegetables."
    else:
        return "Strict calorie-controlled diet with medical advice."

def bmi_form(request):
    if request.method == "POST":
        age = int(request.POST.get("age"))
        gender = request.POST.get("gender")
        height = float(request.POST.get("height"))
        weight = float(request.POST.get("weight"))

        bmi = calculate_bmi(weight, height)
        category = get_bmi_category(bmi)
        diet = get_diet_plan(category)

        user = None

        HealthRecord.objects.create(
            user=user,
            age=age,
            gender=gender,
            height=height,
            weight=weight,
            bmi=bmi,
            category=category,
            diet_plan=diet
        )

        return render(request, "health/result.html", {
            "bmi": bmi,
            "category": category,
            "diet": diet
        })

    return render(request, "health/form.html")

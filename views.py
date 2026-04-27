from django.shortcuts import render, redirect
from django.contrib import messages
from django.templatetags.static import static
from .models import AdmissionApplication, Gallery, Contact


# Home page
def home(request):
    return render(request, "core/home.html")


# About page
def about(request):
    return render(request, "core/about.html")


# Admission page
def admission(request):
    if request.method == "POST":
        AdmissionApplication.objects.create(
            student_name=request.POST.get("student_name"),
            parent_name=request.POST.get("parents_name"),
            phone=request.POST.get("phone"),
            email=request.POST.get("email"),
            address=request.POST.get("address"),
            dob=request.POST.get("date_of_birth"),
            applied_class=request.POST.get("applied_class"),
        )
        messages.success(request, "Your application has been submitted successfully!")
        return redirect("admission")

    return render(request, "core/admission.html")


# Programs page
from django.templatetags.static import static

def programs_view(request):
    programs = [
        {"title": "Hifzul Quran", "description": "Memorize the Holy Quran...", "icon": "fa-solid fa-book-quran", "image": static("images/hifzul_quran.png")},
        {"title": "3 Languages", "description": "Arabic, English & Bangla...", "icon": "fa-solid fa-language", "image": static("images/3_languages.png")},
        {"title": "Cambridge Curriculum", "description": "World-class curriculum...", "icon": "fa-solid fa-graduation-cap", "image": static("images/cambridge.png")},
        {"title": "Montessori Classes", "description": "Hands-on learning...", "icon": "fa-solid fa-brain", "image": static("images/montessori.png")},
        {"title": "Taekwondo", "description": "Martial arts training...", "icon": "fa-solid fa-hand-rock", "image": static("images/taekwondo.png")},
        {"title": "Sports & Wellness", "description": "Physical activities...", "icon": "fa-solid fa-dumbbell", "image": static("images/sports.jpg")},
        {"title": "Leadership & Arts", "description": "Leadership skills...", "icon": "fa-solid fa-paintbrush", "image": static("images/arts.jpg")},
        {"title": "Spirituality, Faith & Values", "description": "Meditation & moral development...", "icon": "fa-solid fa-pray", "image": static("images/spirituality.jpg")},
    ]

    stats = {"students": 350, "teachers": 25, "programs": len(programs), "exams": 12}

    return render(request, "core/programs.html", {"programs": programs, "stats": stats})


    stats = {
        "students": 350,
        "teachers": 25,
        "programs": len(programs),
        "exams": 12,
    }

    return render(request, "core/programs.html", {
        "programs": programs,
        "stats": stats
    })


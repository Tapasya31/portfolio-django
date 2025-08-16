from django.shortcuts import render

def home(request):
    context = {
        "name": "Tapasya Kishor Kharkar",
        "role": "Aspiring Software Developer (Fresher) | Skilled in Python, Django, SQL, and Web Development",
        "summary": (
            "Passionate IT graduate with hands-on experience in Python, Django, and modern web technologies. "
    "Skilled in building dynamic websites, managing databases, and writing clean, efficient code. "
    "Excited to contribute to real-world projects and grow as a software developer."
        ),
        "location": "Thane, Maharashtra",
        "phone": "+91 93227 36818",
        "email": "tapasyakharkar@gmail.com",
        "linkedin": "https://www.linkedin.com/in/tapasya-kharkar-51a07321b/",
        "github": "https://github.com/Tapasya31",
        "skills": [
            "Python", "Django", "HTML", "CSS", "JavaScript", "SQL (MySQL, PostgreSQL)",
            "Bootstrap", "Git", "GitHub","React"
        ]
    }
    return render(request, 'portfolio/home.html', context)

def projects(request):
    projects_list = [
        {
            "title": "Furniture Store (Django)",
            "desc": "Dynamic e-commerce site with product listing, category filtering, cart, auth; SQLite backend.",
            "tech": "Python, Django, SQLite, HTML, CSS, Bootstrap",
            "link": None,
        },
        {
            "title": "Student Management System",
            "desc": "Web app to manage student records such as personal info, grades, attendance.",
            "tech": "HTML, CSS, JavaScript",
            "link": None,
        },
        {
            "title": "Job Portal (Java)",
            "desc": "Job seekers can search/apply; employers post jobs and manage listings.",
            "tech": "Java (web)",
            "link": None,
        },
    ]
    return render(request, 'portfolio/projects.html', {"projects": projects_list})

def resume(request):
    # Static PDF included under /static/resume
    return render(request, 'portfolio/resume.html')

def contact(request):
    # Simple contact with mailto links, no DB/email setup
    return render(request, 'portfolio/contact.html', {
        "email": "tapasyakharkar@gmail.com",
        "phone": "+91 93227 36818",
        "linkedin": "https://www.linkedin.com/in/tapasya-kharkar-51a07321b/",
    })
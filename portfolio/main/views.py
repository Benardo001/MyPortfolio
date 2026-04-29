from .models import Project, Skill

def home(request):
    projects = Project.objects.all()
    skills = Skill.objects.all()
    return render(request, 'main/index.html', {
        'projects': projects,
        'skills': skills
    })
from django.shortcuts import render, redirect
from .models import Contact

def home(request):
    projects = Project.objects.all()
    skills = Skill.objects.all()

    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        Contact.objects.create(name=name, email=email, message=message)
        return redirect('home')

    return render(request, 'main/index.html', {
        'projects': projects,
        'skills': skills
    })
# Create your views here.

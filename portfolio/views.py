from django.shortcuts import render, redirect
from django.conf import settings
from django.http import FileResponse, Http404
from .models import Project, Experience, Contact
import os

def home(request):
    return render(request, 'portfolio/index.html')

def about(request):
    return render(request, 'portfolio/about.html')

def experience(request):
    experiences = Experience.objects.all().order_by('-start_date')
    return render(request, 'portfolio/experience.html', {'experiences': experiences})

def projects(request):
    projects = Project.objects.all().order_by('-created_at')
    return render(request, 'portfolio/projects.html', {'projects': projects})

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        # Simple validation
        if name and email and message:
            Contact.objects.create(name=name, email=email, message=message)
            return render(request, 'portfolio/contact.html', {'success': True})
    return render(request, 'portfolio/contact.html')

def resume_download(request):
    # serve a static file or a file from media
    # For now, let's assume it's in static/resume.pdf
    # or create a placeholder if it doesn't exist
    resume_path = os.path.join(settings.STATIC_ROOT, 'resume.pdf')
    # If using development server, staticfiles might not be collected to STATIC_ROOT
    # So check staticfiles_dirs first
    if not os.path.exists(resume_path):
         # check in staticfiles dirs
         for static_dir in settings.STATICFILES_DIRS:
             potential_path = os.path.join(static_dir, 'resume.pdf')
             if os.path.exists(potential_path):
                 resume_path = potential_path
                 break
    
    if os.path.exists(resume_path):
        return FileResponse(open(resume_path, 'rb'), as_attachment=True, filename='resume.pdf')
    else:
        # Create a dummy file or return 404 for now
        raise Http404("Resume not found")

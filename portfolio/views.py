from django.shortcuts import render,redirect
from django.conf import settings
from .models import AlbumCategory
from django.http import HttpResponse
from .models import ContactMessage
import os






# Create your views here.


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def project(request):
    return render(request, 'project.html')

def gallery(request):
    albums = AlbumCategory.objects.prefetch_related('photos').all()
    return render(request, 'gallery.html', {'albums': albums})

def contact(request):
    success = False
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        message = request.POST.get("message")

        # Save to the database
        ContactMessage.objects.create(name=name, email=email, message=message)

        success = True  # Flag to show success message

    return render(request, "contact.html", {"success": success})



















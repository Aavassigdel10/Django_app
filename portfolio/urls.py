from django.urls import path,include
from . import views




urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('project/', views.project, name='project'),
    path('gallery/', views.gallery, name='gallery'), 

   

    
    
    
]
# agencies/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_agency, name='register_agency'),
    # Necesitas esta URL para la redirección de prueba:
    path('dashboard/', views.agency_dashboard, name='agency_dashboard'), 
    # ... otras URLs
]
from django.urls import path
from . import views

urlpatterns = [
    # URLs temporales
    path('create/', views.create_profile, name='create'),
]
from django.contrib import admin
from django.urls import path
from homatch import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", views.start, name="start"),
    path("avatar/", views.avatar, name="avatar"),
    path("step/<int:n>/", views.step, name="step"),
    path("final/", views.final, name="final"),
    path("reset/", views.reset_game, name="reset_game"),
]

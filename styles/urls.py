from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path('plain/', views.plain, name="plain"),
    path('bootstrap/', views.bootstrap, name="bootstrap"),
]

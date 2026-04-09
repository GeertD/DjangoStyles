from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path('plain/', views.plain, name="plain"),
    path('bootstrap/', views.bootstrap, name="bootstrap"),
    path('daisyUI/', views.daisyUI, name="daisyUI"),
    path('Bulma/', views.Bulma, name="Bulma"),
    path('PicoCSS/', views.PicoCSS, name="PicoCSS"),
]

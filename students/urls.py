from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.home_students, name="home_students"),
    path('liste/',views.Liste_students, name="liste_students"),
    path('ajouter/',views.ajouter_student, name="ajouter_student"),
    path('modifier/<int:id>',views.modifier_student, name="modifier_student"),
    path('supprimer/<int:id>',views.supprimer_student, name="supprimer_student"),
]
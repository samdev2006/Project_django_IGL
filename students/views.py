from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
# Create your views here.
def home_students(request):
    return render(request, 'student/home.html')
def Liste_students(request):
    students = Student.objects.all() #recupère tous les étudiants de nôtre base de donnée
    return render(request, 'student/list.html', {'students' : students})
    
def ajouter_student(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():# si le formulaire est valide
        form.save()# on enregistre
        return  redirect('liste_students') # on le redirige vers la liste des étudiants
    return render(request , 'student/formulaire.html', {'form': form})
def modifier_student (request, id) :
    student  = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return  redirect('liste_students')
    return render(request , 'student/formulaire.html', {'form': form}) 
def supprimer_student (request, id):
     student  = get_object_or_404(Student, id=id)
     if request.method == "POST":
         student.delete()
         return redirect('liste_students')
     return render(request , 'student/confirmer_suppression.html', {'student': student}) 
         
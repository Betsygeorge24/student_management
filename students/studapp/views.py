from django.shortcuts import render,redirect
from .forms import StudentForm
from .models import Student


def index(request):
    return render(request,'base.html')

def enroll_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('show_students')
    else:
        form = StudentForm()
    return render(request, 'form.html', {'form': form})

def show_students(request):
    students = Student.objects.all()
    return render(request, 'show.html', {'students': students})

def delete_student(request, id):
    student = Student.objects.filter(id=id).first()
    if student:
        student.delete()
    return redirect('show_students')

def edit_student(request, id):
    student = Student.objects.filter(id=id).first()
    if not student:
        return redirect('show_students')

    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            return redirect('show_students')
    else:
        form = StudentForm(instance=student)

    return render(request, 'form.html', {'form': form, 'student': student})




# Create your views here.

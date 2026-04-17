from django.shortcuts import render, redirect
from .models import Student

# Home - display students
def home(request):
    students = Student.objects.all()
    return render(request, 'home.html', {'students': students})

# Add student
def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']
        email = request.POST['email']

        Student.objects.create(
            name=name,
            age=age,
            course=course,
            email=email
        )
        return redirect('/')

    return render(request, 'add.html')

# Delete student
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')

# Update student
def update_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.course = request.POST['course']
        student.email = request.POST['email']
        student.save()
        return redirect('/')

    return render(request, 'update.html', {'student': student})
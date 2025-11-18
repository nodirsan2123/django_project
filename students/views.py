from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Student, Profile
from django.shortcuts import render
from .models import Student

# 1️⃣ Index page
def index_page(request):
    return render(request, 'students/index.html')

def profile_page(request):
    return render(request, 'students/profile.html')



# 2️⃣ Sign in / login
def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('students')
        else:
            messages.error(request, "Username yoki password noto‘g‘ri")

    return render(request, 'students/login.html')


# 3️⃣ Sign up / registration
def registration_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, "Parollar mos kelmadi!")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Bu username allaqachon mavjud!")
        elif User.objects.filter(email=email).exists():
            messages.error(request, "Bu email allaqachon mavjud!")
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            user.save()
            messages.success(request, "Ro‘yxatdan muvaffaqiyatli o‘tdingiz!")
            return redirect('login')

    return render(request, 'students/register.html')


# 4️⃣ Logout
def logout_user(request):
    logout(request)
    return redirect('login')


# 5️⃣ Students page + search
@login_required
def students_page(request):
    query = request.GET.get('q')
    if query:
        students = Student.objects.filter(jdu_id__icontains=query) | Student.objects.filter(group__icontains=query)
    else:
        students = Student.objects.all()
    return render(request, 'students/students.html', {'students': students})


# 6️⃣ Add student
@login_required
def add_student(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        jdu_id = request.POST.get('jdu_id')
        group = request.POST.get('group')
        Student.objects.create(full_name=full_name, jdu_id=jdu_id, group=group, user=request.user)
        return redirect('students')
    return render(request, 'students/add_student.html')


# 7️⃣ Edit student
@login_required
def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    if request.method == 'POST':
        student.full_name = request.POST.get('full_name')
        student.jdu_id = request.POST.get('jdu_id')
        student.group = request.POST.get('group')
        student.save()
        return redirect('students')
    return render(request, 'students/edit_student.html', {'student': student})

def students_page(request):
    students = Student.objects.all()
    return render(request, 'students/students.html', {'students': students})


# 8️⃣ Delete student
@login_required
def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)
    student.delete()
    return redirect('students')


def students_page(request):
    query = request.GET.get('q')  # Search inputdan kelgan qiymat
    if query:
        students = Student.objects.filter(jdu_id__icontains=query) | Student.objects.filter(group__icontains=query)
    else:
        students = Student.objects.all()
    return render(request, 'students/students.html', {'students': students})



# 10️⃣ 404 page
def page_not_found(request, exception):
    return render(request, 'students/404.html', status=404)

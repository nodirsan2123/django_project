from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_page, name='index'),
    path('login/', views.login_page, name='login'),
    path('register/', views.registration_page, name='register'),
    path('logout/', views.logout_user, name='logout'),

    path('students/', views.students_page, name='students'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/edit/<int:student_id>/', views.edit_student, name='edit_student'),
    path('students/delete/<int:student_id>/', views.delete_student, name='delete_student'),

    path('profile/', views.profile_page, name='profile'),
]

handler404 = 'students.views.page_not_found'

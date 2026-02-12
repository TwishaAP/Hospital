from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
   #path('admin/', admin.site.urls),
   # path('form/', views.form, name='form'),
   # path('crud/', views.crud, name='crud'),
   # path('create', views.create, name='create'),
   # path('update/<int:id>/', views.update, name='update'),
   # path('delete/<int:id>/', views.delete, name='delete'),
   # path('login/', views.login, name='login'),
   # path('register/', views.register, name='register'),
   # path('patient/', views.patient, name='patient'),
   # path('doctor/', views.doctor, name='doctor'),
   # path('appointment/', views.appointment, name='appointment'),
path('', views.index, name='index'),
path('news-detail/', views.news_detail, name='news-detail'),
path('doctor_master/', views.doctor_master, name='doctor_master'),
path('speciality_master/', views.speciality_master, name='speciality_master'),
path('get-doctors/', views.get_doctors, name='get_doctors'),
path('appointments/', views.appointment_list, name='appointment_list'),
path('book-appointment/', views.book_appointment, name='book_appointment'),
path('dashboard/doctors/add/', views.add_doctor, name='add_doctor'),
path('dashboard/departments/add/', views.add_department, name='add_department'),
path('dashboard/doctors/', views.doctor_list, name='doctor_list'),
]

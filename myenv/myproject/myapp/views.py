
from django.shortcuts import render,redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout
from .forms import *
# from django.contrib.auth.models import User

from .models import*
# Create your views here.
def index(request):
    doctors = Doctor.objects.all()
    specialities = SpecialityMaster.objects.all()

    if request.method == "POST":
        Appointment.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            date=request.POST.get("date"),
            department_id=request.POST.get("department"),
            doctor_id=request.POST.get("doctor"),
            phone=request.POST.get("phone"),
            message=request.POST.get("message"),
        )
        return redirect('index')  # prevent form resubmission

    return render(request, 'index.html', {
        'specialities': specialities,
        'doctors': doctors
    })
def form(request):
    return render(request,"form.html")
def crud(request):
    uid=student.objects.order_by("-id")  # fetch all Records 
    contaxt={
        "uid":uid
    } 
    return render(request,"crud.html",contaxt)

def create(request):
    if request.POST:
        name=request.POST['NAME']
        email=request.POST['email']
        address=request.POST['address']
        phone_no=request.POST['phone_no']
        student.objects.create(name=name,email=email,address=address,phone_no=phone_no) # Create Data
        print(name,email,address,phone_no)
        return redirect('crud')
    else:
        return render(request,"crud.html")
    
def update(request,id):
    if request.POST:
        uid=student.objects.get(id=id)
        name=request.POST['NAME']
        email=request.POST['email']
        address=request.POST['address']
        phone_no=request.POST['phone_no']
        uid.name=name
        uid.address=address
        uid.email=email
        uid.phone_no=phone_no
        uid.save()
        return redirect('crud')
    else:
        return render(request,"crud.html")

def delete(request,id):
    uid=student.objects.get(id=id)
    uid.delete()
    return redirect('crud')


def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')


        u = user.objects.filter(username=username, password=password).first()


        if u:
            request.session['user_id'] = u.id
            return redirect('crud')
        else:
            return HttpResponse("Invalid credentials")


    return render(request, "login.html")
def register(request):
    #uid=user.objects.get(id)
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        cpassword = request.POST['cpassword']
        email = request.POST['email']

        if password != cpassword:
            return HttpResponse("Password and Confirm Password do not match")

        if user.objects.filter(username=username).exists():
            return HttpResponse("Username already exists")

        user.objects.create(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, "register.html")
def doctor(request):
    return render(request,'doctor.html')
def appointment(request):
    return render(request,'appointment.html')
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {'doctors': doctors})

def news_detail (request):
    return render(request,'news-detail.html')

def location(request):
    context = {
        "map_embed_url": "YOUR_GOOGLE_MAP_EMBED_URL_HERE"
    }
    return render(request, "location.html", context)
def doctor_master(request):
    doctors = DoctorMaster.objects.all()
    return render(request, 'doctor_master.html', {'doctors': doctors})

def speciality_master(request):
    specialities = SpecialityMaster.objects.all()
    return render(request, 'speciality_master.html', {'specialities': specialities})



def get_doctors(request):
    dept_id = request.GET.get('department_id')
    doctors = DoctorMaster.objects.filter(department_id=dept_id)

    data = []
    for d in doctors:
        data.append({
            'id': d.id,
            'name': d.doctor_name
        })

    return JsonResponse(data, safe=False)
def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointment_list.html', {
        'appointments': appointments
    })

def book_appointment(request):
    departments = SpecialityMaster.objects.all()

    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        age=request.POST['age']
        date = request.POST['date']
        department_id = request.POST['department']
        doctor_id = request.POST['doctor']
        message = request.POST.get('message', '')

        # CHECK if appointment already exists
        exists = Appointment.objects.filter(
            doctor_id=doctor_id,
            date=date
        ).exists()

        if exists:
            messages.error(request, "❌ Appointment already booked for this doctor on this date")
        else:
            Appointment.objects.create(
                name=name,
                email=email,
                phone=phone,
                age=age,
                date=date,
                department_id=department_id,
                doctor_id=doctor_id,
                message=message
            )
            messages.success(request, "✅ Appointment successfully booked")

        return redirect('index') 

    return render(request, 'index.html', {'departments': departments})

def add_doctor(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('doctor_list')
    else:
        form = DoctorForm()

    return render(request, 'add_doctor.html', {'form': form})
def add_department(request):
    form = DepartmentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('add_doctor')

    return render(request, 'add_department.html', {'form': form})
from django.db import models

# Create your models here.
class student(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField(max_length=30)
    phone_no=models.IntegerField()
    address=models.CharField(max_length=300)

    def __str__(self):
        return self.name
    
class user(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=8)
    email=models.EmailField(max_length=30)
#    cpassword=models.CharField(max_length=8)
    def __str__(self):
        return self.username
class SpecialityMaster(models.Model):
    department = models.CharField(max_length=50)

    def __str__(self):
        return self.department


class DoctorMaster(models.Model):
    doctor_name = models.CharField(max_length=50)
    department = models.ForeignKey(SpecialityMaster, on_delete=models.CASCADE)

    def __str__(self):
        return self.doctor_name
    
class Appointment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age=models.IntegerField(null=True)
    date = models.DateField()
    department = models.ForeignKey(SpecialityMaster, on_delete=models.CASCADE)
    doctor = models.ForeignKey(DoctorMaster, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    message = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} - {self.date}"
class Patient(models.Model):
    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE
    )
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    medicine_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    lab_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    total_bill = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    payment_status = models.CharField(
        max_length=20,
        choices=[('Pending', 'Pending'), ('Paid', 'Paid')],
        default='Pending'
    )

    def save(self, *args, **kwargs):
        self.total_bill = self.consultation_fee + self.medicine_fee + self.lab_fee
        super().save(*args, **kwargs)

    def __str__(self):
        return self.appointment.name
    
class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Department(models.Model):
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.department


class Doctor(models.Model):
    name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    phone=models.CharField(max_length=10, null=True, blank=True)
    email = models.EmailField()
    image = models.ImageField(upload_to='doctor_images/')

from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import datetime, date

# ---------------------------
# Custom User Model
# ---------------------------
class User(AbstractUser):
    ROLE_CHOICES = [
        ('Admin', 'Admin'),
        ('Manager', 'Manager'),
        ('Employee', 'Employee'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Employee')

# ---------------------------
# Employee Model
# ---------------------------
DEPARTMENT_CHOICES = [
    ('HR', 'Human Resources'),
    ('IT', 'Information Technology'),
    ('FIN', 'Finance'),
    ('MKT', 'Marketing'),
    ('OPS', 'Operations'),
    ('SALES', 'Sales'),
    ('BA', 'Business Administration'),
]

POSITION_CHOICES = [
    ('Manager', 'Manager'),
    ('Staff', 'Staff'),
    ('Intern', 'Intern'),
]

class Employee(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True, null=True)
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
    position = models.CharField(max_length=20, choices=POSITION_CHOICES)
    photo = models.ImageField(upload_to='employees/', blank=True, null=True)

    def __str__(self):
        return self.name

# ---------------------------
# Attendance Model
# ---------------------------
class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    date = models.DateField(default=date.today)
    check_in_time = models.TimeField(blank=True, null=True)
    check_out_time = models.TimeField(blank=True, null=True)

    def __str__(self):
        return f"{self.employee.name} - {self.date}"

# ---------------------------
# Monthly Summary
# ---------------------------
class MonthlySummary(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    month = models.CharField(max_length=7)  # Format YYYY-MM
    total_days_present = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.employee.name} - {self.month}"

# ---------------------------
# Leave Model
# ---------------------------
LEAVE_TYPE_CHOICES = [
    ('Sick', 'Sick'),
    ('Casual', 'Casual'),
    ('Annual', 'Annual'),
]

LEAVE_STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('Approved', 'Approved'),
    ('Rejected', 'Rejected'),
]

class Leave(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    leave_type = models.CharField(max_length=20, choices=LEAVE_TYPE_CHOICES)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=LEAVE_STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"{self.employee.name} - {self.leave_type} ({self.status})"

# ---------------------------
# Public Holiday Model
# ---------------------------
class PublicHoliday(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField(unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.date}"

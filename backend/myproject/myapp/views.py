from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import User, Employee, Attendance, MonthlySummary, Leave, PublicHoliday
from .serializers import (
    UserSerializer, EmployeeSerializer, AttendanceSerializer,
    MonthlySummarySerializer, LeaveSerializer, PublicHolidaySerializer
)

# ---------------------------
# ViewSets
# ---------------------------
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer

class MonthlySummaryViewSet(viewsets.ModelViewSet):
    queryset = MonthlySummary.objects.all()
    serializer_class = MonthlySummarySerializer

class LeaveViewSet(viewsets.ModelViewSet):
    queryset = Leave.objects.all()
    serializer_class = LeaveSerializer

class PublicHolidayViewSet(viewsets.ModelViewSet):
    queryset = PublicHoliday.objects.all()
    serializer_class = PublicHolidaySerializer

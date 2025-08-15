from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserViewSet, EmployeeViewSet, AttendanceViewSet,
    MonthlySummaryViewSet, LeaveViewSet, PublicHolidayViewSet
)

router = DefaultRouter()
router.register('users', UserViewSet)
router.register('employees', EmployeeViewSet)
router.register('attendances', AttendanceViewSet)
router.register('monthly-summaries', MonthlySummaryViewSet)
router.register('leaves', LeaveViewSet)
router.register('holidays', PublicHolidayViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

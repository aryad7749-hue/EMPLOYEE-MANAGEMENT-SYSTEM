from rest_framework import viewsets
from .models import Employees
from .serializer import EmployeeSerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset=Employees.objects.all()
    serializer_class=EmployeeSerializer

    
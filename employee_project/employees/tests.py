from django.test import TestCase
from .models import Employees


class EmployeeModelTest(TestCase):

    def setUp(self):  
        self.employee = Employees.objects.create(
            name="arya",
            email="arya@gmail.com",
            department="Computer",
            salary=50000
        )

    def test_employee_create(self):
        self.assertEqual(self.employee.name, "arya")

    def test_employee_email(self):
        self.assertEqual(self.employee.email, "arya@gmail.com")

    def test_employee_department(self):
        self.assertEqual(self.employee.department, "Computer")

    def test_employee_salary(self):
        self.assertEqual(self.employee.salary, 50000)


              






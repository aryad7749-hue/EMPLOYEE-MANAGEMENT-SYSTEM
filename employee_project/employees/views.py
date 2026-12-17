from django.urls import reverse_lazy

# Create your views here.

from django.views.generic import(
    ListView,
    CreateView,
    UpdateView,
    DeleteView

)

from .models import Employees
class EmployeelistView(ListView):
    model=Employees
    template_name="employees/employee_list.html"
    context_object_name="employees"

class EmployeeCreateView(CreateView):
    model=Employees
    fields=[
        'name',
        'email',
        'department',
        'salary'
    ]
    template_name='employees/employee_form.html'
    success_url=reverse_lazy('employee_list')

class EmployeeUpdateView(UpdateView):
    model=Employees
    fields=[
        'name',
        'email',
        'department',
        'salary'
    ]

    template_name='employees/employee_form.html'
    success_url=reverse_lazy('employee_list')


class EmployeeDetailView(DeleteView):
    model=Employees
    template_name='employees/employee_delete.html'    
    success_url=reverse_lazy('employee_list')
    


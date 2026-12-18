from urllib import request

from django.shortcuts import render
from .models import Employee

# Create your views here.
def add_employee(request):
    if request.method == 'POST':  #sending data from HTMl to models.py
        name = request.POST['name']
        email = request.POST['email']
        department = request.POST['department']
        salary = request.POST['salary']
  #object creation
        employee = Employee(name=name, email=email, Department=department, salary=salary)
        employee.save()

        return render(request, 'emp/add_emp.html', {'success': True})

    return render(request, 'emp/add_emp.html')

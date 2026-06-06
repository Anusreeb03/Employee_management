from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .forms import EmployeeForm
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    employees = Employee.objects.all()
    search = request.GET.get('search')
    if search:
        employees = employees.filter(
            name__icontains=search )
    form = EmployeeForm()
    context = {
        'employees': employees,
        'form': form
    }
    return render(request,'dashboard.html',context)

@login_required
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('dashboard')

@login_required
def update_employee(request, id):
    employee = get_object_or_404(Employee,id=id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST,instance=employee)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    form = EmployeeForm(instance=employee)
    return render(request,'update.html',{'form': form})

@login_required
def delete_employee(request, id):
    employee = get_object_or_404(Employee,id=id)
    employee.delete()
    return redirect('dashboard')
from django.shortcuts import render,redirect
from second.models import Employee
from second.forms import EmployeeForm



# Create your views here.
from django.http import HttpResponse


def index(request):
    
        
            
    return render(request,'index.html')

def about(request):
    return render(request,'about.html')

def contact(request):
    if request.method=='POST':
        form=EmployeeForm(request.POST)
    
        
        if form.is_valid():
            form.save()
            return redirect('/show')
    else:
        form=EmployeeForm()
        return render(request,'contact.html',{'employee':form})
    

            
def show(request):
    employees=Employee.objects.all()
    return render(render,'show.html',{'uvesh':employees})
            
            
            
        
        
    
   
def service(request):
    
    return render(request,'service.html')
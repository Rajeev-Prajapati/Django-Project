from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from home.models import *
from faker import Faker
import random
from django.db.models import Q
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from rest_framework.decorators import api_view
from rest_framework.response import Response
from home.serializer import DepartmentSerializer, EmployeeSerializer, SkillsSerializer, CreateEmployeeSerializer

# Create your views here.
def home(request):
    return render(request, 'base.html')


def index(request):
    return render(request, 'index.html')

### Todo- Task Manager views
def todo(request):
    context = {
        'tasks' : TaskManager.objects.all()
    }

    return render(request, 'todo.html', context=context)

def create_todo(request):
    if request.method == 'POST':
        task_name = request.POST.get('task_name')
        task = TaskManager(task_name=task_name)
        task.save()
    return redirect('todo')

def delete_task(request, task_id):
    task = TaskManager.objects.get(id = task_id)
    task.delete()
    return redirect('todo')

def update_task(request, task_id):
    task = TaskManager.objects.get(id= task_id)

    if request.method == 'POST':
        task_name = request.POST.get('task_name')
        task.task_name = task_name
        task.save()
    return redirect('todo')
### Todo- Task Manager views

def seed_fake_data(request):
    fake = Faker()

    for _ in range(50):
        Department.objects.create(name=fake.job())

    for i in range(100):
        departments = Department.objects.all()
    
        Employee.objects.create(
        name=fake.name(),
        email=fake.email(),
        age=fake.random_int(min=20, max=60),
        salary=fake.random_int(min=20000, max=200000),
        city=fake.city(),
        joining_date=fake.date_between(start_date="-5y", end_date="today"),
        is_active=fake.boolean(),
        department=random.choice(departments)
        )


    return HttpResponse('Fake data seeded successfully...!')


def employee_list(request):
    employee = Employee.objects.all().select_related('department')

    return render(request, 'employee-list.html', {'employee' : employee})


def registration(request):
    if request.method == "POST":
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        user_exits = User.objects.filter(Q(username=username)| Q(email=email) ).exists()

        if user_exits:
            messages.warning(request, "User with Username or email already exits.")
            return redirect('registration')

        
        user = User(username=username, first_name=first_name, last_name=last_name, email=email)
        user.set_password(password)
        user.save()

        print(f"Registration details received from username: {username}, first_name: {first_name}, last_name: {last_name}, email: {email}, password: {password}")
        messages.success(request, f"User : {username} has been registered successfully !.")
        return redirect('registration')

    return render(request, 'registration.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.filter(username=username).exists()
        if not user:
            messages.warning(request, "User account is not found !")
            return redirect('login')
        
        # To check username and password is correct or not
        credentials  = authenticate(username=username, password=password)
        if credentials is None:
            messages.warning(request, "Incorrect password. Please try again !")
            return redirect('login')
        login(request, credentials)
        return redirect('dashboard')

    return render(request, 'login.html')

@login_required(login_url='/login/')
def dashboard(request):
    return render(request, 'dashboard.html')


def logout_view(request):
    logout(request)
    messages.success(request, "Logged out Successfully !")
    return redirect('login')

@api_view(['GET', 'POST', 'PUT', 'DELETE'])
def example_api(request):
    if request.method == 'GET':
        payload = {
            "method" : "POST",
            "message" : "This is GET API response",
            "status" : 200,
            "bool" : True,
            "nba" : ['James', 'Jordon', 'kobe', 'Giannis', 'Curry']
        }
        return Response(payload)

    if request.method == 'POST':
        data = request.data
        payload = {
            "method" : "POST",
            "message" : "This is GET API response",
            "status" : 200,
            "payload" : data
        }
        return Response(payload)
    
    if request.method == 'PUT':
        data = request.data
        payload = {
            "method" : "POST",
            "message" : "This is GET API response",
            "status" : 200,
            "payload" : data
        }
        return Response(payload)
    
    if request.method == 'DELETE':
        data = request.data
        payload = {
            "method" : "POST",
            "message" : "This is GET API response",
            "status" : 200,
            "payload" : data
        }
        return Response(payload)

@api_view(['GET', 'POST', 'PUT', 'DELETE', 'PATCH'])
def department_api(request):
    if request.method == 'GET':
        department = Department.objects.all()
        serializer = DepartmentSerializer(department, many=True)
        return Response({'departments' : serializer.data})
    
    
    if request.method == 'POST':
        data = request.data
        serializer = DepartmentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' : 'Department created successfully', 'payload' : data})
        return Response({'message' : 'Invalid data', 'errors' : serializer.errors, 'status' : 400})

    
    if request.method == 'PUT':
        data = request.data
        if data.get('id') is None:
            return Response({'message' : 'Department ID is required for update', 'status' : 400})
        
        department_obj = Department.objects.filter(id=data.get('id')).first()
        if not department_obj:
            return Response({'message' : 'Department not found', 'status' : 404})
        
        serializer = DepartmentSerializer(department_obj, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' : 'Department updated successfully', 'payload' : data})
        return Response({'message' : 'Invalid data', 'errors' : serializer.errors, 'status' : 400})


    if request.method == 'DELETE':
        data = request.data
        if data.get('id') is None:
            return Response({'message' : 'Department ID is required for delete', 'status' : 400})
        
        department_obj = Department.objects.filter(id=data.get('id')).first()
        if not department_obj:
            return Response({'message' : 'Department not found', 'status' : 404})
        
        department_obj.delete()
        return Response({'message' : 'Department deleted successfully', 'payload' : data})
    
    if request.method == 'PATCH':
        data = request.data
        if data.get('id') is None:
            return Response({'message' : 'Department ID is required for update', 'status' : 400})
        
        department_obj = Department.objects.filter(id=data.get('id')).first()
        if not department_obj:
            return Response({'message' : 'Department not found', 'status' : 404})
        
        serializer = DepartmentSerializer(department_obj, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' : 'Department updated successfully', 'payload' : data})
        return Response({'message' : 'Invalid data', 'errors' : serializer.errors, 'status' : 400})

    
    return Response({'message' : 'Invalid request method', 'status' : 400})

@api_view(['GET'])
def employee_api(request):
    employees = Employee.objects.filter(is_active=True)
    # Coverts employee objects into JSON format using the EmployeeSerializer
    serializer= EmployeeSerializer(employees, many=True)
    return Response({'employees' : serializer.data})


## Skill api view created to handle GET, POST, PUT, PATCH and DELETE requests for Skills model. 
@api_view(['GET', 'POST', 'PUT', 'PATCH', 'DELETE'])
def skills_api(request):
    if request.method ==  'GET':
        skills = Skills.objects.all()
        serializer = SkillsSerializer(skills, many=True)
        return Response({'skills' : serializer.data})
    
    if request.method == 'POST':
        data = request.data
       
        serializer = SkillsSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' : 'Skill created successfully', 'payload' : data, 'status' : 201})
        return Response({'message' : 'Invalid data', 'errors' : serializer.errors, 'status' : 400})
    
    if request.method == 'PUT':
        data = request.data
        
        if data.get('id') is None:
            return Response({'message' : 'Skill ID is required for update', 'status' : 400})
        
        skill_obj = Skills.objects.filter(id=data.get('id')).first()
        if not skill_obj:
            return Response({'message' : 'Skill not found', 'status' : 404})
        
        serializer = SkillsSerializer(skill_obj, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' : 'Skill updated successfully', 'payload' : data})
        return Response({'message' : 'Invalid data', 'errors' : serializer.errors, 'status' : 400})
    
    if request.method == 'PATCH':
        data = request.data
        print(data)
        if data.get('id') is None:
            return Response({'message' : 'Skill ID is required for update', 'status' : 400})
        
        skill_obj = Skills.objects.filter(id=data.get('id')).first()
        if not skill_obj:
            return Response({'message' : 'Skill not found', 'status' : 404})
        
        serializer = SkillsSerializer(skill_obj, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' : 'Skill updated successfully', 'payload' : data})
        return Response({'message' : 'Invalid data', 'errors' : serializer.errors, 'status' : 400})

    if request.method == 'DELETE':
        data = request.data
        if data.get('id') is None:
            return Response({'message' : 'Skill ID is required for delete', 'status' : 400})
        
        skill_obj = Skills.objects.filter(id=data.get('id')).first()
        if not skill_obj:
            return Response({'message' : 'Skill not found', 'status' : 404})
        
        skill_obj.delete()
        return Response({'message' : 'Skill deleted successfully', 'payload' : data})
    
    return Response({'message' : 'Invalid request method', 'status' : 400})


def create_employee_api(request):
    if request.method == 'POST':
        data = request.data
        serializer = CreateEmployeeSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' : 'Employee created successfully', 'payload' : data, 'status' : 201})
        return Response({'message' : 'Invalid data', 'errors' : serializer.errors, 'status' : 400})
    
    return Response({'message' : 'Invalid request method', 'status' : 400})
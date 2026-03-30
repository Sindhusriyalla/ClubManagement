from django.http import HttpResponse
from django.shortcuts import render
from .models import Food
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect
from .forms import FoodForm


def hello(request):
    return HttpResponse('<h1> Hello World!</h1>')
def index(request):
    students=[
        {'Id':'1201','Food':'Sandwich','Cost':'220','image':'sandwich.jpg'},
        {'Id':'1202','Food':'French fries','Cost':'90','image':'fries.jpg'},
        {'Id':'1203','Food':'KFC wings','Cost':'300','image':'wings.jpg'},
        {'Id':'1204','Food':'Shawarma','Cost':'200','image':'shawarma.jpg'},

    ]
    return render(request,'index.html',{'students':students})

def loginpage(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')
def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        if not User.objects.filter(username=username).exists():
            User.objects.create_user(username=username, password=password)
            return redirect('login')
        else:
            return render(request, 'register.html', {'error': 'Username already exists'})
    return render(request, 'register.html')
        
def logoutpage(request):
    logout(request)
    return redirect('login')

def add_food(request):
    if request.method == "POST":
        form = FoodForm(request.POST, request.FILES)  
        if form.is_valid():
            form.save()
            return redirect('index')  
    else:
        form = FoodForm()
    return render(request, 'add_food.html', {'form': form})


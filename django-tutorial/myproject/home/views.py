from django.shortcuts import render
from django.http import HttpResponse
from .forms import ProductForm
from django.shortcuts import redirect,render
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
# Create your views here.

def home_page(request):
    contex={
        "name":'samir verma',
        "age":20,
    }
    return render(request,'home/home.html',context=contex)

def about_page(request):
    return HttpResponse("This is about page ")

def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            form.save()
            form = ProductForm()
            return redirect('home')
    else:
        form = ProductForm()

    return render(request, 'home/add_product.html', {'form': form})

def signup_page(request):
    if request.method == 'POST':
        username = request.POST['username'] 
        email = request.POST['email']
        password = request.POST['password']

        User.objects.create_user(
            username = username,
            email = email,
            password = password
        )
        return redirect('login')
    return render(request,'home/signup.html')

def login_page(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username = username,
            password  = password
        )
        if user is not None:
            login(request,user)
            return redirect('home')
        
    return render(request,'home/login.html')

def logout_page(request):
    logout(request)
    return redirect('login')

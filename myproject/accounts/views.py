from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import User

# Create your views here
# creating user
def create_user(request):
    message = ""

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # Check if user already exists
        user = User.objects.filter(username=username).first()

        if user:
            message = "User already exists"
        else:
            # Insert into PostgreSQL
            User.objects.create(username=username, password=password)
            return redirect("login")

    return render(request, "home.html", {"message": message})



    # data entering into postgesql using pure python 
    # if not User.objects.filter(username="raghu",password="12345"):
        # User.objects.create(username="raghu",password='12345')
        # return HttpResponse("user created successfully")
    # else:
        # return HttpResponse("user already exist")

# login function
def login_view(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        # inserting data into database(postgresql)
        user=User.objects.filter(username=username, password=password).first()
        
        if user:
            return HttpResponse('Login Successful')
        else:
            return HttpResponse('Invalid Credentials')
    return render(request,'login.html')
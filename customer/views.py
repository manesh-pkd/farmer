from django.shortcuts import render
from .models import *
from django.shortcuts import redirect

def home(request):
    return render(request, 'customer/home.html')

def service(request):
    if 'customer' in request.session: 
        return render(request, 'customer/service.html')
    else:
        return render(request, 'customer/home.html')

def crop(request):
    if 'customer' in request.session: 
        return render(request, 'customer/crop.html')
    else:
        return render(request, 'customer/home.html')

def signup(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        customer = CustomerRegistration(name=name, email=email, password=password)
        customer.save()
        return redirect('customer:login') 

    return render(request, 'Customer/signup.html')


# def login(request):
#     if request.method == 'POST':
#         email = request.POST['email']
#         password = request.POST['password']

#         # Use filter instead of get
#         user = CustomerRegistration.objects.filter(email=email, password=password).first()

#         if user:
#             request.session['customer'] = user.id  # or any unique identifier
#             return redirect('customer:service')
#         else:
#             return render(request, 'customer/login.html', {'error': 'Invalid credentials'})
    
#     return render(request, 'customer/login.html')

# def login(request):
#     if request.method == 'POST':
#         name = request.POST.get('name')
#         email = request.POST.get('email')
#         password = request.POST.get('password')
#         try:
#             cust = CustomerRegistration.objects.get(name=name, email=email, password=password)
#             request.session['customer'] = cust.id
#             return redirect('customer:crop')
#         except CustomerRegistration.DoesNotExist:
#             return render(request, 'customer/login.html', {'error': 'Invalid credentials'})
#     return render(request, 'customer/login.html')  

from django.shortcuts import render, redirect
from .models import CustomerRegistration

def login(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # Use filter() instead of get() to avoid MultipleObjectsReturned
        cust = CustomerRegistration.objects.filter(name=name, email=email, password=password).first()

        if cust:
            request.session['customer'] = cust.id
            return redirect('customer:crop')  # Redirect to crop page if login successful
        else:
            return render(request, 'customer/login.html', {'error': 'Invalid credentials'})

    return render(request, 'customer/login.html')


def about(request):
    return render(request, 'customer/about.html')

def logout_view(request):
    if 'customer' in request.session:
        del request.session['customer']
    return redirect('customer:home')
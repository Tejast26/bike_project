from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Bike, Sale

def login_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            user = User.objects.get(email=email)
            user = authenticate(request, username=user.username, password=password)
            
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                return render(request, 'login.html', {'error': 'Invalid password'})
        except User.DoesNotExist:
            return render(request, 'login.html', {'error': 'Email not found'})
    
    return render(request, 'login.html')

def signup_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        if password != confirm_password:
            return render(request, 'signup.html', {'error': 'Passwords do not match'})
        
        if User.objects.filter(email=email).exists():
            return render(request, 'signup.html', {'error': 'Email already registered'})
        
        username = email.split('@')[0]
        user = User.objects.create_user(username=username, email=email, password=password)
        
        user = authenticate(request, username=username, password=password)
        login(request, user)
        return redirect('dashboard')
    
    return render(request, 'signup.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    bikes = Bike.objects.all()
    sales = Sale.objects.all()
    return render(request, 'dashboard.html', {
        'bikes': bikes,
        'sales': sales
    })

def add_bike(request):
    if request.method == "POST":
        photo = request.FILES.get('photo') if 'photo' in request.FILES else None
        Bike.objects.create(
            company=request.POST.get('company'),
            model_name=request.POST.get('model_name'),
            cost=request.POST.get('cost'),
            photo=photo
        )
        return redirect('/')

    return render(request, 'add_bike.html')

def add_sale(request):
    bikes = Bike.objects.all()

    if request.method == "POST":
        Sale.objects.create(
            bike_id=request.POST.get('bike'),
            payment_type=request.POST.get('payment_type'),
            emi_months=request.POST.get('emi_months') or None,
            sale_date=timezone.now()
        )
        return redirect('/')

    return render(request, 'add_sales.html', {'bikes': bikes})


def edit_bike(request, id):
    bike = get_object_or_404(Bike, id=id)
    
    if request.method == "POST":
        bike.company = request.POST.get('company')
        bike.model_name = request.POST.get('model_name')
        bike.cost = request.POST.get('cost')
        if 'photo' in request.FILES:
            bike.photo = request.FILES['photo']
        bike.save()
        return redirect('/')
    
    return render(request, 'edit_bike.html', {'bike': bike})


def delete_bike(request, id):
    bike = get_object_or_404(Bike, id=id)
    
    if request.method == "POST":
        bike.delete()
        return redirect('/')
    
    return render(request, 'delete_bike.html', {'bike': bike})


def edit_sale(request, id):
    sale = get_object_or_404(Sale, id=id)
    bikes = Bike.objects.all()
    
    if request.method == "POST":
        sale.bike_id = request.POST.get('bike')
        sale.payment_type = request.POST.get('payment_type')
        sale.emi_months = request.POST.get('emi_months') or None
        sale.save()
        return redirect('/')
    
    return render(request, 'edit_sale.html', {'sale': sale, 'bikes': bikes})


def delete_sale(request, id):
    sale = get_object_or_404(Sale, id=id)
    
    if request.method == "POST":
        sale.delete()
        return redirect('/')
    
    return render(request, 'delete_sale.html', {'sale': sale})

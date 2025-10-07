from django.shortcuts import render, redirect
from django.contrib import messages
from .models import *

# Create your views here.

def index(request):
    return render(request, 'index.html')


def home(request):
    if 'user_id' in request.session:
        return render(request, 'home.html')
    else:
        return redirect('login')


def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        try:
            user = Staff.objects.get(username=username, password=password)
            request.session['user_id'] = user.staff_id
            return redirect("home")
        except Staff.DoesNotExist:
            messages.error(request, "Invalid username or password.")
            return redirect("/login")
    return render(request, 'login.html')


def logout(request):
    if 'user_id' in request.session:
        del request.session['user_id']
    return redirect("index")


def add_product(request):
    if 'user_id' not in request.session:
        return redirect('login')

    if request.method == 'POST':
        product = Product()
        product.name = request.POST.get('name')
        product.category = request.POST.get('category')
        product.price = request.POST.get('price')
        product.quantity = request.POST.get('quantity')
        product.save()
        return redirect('home')
    return render(request, 'add_product.html')


def view_products(request):
    if 'user_id' not in request.session:
        return redirect('login')

    products = Product.objects.all()
    return render(request, 'view_product.html', {'products': products})


def record_sale(request):
    if 'user_id' not in request.session:
        return redirect('login')

    products = Product.objects.all()
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        quantity_sold = int(request.POST.get('quantity'))
        product = Product.objects.get(product_id=product_id)
        if product:
            if product.quantity == 0:
                messages.error(request, f"'{product.name}' is out of stock. Cannot complete sale.")
                return redirect('/record-sale')
            elif product.quantity < quantity_sold:
                messages.error(request, f" Only {product.quantity} units of '{product.name}' available.")
                return redirect('/record-sale')
            product.quantity -= quantity_sold
            product.save()
            messages.success(request, f"Sale recorded! {quantity_sold} unit(s) of '{product.name}' sold.")
            return redirect('/record-sale')
        else:
            messages.error(request, " Product not found.")
            return redirect('/record-sale')
    return render(request, 'record_sale.html', {'products': products})


def record_purchase(request):
    if 'user_id' not in request.session:
        return redirect('login')

    products = Product.objects.all()
    if request.method == 'POST':
        product_id = request.POST.get('product_id')
        quantity_purchased = int(request.POST.get('quantity'))
        product = Product.objects.get(product_id=product_id)
        if product:
            product.quantity += quantity_purchased
            product.save()
            messages.success(request, f"purchase recorded! {quantity_purchased} unit(s) of '{product.name}' purchased.")
            return redirect('/record-purchase')
        else:
            messages.error(request, " Product not found.")
            return redirect('/record-sale')
    return render(request, 'record_purchase.html', {'products': products})


def view_report(request):
    if 'user_id' not in request.session:
        return redirect('login')

    products = Product.objects.all()
    return render(request, 'view_report.html', {'products': products})

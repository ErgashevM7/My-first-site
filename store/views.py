from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order
from .forms import RegisterForm, OrderForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages

def index(request):
    products = Product.objects.all()
    return render(request, 'store/index.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    if not request.user.is_authenticated:
        messages.info(request, "Buyurtma berish uchun avval ro'yxatdan o'ting yoki tizimga kiring.")
        return redirect('store:login')

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.product = product
            order.save()
            messages.success(request, 'Buyurtmangiz qabul qilindi! Admin siz bilan bog\'lanadi.')
            return redirect('store:orders')
    else:
        form = OrderForm()
    return render(request, 'store/product_detail.html', {'product': product, 'form': form})

def contact_view(request):
    return render(request, 'store/contact.html')

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'store/orders.html', {'orders': orders})

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('store:index')
    else:
        form = RegisterForm()
    return render(request, 'store/register.html', {'form': form})

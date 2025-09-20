from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required
from .models import InventoryItem
from .forms import RegisterForm, VolunteerLoginForm, AdminLoginForm
from .forms import InventoryItemForm


def home(request):
    return render(request, 'home.html')


def volunteer_login_view(request):
    if request.method == 'POST':
        form = VolunteerLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                return redirect('volunteer_dashboard')
            else:
                messages.error(request, 'Invalid username or password')
    else:
        form = VolunteerLoginForm()
    
    return render(request, 'login.html', {'form': form})


def admin_login_view(request):
    if request.method == 'POST':
        form = AdminLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            
            user = authenticate(request, username=username, password=password)
            if user is not None and user.is_staff:  # Check if user is admin/staff
                login(request, user)
                messages.success(request, f'Welcome Admin {username}!')
                return redirect('admin_dashboard')
            else:
                messages.error(request, 'Invalid admin credentials or insufficient permissions')
    else:
        form = AdminLoginForm()
    
    return render(request, 'admin_login.html', {'form': form})


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data['username']
            messages.success(request, f'Account created successfully for {username}! Please login.')
            return redirect('volunteer_login')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()
    
    return render(request, 'register.html', {'form': form})


# Dashboard views
def volunteer_dashboard(request):
    if not request.user.is_authenticated:
        return redirect('volunteer_login')
    return render(request, 'volunteer_dashboard.html')


def admin_dashboard(request):
    if not request.user.is_authenticated or not request.user.is_staff:
        return redirect('admin_login')
    return render(request, 'admin_dashboard.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


@staff_member_required
def manage_inventory(request):
    items = InventoryItem.objects.all()
    return render(request, 'manage_inventory.html', {'items': items})


@staff_member_required
def add_inventory_item(request):
    if request.method == "POST":
        form = InventoryItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('manage_inventory')
    else:
        form = InventoryItemForm()
    return render(request, 'add_inventory_item.html', {'form': form})


@staff_member_required
def edit_inventory_item(request, item_id):
    item = get_object_or_404(InventoryItem, id=item_id)
    if request.method == "POST":
        form = InventoryItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('manage_inventory')
    else:
        form = InventoryItemForm(instance=item)
    return render(request, 'edit_inventory_item.html', {'form': form, 'item': item})


@staff_member_required
def delete_inventory_item(request, item_id):
    item = get_object_or_404(InventoryItem, id=item_id)
    if request.method == "POST":
        item.delete()
        return redirect('manage_inventory')
    return render(request, 'delete_inventory_item.html', {'item': item})


def view_requests(request):
    # Placeholder view
    return render(request, 'view_requests.html')


def manage_users(request):
    # Simple placeholder
    return render(request, 'manage_users.html')
def volunteer_view_inventory(request):
    if not request.user.is_authenticated:
        return redirect('volunteer_login')
    items = InventoryItem.objects.all()
    return render(request, 'volunteer_inventory.html', {'items': items})

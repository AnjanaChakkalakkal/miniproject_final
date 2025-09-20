from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('volunteer-login/', views.volunteer_login_view, name='volunteer_login'),
    path('admin-login/', views.admin_login_view, name='admin_login'),
    path('register/', views.register_view, name='register'),
    path('volunteer-dashboard/', views.volunteer_dashboard, name='volunteer_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('admin-dashboard/inventory/', views.manage_inventory, name='manage_inventory'),
    path('admin-dashboard/inventory/add/', views.add_inventory_item, name='add_inventory_item'),
    path('admin-dashboard/inventory/edit/<int:item_id>/', views.edit_inventory_item, name='edit_inventory_item'),
    path('admin-dashboard/inventory/delete/<int:item_id>/', views.delete_inventory_item, name='delete_inventory_item'),
    path('admin-dashboard/requests/', views.view_requests, name='view_requests'),
    path('admin-dashboard/users/', views.manage_users, name='manage_users'),
    path('volunteer-dashboard/inventory/', views.volunteer_view_inventory, name='volunteer_view_inventory'),

]

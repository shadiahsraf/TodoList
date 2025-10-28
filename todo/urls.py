from django.urls import path
from .views import TodoListView, add_todo, delete_todo, toggle_todo, signup_view, login_view, logout_view, delete_all_completed
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('login')),
    path('todos/', TodoListView.as_view(), name='todo-list'),
    path('add/', add_todo, name='todo-add'),
    path('delete/<int:pk>/', delete_todo, name='todo-delete'),
    path('toggle/<int:pk>/', toggle_todo, name='todo-toggle'),
    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('delete-all-completed/', delete_all_completed, name='todo-delete-all-completed'),
]
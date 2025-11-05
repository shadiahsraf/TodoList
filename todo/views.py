from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.shortcuts import redirect
from .models import TodoItem
from .forms import TodoForm
from .forms import CustomUserCreationForm

@method_decorator(login_required, name='dispatch')
class TodoListView(View):
    template_name = 'todo/todo_list.html'

    def get(self, request):
        incomplete_tasks = TodoItem.objects.filter(user=request.user, completed=False)
        completed_tasks = TodoItem.objects.filter(user=request.user, completed=True)
        return render(request, self.template_name, {
            'incomplete_tasks': incomplete_tasks,
            'completed_tasks': completed_tasks
        })


@login_required
def add_todo(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        importance = request.POST.get('importance', 'L')
        due_date = request.POST.get('due_date')
        tags = request.POST.get('tags', '')
        if title:
            TodoItem.objects.create(
                title=title,
                user=request.user,
                importance=importance,
                due_date=due_date if due_date else None,
                tags=tags
            )
    return redirect('todo-list')



@login_required
def delete_todo(request, pk):
    item = get_object_or_404(TodoItem, pk=pk, user=request.user)
    item.delete()
    return redirect('todo-list')


@login_required
def toggle_todo(request, pk):
    item = get_object_or_404(TodoItem, pk=pk, user=request.user)
    item.completed = not item.completed
    item.save()
    return redirect('todo-list')


def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'todo/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('todo-list')
    else:
        form = AuthenticationForm()
    return render(request, 'todo/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


def delete_all_completed(request):
    TodoItem.objects.filter(user=request.user, completed=True).delete()
    return redirect('todo-list')

def todo_list(request):
    incomplete_tasks = TodoItem.objects.filter(user=request.user, completed=False)
    completed_tasks = TodoItem.objects.filter(user=request.user, completed=True)
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            todo = form.save(commit=False)
            todo.user = request.user
            todo.save()
            return redirect('todo-list')
    else:
        form = TodoForm()
    return render(request, 'todo_list.html', {'form': form, 'incomplete_tasks': incomplete_tasks, 'completed_tasks': completed_tasks})


def signup_view(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = CustomUserCreationForm()
    return render(request, "todo/signup.html", {"form": form})

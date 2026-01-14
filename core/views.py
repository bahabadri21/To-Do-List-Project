from django.shortcuts import render, redirect
from .forms import TaskForm, CategoryForm
from .models import Task, Category
from django.contrib import messages
from django.db.models import Q

# Create your views here.
def index_view(request):
    tasks = Task.objects.all()
    categories = Category.objects.all()
    
    # Filtrer par catégorie si spécifié
    category_filter = request.GET.get('category')
    if category_filter:
        tasks = tasks.filter(category_id=category_filter)
    
    # Filtrer par statut
    status_filter = request.GET.get('status')
    if status_filter == 'completed':
        tasks = tasks.filter(completed=True)
    elif status_filter == 'pending':
        tasks = tasks.filter(completed=False)
    
    return render(request, "index.html", {
        'tasks': tasks,
        'categories': categories,
        'selected_category': category_filter,
        'selected_status': status_filter,
    })


def add_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task added successfully!')
        else:
            messages.error(request, 'Failed to add task.')
        return redirect('index')
    else:
        return redirect('index')


def edit_task(request, id):
    task = Task.objects.get(pk=id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('index')
        else:
            messages.error(request, 'Failed to update task.')
    else:
        form = TaskForm(instance=task)
    
    return render(request, "index.html", {
        'form': form,
        'task': task,
        'categories': Category.objects.all(),
        'is_edit': True,
    })


def update_task(request, id):
    task = Task.objects.get(pk=id)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('index')
        else:
            messages.error(request, 'Failed to update task.')
    else:
        form = TaskForm(instance=task)
        return render(request, "index.html", {
            'form': form,
            'task': task,
            'categories': Category.objects.all(),
        })


def delete_task(request, id):
    task = Task.objects.get(pk=id)
    task.delete()
    messages.success(request, 'Task deleted successfully!')
    return redirect('index')


def done_task_view(request, id):
    task = Task.objects.get(pk=id)
    if not task.completed:
        task.completed = True
        task.save()
        messages.success(request, 'Task marked as completed!')
    return redirect('index')


def undo_task_view(request, id):
    task = Task.objects.get(pk=id)
    if task.completed:
        task.completed = False
        task.save()
        messages.success(request, 'Task marked as pending!')
    return redirect('index')


# Category views
def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category added successfully!')
        else:
            messages.error(request, 'Failed to add category.')
        return redirect('index')
    else:
        return redirect('index')


def edit_category(request, id):
    category = Category.objects.get(pk=id)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, 'Category updated successfully!')
            return redirect('index')
        else:
            messages.error(request, 'Failed to update category.')
    else:
        form = CategoryForm(instance=category)
    
    return render(request, "index.html", {
        'form': form,
        'category': category,
        'is_edit_category': True,
    })


def delete_category(request, id):
    category = Category.objects.get(pk=id)
    category.delete()
    messages.success(request, 'Category deleted successfully!')
    return redirect('index')



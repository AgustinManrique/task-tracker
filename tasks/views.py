from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Task, Project, WorkUnit
from .forms import TaskForm, ProjectForm, WorkUnitForm


def index(request):
    # Get search query and filters
    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    project_filter = request.GET.get('project', '')
    
    # Base queryset
    tasks = Task.objects.select_related("project", "owner", "work_unit").all()
    
    # Apply search
    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query) | 
            Q(description__icontains=search_query)
        )
    
    # Apply filters
    if status_filter:
        tasks = tasks.filter(status=status_filter)
    
    if project_filter:
        tasks = tasks.filter(project_id=project_filter)
    
    # Order by created date
    tasks = tasks.order_by("-created_at")
    
    # Group tasks by status for carousels
    tasks_by_status = {
        'todo': tasks.filter(status='todo'),
        'in_progress': tasks.filter(status='in_progress'),
        'done': tasks.filter(status='done'),
    }
    
    # Get all projects for filter dropdown
    projects = Project.objects.all()
    
    context = {
        'tasks': tasks,
        'tasks_by_status': tasks_by_status,
        'search_query': search_query,
        'status_filter': status_filter,
        'project_filter': project_filter,
        'projects': projects,
    }
    
    return render(request, "tasks/index.html", context)


def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk)
    return render(request, "tasks/task_detail.html", {"task": task})


@login_required
def create_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            form.save_m2m()
            return redirect("task_detail", pk=task.pk)
    else:
        form = TaskForm()
    return render(request, "tasks/task_form.html", {"form": form})


@login_required
def create_project(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            return redirect("index")
    else:
        form = ProjectForm()
    return render(request, "tasks/project_form.html", {"form": form})


@login_required
def work_units_list(request):
    work_units = WorkUnit.objects.prefetch_related("members").all()
    return render(request, "tasks/work_units_list.html", {"work_units": work_units})


@login_required
def create_work_unit(request):
    if request.method == "POST":
        form = WorkUnitForm(request.POST)
        if form.is_valid():
            work_unit = form.save(commit=False)
            work_unit.created_by = request.user
            work_unit.save()
            form.save_m2m()
            return redirect("work_units_list")
    else:
        form = WorkUnitForm()
    return render(request, "tasks/work_unit_form.html", {"form": form, "action": "Create"})


@login_required
def edit_work_unit(request, pk):
    work_unit = get_object_or_404(WorkUnit, pk=pk)
    if request.method == "POST":
        form = WorkUnitForm(request.POST, instance=work_unit)
        if form.is_valid():
            form.save()
            return redirect("work_units_list")
    else:
        form = WorkUnitForm(instance=work_unit)
    return render(request, "tasks/work_unit_form.html", {"form": form, "action": "Edit", "work_unit": work_unit})


@login_required
def delete_work_unit(request, pk):
    work_unit = get_object_or_404(WorkUnit, pk=pk)
    if request.method == "POST":
        work_unit.delete()
        return redirect("work_units_list")
    return render(request, "tasks/work_unit_confirm_delete.html", {"work_unit": work_unit})

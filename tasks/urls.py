from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("tasks/create/", views.create_task, name="create_task"),
    path("tasks/<int:pk>/", views.task_detail, name="task_detail"),
    path("projects/create/", views.create_project, name="create_project"),
    path("work-units/", views.work_units_list, name="work_units_list"),
    path("work-units/create/", views.create_work_unit, name="create_work_unit"),
    path("work-units/<int:pk>/edit/", views.edit_work_unit, name="edit_work_unit"),
    path("work-units/<int:pk>/delete/", views.delete_work_unit, name="delete_work_unit"),
]


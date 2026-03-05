from django import forms
from .models import Task, Project, WorkUnit


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "project", "assignee", "work_unit", "status", "priority", "due_date", "tags"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "w-full border rounded px-3 py-2"}),
            "description": forms.Textarea(attrs={"class": "w-full border rounded px-3 py-2", "rows": 4}),
            "project": forms.Select(attrs={"class": "w-full border rounded px-3 py-2"}),
            "assignee": forms.Select(attrs={"class": "w-full border rounded px-3 py-2"}),
            "work_unit": forms.Select(attrs={"class": "w-full border rounded px-3 py-2"}),
            "status": forms.Select(attrs={"class": "w-full border rounded px-3 py-2"}),
            "priority": forms.NumberInput(attrs={"class": "w-24 border rounded px-2 py-1"}),
            "due_date": forms.DateInput(attrs={"type": "date", "class": "border rounded px-3 py-2"}),
            "tags": forms.SelectMultiple(attrs={"class": "w-full border rounded px-3 py-2"}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ["name", "description"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "w-full border rounded px-3 py-2"}),
            "description": forms.Textarea(attrs={"class": "w-full border rounded px-3 py-2", "rows": 3}),
        }


class WorkUnitForm(forms.ModelForm):
    class Meta:
        model = WorkUnit
        fields = ["name", "description", "members"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "w-full border rounded px-3 py-2"}),
            "description": forms.Textarea(attrs={"class": "w-full border rounded px-3 py-2", "rows": 3}),
            "members": forms.SelectMultiple(attrs={"class": "w-full border rounded px-3 py-2", "size": 5}),
        }


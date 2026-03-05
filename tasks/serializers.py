from rest_framework import serializers
from .models import Project, Task, Tag, WorkUnit


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name"]


class WorkUnitSerializer(serializers.ModelSerializer):
    members_count = serializers.IntegerField(source='get_members_count', read_only=True)
    
    class Meta:
        model = WorkUnit
        fields = ["id", "name", "description", "members", "members_count", "created_by", "created_at", "updated_at"]


class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ["id", "name", "description", "owner", "created_at", "updated_at"]


class TaskSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    work_unit_detail = WorkUnitSerializer(source='work_unit', read_only=True)

    class Meta:
        model = Task
        fields = ["id", "title", "description", "project", "owner", "assignee", "work_unit", "work_unit_detail", "status", "priority", "due_date", "tags", "completed", "created_at"]


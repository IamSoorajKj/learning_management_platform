from django.shortcuts import render,get_object_or_404
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateAPIView

from task_management.serializers import TaskSerializer
from rest_framework import authentication,permissions
from module_management.models import Module
from task_management.models import Task

# Create your views here.

class TaskListCreateView(ListCreateAPIView):

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[permissions.IsAuthenticated]

  serializer_class=TaskSerializer

  queryset=Task.objects.all()

  def perform_create(self,serializer):

    module_id=self.kwargs.get("pk")

    module = get_object_or_404(
        Module,
        id=module_id,
      )

    serializer.save(
        module=module,
        created_by=self.request.user
    )

class TaskRetrieveUpdateView(RetrieveUpdateAPIView):

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[permissions.IsAuthenticated]

  serializer_class = TaskSerializer

  queryset=Task.objects.all()


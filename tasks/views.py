from urllib import request

from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status, viewsets
from django.shortcuts import get_object_or_404

from .models import Task
from .serializers import TaskSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import permission_classes, api_view
from .user_serializers import UserSerializer


# Create your views here.

# -------------------------- class based views start ------------------------

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset =  Task.objects.filter(user=self.request.user)

        status = self.request.query_params.get('status')
        search = self.request.query_params.get('search')
        ordering = self.request.query_params.get('ordering')
        priority = self.request.query_params.get('priority')
        due_date = self.request.query_params.get('due_date')

        if status in ['pending', 'in_progress', 'completed', 'cancelled']:
            queryset = queryset.filter(status=status)

        if search:
            queryset = queryset.filter(title__icontains=search)

        if priority in ['low', 'medium', 'high']:
            queryset = queryset.filter(priority=priority)

        if due_date:
            queryset = queryset.filter(due_date=due_date)

        if ordering in ['created_at', '-created_at', 'title', '-title']:
            queryset = queryset.order_by(ordering)

        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

# -------------------------- class based views end --------------------------
    
@api_view(['POST'])
def register_user(request):
    serializer = UserSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ------------------------ function based views start ------------------------
# view to list all tasks or create a new task
# @api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])
# def task_list(request):
#     if request.method == 'GET':
#         tasks = Task.objects.filter(user=request.user)
#         serializer = TaskSerializer(tasks, many=True)
#         return Response(serializer.data)
    
#     if request.method == 'POST':
#         serializer = TaskSerializer(data=request.data)

#         if serializer.is_valid():
#             serializer.save(user=request.user)
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
        
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
# @api_view(['GET', 'PUT', 'DELETE'])
# @permission_classes([IsAuthenticated])
# def task_detail(request, pk):
#     task = get_object_or_404(Task, id=pk, user=request.user)

#     if request.method == 'GET':
#         serializer = TaskSerializer(task)
#         return Response(serializer.data)
    
#     if request.method == 'PUT':
#         serializer = TaskSerializer(task, data=request.data)

#         if serializer.is_valid():
#             serializer.save(user=request.user)
#             return Response(serializer.data)
        
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     if request.method == 'DELETE':
#         task.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)
    
# ------------------------- function based views end ------------------------
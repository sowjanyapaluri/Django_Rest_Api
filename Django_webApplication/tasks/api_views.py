from rest_framework import status, generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.db.models import Q
from django.utils import timezone
from .models import Task
from .serializers import (
    TaskSerializer, TaskCreateSerializer, UserSerializer,
    UserRegistrationSerializer, TaskStatisticsSerializer
)

class CustomAuthToken(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data,
                                         context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user_id': user.pk,
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'is_superuser': user.is_superuser
        })

@api_view(['POST'])
@permission_classes([])
def register_user(request):
    """Register a new user"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'message': 'User registered successfully',
            'token': token.key,
            'user_id': user.pk,
            'username': user.username
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    """Logout user and delete token"""
    try:
        request.user.auth_token.delete()
        return Response({'message': 'Logged out successfully'}, status=status.HTTP_200_OK)
    except:
        return Response({'message': 'No token found'}, status=status.HTTP_400_BAD_REQUEST)

class TaskListCreateView(generics.ListCreateAPIView):
    """List all tasks or create a new task"""
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return Task.objects.all()
        return Task.objects.filter(
            Q(created_by=user) | Q(assigned_to=user)
        )
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a task"""
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return Task.objects.all()
        return Task.objects.filter(
            Q(created_by=user) | Q(assigned_to=user)
        )
    
    def update(self, request, *args, **kwargs):
        task = self.get_object()
        user = request.user
        
        # Check permissions
        if not (user.is_superuser or user == task.created_by or user == task.assigned_to):
            return Response(
                {'error': 'You do not have permission to edit this task'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return super().update(request, *args, **kwargs)
    
    def destroy(self, request, *args, **kwargs):
        task = self.get_object()
        user = request.user
        
        # Check permissions
        if not (user.is_superuser or user == task.created_by):
            return Response(
                {'error': 'You do not have permission to delete this task'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return super().destroy(request, *args, **kwargs)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    """Get dashboard statistics"""
    user = request.user
    if user.is_superuser:
        tasks = Task.objects.all()
    else:
        tasks = Task.objects.filter(
            Q(created_by=user) | Q(assigned_to=user)
        )
    
    overdue_tasks = [task for task in tasks if task.is_overdue()]
    
    data = {
        'total_tasks': tasks.count(),
        'pending_tasks': tasks.filter(status='pending').count(),
        'in_progress_tasks': tasks.filter(status='in_progress').count(),
        'completed_tasks': tasks.filter(status='completed').count(),
        'overdue_tasks': len(overdue_tasks)
    }
    
    serializer = TaskStatisticsSerializer(data)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_tasks(request):
    """Get tasks for the authenticated user"""
    user = request.user
    if user.is_superuser:
        tasks = Task.objects.all()
    else:
        tasks = Task.objects.filter(
            Q(created_by=user) | Q(assigned_to=user)
        )
    
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAdminUser])
def all_users(request):
    """Get all users (admin only)"""
    users = User.objects.all()
    serializer = UserSerializer(users, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    """Get current user profile"""
    serializer = UserSerializer(request.user)
    return Response(serializer.data)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_profile(request):
    """Update current user profile"""
    serializer = UserSerializer(request.user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def task_by_status(request, status):
    """Get tasks by status"""
    user = request.user
    if user.is_superuser:
        tasks = Task.objects.filter(status=status)
    else:
        tasks = Task.objects.filter(
            Q(created_by=user) | Q(assigned_to=user),
            status=status
        )
    
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def overdue_tasks(request):
    """Get overdue tasks"""
    user = request.user
    if user.is_superuser:
        tasks = Task.objects.all()
    else:
        tasks = Task.objects.filter(
            Q(created_by=user) | Q(assigned_to=user)
        )
    
    overdue_tasks = [task for task in tasks if task.is_overdue()]
    serializer = TaskSerializer(overdue_tasks, many=True)
    return Response(serializer.data) 
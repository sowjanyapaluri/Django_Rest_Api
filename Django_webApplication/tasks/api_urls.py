from django.urls import path
from . import api_views
urlpatterns = [
    # Authentication endpoints
    path('auth/login/', api_views.CustomAuthToken.as_view(), name='api_login'),
    path('auth/register/', api_views.register_user, name='api_register'),
    path('auth/logout/', api_views.logout_user, name='api_logout'),
    
    # User endpoints
    path('users/profile/', api_views.user_profile, name='api_user_profile'),
    path('users/profile/update/', api_views.update_profile, name='api_update_profile'),
    path('users/all/', api_views.all_users, name='api_all_users'),
    
    # Task endpoints
    path('tasks/', api_views.TaskListCreateView.as_view(), name='api_task_list_create'),
    path('tasks/<int:pk>/', api_views.TaskDetailView.as_view(), name='api_task_detail'),
    path('all_tasks/user/', api_views.user_tasks, name='api_user_tasks'),
    path('tasks/status/<str:status>/', api_views.task_by_status, name='api_task_by_status'),
    path('tasks/overdue/', api_views.overdue_tasks, name='api_overdue_tasks'),
    
    # Dashboard endpoints
    path('dashboard/stats/', api_views.dashboard_stats, name='api_dashboard_stats'),
] 
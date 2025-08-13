# Django Task Manager API

A fully functional REST API built with Django and Django REST Framework that includes user authentication, task management, and role-based permissions. This API is designed to work with Postman and other API clients.

Authentication & Security
- **User Registration**: Complete user registration with email validation
- **User Login/Logout**: Secure authentication system
- **Password Reset**: Email-based password reset functionality
- **Password Security**: Django's built-in password hashing and validation
- **Role-based Access**: Admin and regular user roles with different permissions

Task Management
- **Create Tasks**: Add new tasks with title, description, priority, and due dates
- **Edit Tasks**: Update task details and status
- **Delete Tasks**: Remove tasks with confirmation
- **Task Assignment**: Assign tasks to specific users
- **Task Status**: Track task progress (Pending, In Progress, Completed, Cancelled)
- **Priority Levels**: Set task priority (Low, Medium, High, Urgent)
- **Due Dates**: Set and track task deadlines
- **Overdue Alerts**: Visual indicators for overdue tasks

User Roles & Permissions
- **Admin Users**: Full access to all tasks and admin panel
- **Regular Users**: Can view tasks they created or are assigned to
- **Permission-based Actions**: Users can only edit/delete their own tasks or assigned tasks

API Features
- **RESTful Design**: Follows REST conventions
- **JSON Responses**: All endpoints return JSON data
- **Token Authentication**: Secure API access
- **Comprehensive Endpoints**: Full CRUD operations
- **Postman Ready**: Optimized for API testing tools



# Django Task Manager API Documentation

### Authentication Endpoints

1. Register User
- **URL**: `POST /api/auth/register/`
- **Description**: Register a new user account
- **Headers**: `Content-Type: application/json`
- **Body**:
```json
{
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "password": "securepassword123",
    "password2": "securepassword123"
}
```
- **Response** (201 Created):
```json
{
    "message": "User registered successfully",
    "token": "your_auth_token_here",
    "user_id": 1,
    "username": "john_doe"
}
```

 2. Login User
- **URL**: `POST /api/auth/login/`
- **Description**: Login and get authentication token
- **Headers**: `Content-Type: application/json`
- **Body**:
```json
{
    "username": "john_doe",
    "password": "securepassword123"
}
```
- **Response** (200 OK):
```json
{
    "token": "your_auth_token_here",
    "user_id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "is_superuser": false
}
```

 3. Logout User
- **URL**: `POST /api/auth/logout/`
- **Description**: Logout and delete authentication token
- **Headers**: `Authorization: Token your_token_here`
- **Response** (200 OK):
```json
{
    "message": "Logged out successfully"
}
```

###  User Endpoints

 4. Get User Profile
- **URL**: `GET /api/users/profile/`
- **Description**: Get current user's profile information
- **Headers**: `Authorization: Token your_token_here`
- **Response** (200 OK):
```json
{
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe"
}
```

 5. Update User Profile
- **URL**: `PUT /api/users/profile/update/`
- **Description**: Update current user's profile
- **Headers**: 
  - `Authorization: Token your_token_here`
  - `Content-Type: application/json`
- **Body**:
```json
{
    "first_name": "Johnny",
    "last_name": "Smith",
    "email": "johnny@example.com"
}
```
- **Response** (200 OK):
```json
{
    "id": 1,
    "username": "john_doe",
    "email": "johnny@example.com",
    "first_name": "Johnny",
    "last_name": "Smith"
}
```

6. Get All Users (Admin Only)
- **URL**: `GET /api/users/all/`
- **Description**: Get list of all users (admin only)
- **Headers**: `Authorization: Token your_token_here`
- **Response** (200 OK):
```json
[
    {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "first_name": "John",
        "last_name": "Doe"
    },
    {
        "id": 2,
        "username": "jane_smith",
        "email": "jane@example.com",
        "first_name": "Jane",
        "last_name": "Smith"
    }
]
```

###  Task Endpoints

7. Get All Tasks
- **URL**: `GET /api/tasks/`
- **Description**: Get all tasks (filtered by user permissions)
- **Headers**: `Authorization: Token your_token_here`
- **Response** (200 OK):
```json
{
    "count": 2,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": 1,
            "title": "Complete project documentation",
            "description": "Write comprehensive documentation for the project",
            "status": "pending",
            "priority": "high",
            "due_date": "2024-12-31T23:59:59Z",
            "created_at": "2024-08-04T11:00:00Z",
            "updated_at": "2024-08-04T11:00:00Z",
            "created_by": {
                "id": 1,
                "username": "john_doe",
                "email": "john@example.com",
                "first_name": "John",
                "last_name": "Doe"
            },
            "assigned_to": {
                "id": 2,
                "username": "jane_smith",
                "email": "jane@example.com",
                "first_name": "Jane",
                "last_name": "Smith"
            },
            "assigned_to_id": 2
        }
    ]
}
```

8. Create Task
- **URL**: `POST /api/tasks/`
- **Description**: Create a new task
- **Headers**: 
  - `Authorization: Token your_token_here`
  - `Content-Type: application/json`
- **Body**:
```json
{
    "title": "New Task Title",
    "description": "Task description here",
    "status": "pending",
    "priority": "medium",
    "due_date": "2024-12-31T23:59:59Z",
    "assigned_to_id": 2
}
```
- **Response** (201 Created):
```json
{
    "id": 3,
    "title": "New Task Title",
    "description": "Task description here",
    "status": "pending",
    "priority": "medium",
    "due_date": "2024-12-31T23:59:59Z",
    "created_at": "2024-08-04T11:00:00Z",
    "updated_at": "2024-08-04T11:00:00Z",
    "created_by": {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "first_name": "John",
        "last_name": "Doe"
    },
    "assigned_to": {
        "id": 2,
        "username": "jane_smith",
        "email": "jane@example.com",
        "first_name": "Jane",
        "last_name": "Smith"
    },
    "assigned_to_id": 2
}
```

9. Get Task Detail
- **URL**: `GET /api/tasks/{id}/`
- **Description**: Get specific task details
- **Headers**: `Authorization: Token your_token_here`
- **Response** (200 OK):
```json
{
    "id": 1,
    "title": "Complete project documentation",
    "description": "Write comprehensive documentation for the project",
    "status": "pending",
    "priority": "high",
    "due_date": "2024-12-31T23:59:59Z",
    "created_at": "2024-08-04T11:00:00Z",
    "updated_at": "2024-08-04T11:00:00Z",
    "created_by": {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "first_name": "John",
        "last_name": "Doe"
    },
    "assigned_to": {
        "id": 2,
        "username": "jane_smith",
        "email": "jane@example.com",
        "first_name": "Jane",
        "last_name": "Smith"
    },
    "assigned_to_id": 2
}
```

10. Update Task
- **URL**: `PUT /api/tasks/{id}/`
- **Description**: Update a specific task
- **Headers**: 
  - `Authorization: Token your_token_here`
  - `Content-Type: application/json`
- **Body**:
```json
{
    "title": "Updated Task Title",
    "description": "Updated description",
    "status": "in_progress",
    "priority": "high",
    "due_date": "2024-12-31T23:59:59Z",
    "assigned_to": 2
}
```
- **Response** (200 OK): Updated task object

 11. Delete Task
- **URL**: `DELETE /api/tasks/{id}/`
- **Description**: Delete a specific task
- **Headers**: `Authorization: Token your_token_here`
- **Response** (204 No Content)

 12. Get User Tasks
- **URL**: `GET /api/tasks/user/`
- **Description**: Get tasks for the authenticated user
- **Headers**: `Authorization: Token your_token_here`
- **Response** (200 OK): Array of task objects

 13. Get Tasks by Status
- **URL**: `GET /api/tasks/status/{status}/`
- **Description**: Get tasks filtered by status
- **Headers**: `Authorization: Token your_token_here`
- **Status Values**: `pending`, `in_progress`, `completed`, `cancelled`
- **Response** (200 OK): Array of task objects


 14. Get Overdue Tasks
- **URL**: `GET /api/tasks/overdue/`
- **Description**: Get all overdue tasks
- **Headers**: `Authorization: Token your_token_here`
- **Response** (200 OK): Array of overdue task objects

###  Dashboard Endpoints

15. Get Dashboard Statistics
- **URL**: `GET /api/dashboard/stats/`
- **Description**: Get dashboard statistics
- **Headers**: `Authorization: Token your_token_here`
- **Response** (200 OK):
```json
{
    "total_tasks": 10,
    "pending_tasks": 3,
    "in_progress_tasks": 4,
    "completed_tasks": 2,
    "overdue_tasks": 1
}
```

## Error Responses

### 400 Bad Request
```json
{
    "error": "Validation error message"
}
```

### 401 Unauthorized
```json
{
    "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden
```json
{
    "error": "You do not have permission to perform this action"
}
```

### 404 Not Found
```json
{
    "detail": "Not found."
}
```


## API Endpoints

Register — POST /api/auth/register/
Body: { "username":"u","password":"p","email":"e" } → returns {token: "..."}

Login — POST /api/auth/login/ (or where CustomAuthToken is mounted)
Body: { "username":"u","password":"p" } → returns {token: "..."}

List tasks — GET /api/tasks/ (Auth header: Authorization: Token <token>)

Create task — POST /api/tasks/
Body: {"title":"T","description":"D","assigned_to_id":2, ...}
(created_by auto-filled)

Get task — GET /api/tasks/<id>/

Update task — PUT/PATCH /api/tasks/<id>/ (must meet edit permissions)

Delete task — DELETE /api/tasks/<id>/ (must meet delete permissions)

Profile — GET /api/users/profile/ (Auth required)

All users (admin only) — GET /api/users/ or /api/users/all/

Dashboard — GET /api/tasks/stats/ → counts & overdue
"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from todo.views import (
    todo_completed,
    todo_list,
    created_todo,
    delete_todo,
    complete_todo,
    totdo_edit,
    todo_active,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", todo_list, name="todo_list"),
    path("completed/", todo_completed, name="todo_completed"),
    path("active/", todo_active, name="todo_active"),  # Только активные
    path("created_todo/", created_todo, name="created_todo"),
    path("delete/<int:pk>/", delete_todo, name="delete_todo"),
    path("complete/<int:pk>/", complete_todo, name="complete_todo"),
    path("edit/<int:pk>/", totdo_edit, name="totdo_edit"),
]

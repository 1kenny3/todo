from django.forms.utils import to_current_timezone
from django.shortcuts import get_object_or_404, redirect, render
from django.http.request import HttpRequest
from django.utils import timezone
from todo.models import Todo
from todo.form import TodoEditForm, TodoForm
# Create your views here.


def todo_list(request: HttpRequest):
    todo = Todo.objects.all().order_by("-created_at")
    return render(
        request,
        "index.html",
        {"todo": todo, "count": todo.count(), "current_filter": "all"},
    )


def todo_completed(request: HttpRequest):
    todo = Todo.objects.filter(completed=True).order_by("-created_at")
    return render(
        request,
        "index.html",
        {"todo": todo, "count": todo.count(), "current_filter": "completed"},
    )


def todo_active(request: HttpRequest):
    todo = Todo.objects.filter(completed=False).order_by("-created_at")
    return render(
        request,
        "index.html",
        {"todo": todo, "count": todo.count(), "current_filter": "active"},
    )


def created_todo(request: HttpRequest):
    if request.method.lower() == "post":
        post = TodoForm(request.POST, request.FILES)
        if post.is_valid():
            post_object = Todo(**post.cleaned_data)
            post_object.save()
            return redirect("todo_list")
        for error in post.errors:
            print(error)
            print("*" * 5)
            print(type(error))
    return render(
        request,
        "index.html",
    )


def complete_todo(request: HttpRequest, pk):
    todo_item = Todo.objects.get(id=pk)
    todo_item.completed = not todo_item.completed

    if todo_item.completed:
        todo_item.completed_at = timezone.now()
    else:
        todo_item.completed_at = None

    todo_item.save()
    return redirect("todo_list")  # Просто возвращаем на главную


def delete_todo(request: HttpRequest, pk):
    todo_item = Todo.objects.get(id=pk)
    todo_item.delete()
    return redirect("todo_list")


def totdo_edit(request: HttpRequest, pk):
    todo = Todo.objects.get(id=pk)
    form = TodoEditForm(request.POST)
    if request.method == "POST":
        if form.is_valid():
            cleaned_data = form.cleaned_data

            if title := cleaned_data.get("title"):
                todo.title = title
            if description := cleaned_data.get("description"):
                todo.description = description

            todo.save()
            return redirect("todo_list")
    return render(request, "todo_edit.html", context={"todo": todo})

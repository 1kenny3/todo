from django import forms

from todo import models
from todo.models import Todo


class TodoForm(forms.Form):
    title = forms.CharField()
    description = forms.CharField()


class TodoEditForm(forms.Form):
    title = forms.CharField(required=False)
    description = forms.CharField(required=False)

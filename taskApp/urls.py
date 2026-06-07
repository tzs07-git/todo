
from django.urls import path
from taskApp.views import *
urlpatterns = [
    path('todolistpage/', todoList, name="todoList"),
    path('todoformpage/', todoform, name="todoform"),

]

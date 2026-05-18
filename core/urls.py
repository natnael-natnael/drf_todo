from django.urls import path
from . import views

urlpatterns= [
    path("todos/",views.TodoListCreatView.as_view(),name="todos_list"),
    path("todos/<int:pk>",views.TodoRetreveUpdateDeleteView.as_view(),name="todo_details")
]

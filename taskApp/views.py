from django.shortcuts import render,redirect
from taskApp.models import todoModel
# Create your views here.
def todoList(request):

    todoData = todoModel.objects.all()

    context = {
        'todoData' : todoData,
    }
    return render (request,"todolist.html",context)

def todoform(request):

    if request.method=='POST':
        todo_num = request.POST.get('todoNum')
        todo_name = request.POST.get('todoName')
        todo_complete = request.POST.get('todoComplete')


        todo = todoModel(
            todoNum = todo_num,
            todoName = todo_name,
            todoComplete = todo_complete,
        )

        todo.save()
    
        return redirect("todoList")

    return render(request,"todoform.html")

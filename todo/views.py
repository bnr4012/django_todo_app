from django.shortcuts import HttpResponse

from .models import Task
from django.shortcuts import redirect


def addTask(request):
    # print(request.POST['task'])
    task=request.POST['task']
    Task.objects.create(task=task)
    return redirect('gotohome')

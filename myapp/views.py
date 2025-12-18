from django.shortcuts import render
from celery_project.celery import add
from myapp.tasks import sub
from celery.result import AsyncResult
# Create your views here.

"""
# enque task using delay method

"""
# def index(request):
#     print("Result")
#     # result1 = add(10, 20)
#     # print("Resutl1", result1)
#     result2 = add.delay(10, 20)
#     print("Result2", result2)
#     result3 = sub.delay(10, 50)
#     print("Result3", result3)
#     return render(request, 'myapp/home.html')


"""
enque task using apply_async method
"""


# def index(request):
#     print("Result")
#     # result1 = add(10, 20)
#     # print("Resutl1", result1)
#     result2 = add.apply_async(args=[10, 20])
#     print("Result2", result2)
#     result3 = sub.apply_async(args=[10, 5])
#     print("Result3", result3)
#     return render(request, 'myapp/home.html')


"""
display values after task is completed
"""


def index(request):
    result = sub.apply_async(args=[20, 20])

    return render(request, 'myapp/home.html', {'result': result})


def check_result(request, task_id):
    print("taskid", task_id)
    task = AsyncResult(task_id)
    print("task", task)
    return render(request, 'myapp/result.html', {'result': task})


def about(request):
    return render(request, 'myapp/about.html')


def contact(request):
    return render(request, 'myapp/contact.html')

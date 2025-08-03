from django.http.response import HttpResponse
from django.shortcuts import render, redirect


def add_task(request):

    if request.method == "POST":
        from datetime import datetime
        from tasks.models import tasks
        new_task = tasks(
            task_name=request.POST['task_name'], reminder_time=datetime.now(), image_attached=request.FILES.get('task_image_attached'), task_code=request.POST.get('task_code'), task_category=request.POST.get('task_category', 'None'), task_additional_url=request.POST.get('task_additional_link'))
        new_task.save()

    return render(request, 'add_task.html')


def move_task_to_done(request, task_name):

    from tasks.models import tasks
    from tasks.models import tasks_done
    task = tasks.objects.get(task_name=task_name)
    task_move_to_done = tasks_done(
        task_name=task.task_name, reminder_time=task.reminder_time, image_attached=task.image_attached, task_code=task.task_code, task_category=task.task_category, task_additional_url=task.task_additional_url)
    task_move_to_done.save()

    task.delete()

    return redirect('/')


def move_task_to_archieve(request, task_name):

    from tasks.models import tasks
    from tasks.models import tasks_archieved
    task = tasks.objects.get(task_name=task_name)
    task_move_to_done = tasks_archieved(
        task_name=task.task_name, reminder_time=task.reminder_time, image_attached=task.image_attached, task_code=task.task_code, task_category=task.task_category, task_additional_url=task.task_additional_url)
    task_move_to_done.save()

    task.delete()

    return redirect('/')


def move_task_to_undone(request, task_name):

    from tasks.models import tasks
    from tasks.models import tasks_done
    task = tasks_done.objects.get(task_name=task_name)
    task_move_to_undone = tasks(
        task_name=task.task_name, reminder_time=task.reminder_time, image_attached=task.image_attached, task_code=task.task_code, task_category=task.task_category, task_additional_url=task.task_additional_url)
    task_move_to_undone.save()

    task.delete()

    return redirect('/tasks-done/')


def move_task_to_unarchieve(request, task_name):

    from tasks.models import tasks
    from tasks.models import tasks_archieved
    task = tasks_archieved.objects.get(task_name=task_name)
    task_move_to_undone = tasks(
        task_name=task.task_name, reminder_time=task.reminder_time, image_attached=task.image_attached, task_code=task.task_code, task_category=task.task_category, task_additional_url=task.task_additional_url)
    task_move_to_undone.save()

    task.delete()

    return redirect('/tasks-archieved/')


def tasks_archieved(request):

    from tasks.models import tasks_archieved
    database = {'tasks': tasks_archieved.objects.filter().all()}

    return render(request, 'tasks_archieved.html', database)


def tasks_done(request):

    from tasks.models import tasks_done
    database = {'tasks': tasks_done.objects.filter().all()}

    return render(request, 'tasks_done.html', database)

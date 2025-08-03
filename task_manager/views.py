from django.http.response import HttpResponse
from django.shortcuts import render, redirect


def index(request):

    from tasks.models import tasks
    database = {'tasks': tasks.objects.filter().all()}

    return render(request, 'index.html', database)

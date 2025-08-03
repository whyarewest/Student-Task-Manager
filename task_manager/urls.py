"""
URL configuration for task_manager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from . import views
from tasks.views import add_task, tasks_done, tasks_archieved, move_task_to_done, move_task_to_undone, move_task_to_archieve, move_task_to_unarchieve

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index),
    path('add-task/', add_task),
    path('tasks-done/', tasks_done),
    path('tasks-archieved/', tasks_archieved),
    path('task-done/<task_name>/', move_task_to_done),
    path('task-not-done/<task_name>/', move_task_to_undone),
    path('task-archieve/<task_name>/', move_task_to_archieve),
    path('task-not-archieve/<task_name>/', move_task_to_unarchieve),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

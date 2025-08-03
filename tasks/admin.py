from django.contrib import admin
from tasks.models import tasks, tasks_done, tasks_archieved

admin.site.register(tasks)
admin.site.register(tasks_done)
admin.site.register(tasks_archieved)

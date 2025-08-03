from django.db import models


class tasks(models.Model):
    task_name = models.CharField(max_length=120)
    reminder_time = models.DateTimeField(auto_now_add=True)
    image_attached = models.ImageField(upload_to='task_image_attached/')
    task_code = models.TextField(max_length=5000)
    task_category = models.CharField(max_length=100)
    task_additional_url = models.URLField(max_length=200)

    def __str__(self):
        return self.task_name


class tasks_done(models.Model):
    task_name = models.CharField(max_length=120)
    reminder_time = models.DateTimeField(auto_now_add=True)
    image_attached = models.ImageField(upload_to='task_image_attached/')
    task_code = models.TextField(max_length=5000)
    task_category = models.CharField(max_length=100)
    task_additional_url = models.URLField(max_length=200)

    def __str__(self):
        return self.task_name


class tasks_archieved(models.Model):
    task_name = models.CharField(max_length=120)
    reminder_time = models.DateTimeField(auto_now_add=True)
    image_attached = models.ImageField(upload_to='task_image_attached/')
    task_code = models.TextField(max_length=5000)
    task_category = models.CharField(max_length=100)
    task_additional_url = models.URLField(max_length=200)

    def __str__(self):
        return self.task_name

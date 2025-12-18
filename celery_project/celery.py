import os

from celery import Celery
from time import sleep
from datetime import timedelta
from celery.schedules import crontab
from django_celery_beat.models import PeriodicTask, IntervalSchedule

# Set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'celery_project.settings')

app = Celery('celery_2')

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
# - namespace='CELERY' means all celery-related configuration keys
#   should have a `CELERY_` prefix.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Load task modules from all registered Django apps.
app.autodiscover_tasks()


@app.task
def add(x, y):
    sleep(20)
    return x + y

# @app.task(bind=True, ignore_result=True)
# def debug_task(self):
#     print(f'Request: {self.request!r}')


"""
periodic task which runs on time methos 2
"""
# app.conf.beat_schedule = {
#     'every 10 seconods': {
#         'task': 'myapp.tasks.clear_session_cache',
#         'schedule': 10.0,
#         'args': ('1111',)
#     }
# }


"""
periodic task which runs on timedelta
"""
# app.conf.beat_schedule = {
#     'every 10 seconods': {
#         'task': 'myapp.tasks.clear_session_cache',
#         'schedule': timedelta(seconds=10),
#         'args': ('1111',)
#     }
# }


"""
periodic task which runs on crontab
"""
app.conf.beat_schedule = {
    'every 1 minute': {
        'task': 'myapp.tasks.clear_session_cache',
        'schedule': crontab(minute='*/1'),
        'args': ('1111',)
    }
}

from time import sleep
from celery import shared_task


@shared_task
def sub(x, y):
    sleep(10)
    return x - y


"""

periodic task which runs on time
celery beat is used for periodic task
method 1 is writing in settings.py
method 2 is writing in celery.py
"""


@shared_task
def clear_session_cache(id):
    print(f"Clearing session cache  {id}")
    return id


"""
task which run using django-celery-beat package
"""


@shared_task
def clear_redis_data(key):
    print(f"Redis data cleared: {key}")
    return key

import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE','jobboard_api.settings')

app = Celery('jobboard_api')

app.config_from_object('django.conf:settings', namespace='CELERY')

#load task modules from all registered Django app configs.
app.autodiscover_tasks()


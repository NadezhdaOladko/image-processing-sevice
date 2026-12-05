from celery import Celery

from config import REDIS_URL


celery = Celery(
    'image_processor',
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=[
        'app.tasks.image_tasks',
        'app.tasks.email_tasks',
    ],
)

celery.conf.update(task_track_started=True,)
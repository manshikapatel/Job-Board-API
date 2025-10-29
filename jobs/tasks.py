from celery import shared_task
from django.core.mail import send_mail
from .models import Job, Subscriber
from django.conf import settings

@shared_task
def send_job_alert_emails(job_id):
    job = Job.objects.get(id=job_id)
    subscribers = Subscriber.objects.filter(
        skill__iexact=job.skill,
        location__iexact=job.location
    )
    subject = f"New Job Alert: {job.title}"
    message = (
        f"Hi there!\n\nA new job has been posted that matches your preferences:\n\n"
        f"Title: {job.title}\n"
        f"Location: {job.location}\n"
        f"Skill Required: {job.skill}\n\n"
        f"Description:\n{job.description}\n\n"
        f"Apply now!"
    )
    for sub in subscribers:
        send_mail(
            subject,
            message,
            settings.EMAIL_HOST_USER,
            [sub.email],
            fail_silently=False,
        )

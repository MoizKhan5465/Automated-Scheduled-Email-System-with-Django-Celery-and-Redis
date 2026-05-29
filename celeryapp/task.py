from celery import shared_task
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.conf import settings
from .models import EmailLog                           # import your log model

@shared_task
def send_daily_mail():
    users = User.objects.all()                         # fetch all users

    for user in users:
        try:
            send_mail(
                'Daily Mail',
                'This is a daily mail sent by Celery Beat.',
                settings.EMAIL_HOST_USER,
                recipient_list=[user.email],
                fail_silently=False,
            )
            EmailLog.objects.create(                   # save success record
                recipient=user.email,
                subject='Daily Mail',
                status='sent',
            )
        except Exception as e:
            EmailLog.objects.create(                   # save failure record
                recipient=user.email,
                subject='Daily Mail',
                status=f'failed: {str(e)}',            # store exact error
            )

    return f"Emails sent to {users.count()} users"    # return for celery result
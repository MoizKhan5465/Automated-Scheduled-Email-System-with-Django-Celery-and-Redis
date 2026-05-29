
# Create your models here.



from django.db import models

class EmailLog(models.Model):                          # stores every sent email
    recipient = models.EmailField()                    # who received it
    subject = models.CharField(max_length=255)         # email subject
    sent_at = models.DateTimeField(auto_now_add=True)  # timestamp auto-set on create
    status = models.CharField(max_length=50, default='sent')  # sent/failed

    def __str__(self):
        return f"{self.recipient} - {self.sent_at}"    # readable in admin
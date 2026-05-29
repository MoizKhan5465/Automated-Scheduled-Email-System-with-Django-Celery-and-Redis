from django.contrib import admin
from .models import EmailLog

@admin.register(EmailLog)
class EmailLogAdmin(admin.ModelAdmin):
    list_display = ['recipient', 'subject', 'status', 'sent_at']  # table columns
    list_filter = ['status', 'sent_at']                            # sidebar filters
    ordering = ['-sent_at']                                        # newest first
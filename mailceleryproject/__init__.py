from .celery import app as celery_app  # exposes app when Django loads

__all__ = ('celery_app',)  # makes it importable cleanly
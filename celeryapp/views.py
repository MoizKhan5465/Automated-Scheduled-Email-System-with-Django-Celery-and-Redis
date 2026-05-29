from django.shortcuts import render
from .task import send_daily_mail
from django.http import HttpResponse

def testview(request):
    send_daily_mail.delay()
    return HttpResponse("This is a view")


from django.urls import path,include
from .views import testview
urlpatterns = [

    path('test/',testview,name='testview'),
]

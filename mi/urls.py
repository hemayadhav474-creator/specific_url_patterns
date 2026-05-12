from django.urls import path
from mi.views import *
app_name=' dontknow'
urlpatterns=[
    path('captain/',captain,name='captain'),
]
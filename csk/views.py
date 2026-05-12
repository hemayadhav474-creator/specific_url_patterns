from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>MSD is the captain of CSK</h1>')
def vicecaptain(request):
    return HttpResponse('<h1>Suresh Raina is the vicecaptain of CSK</h1>')
